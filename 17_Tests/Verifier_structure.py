# Aissatou Diallo / NovaRetail
"""Vérification locale et indépendante. Aucun moteur Power BI n'est démarré.
Usage : python 17_Tests/Verifier_structure.py
Python 3.10 ou plus récent, bibliothèque standard uniquement.
"""

import base64, csv, datetime, gzip, io, json, math, re, sqlite3, itertools
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BI = ROOT / "01_BI"
P = BI / "P"
SRC = ROOT / "07_Data"


def read(path):
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), path
    return json.loads(raw.decode("utf-8"))


def csv_read(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))


def check(test, msg):
    if not test:
        raise ValueError(msg)


def compare(x, y):
    check(math.isclose(x, y, abs_tol=1.0e-5, rel_tol=1.0e-11), f"{x} != {y}")


prj = read(P / "Aissatou_Diallo_NR.pbip")
report = P / prj["artifacts"][0]["report"]["path"]
sm = (
    report / read(report / "definition.pbir")["datasetReference"]["byPath"]["path"]
).resolve()
check(sm.parent == P.resolve(), "Référence hors projet")
read(sm / "definition.pbism")
model = read(sm / "model.bim")["model"]
tables = {t["name"]: t for t in model["tables"]}
cols = {k: {v["name"] for v in t["columns"]} for k, t in tables.items()}
measures = {m["name"]: m for t in tables.values() for m in t.get("measures", [])}
check(len(tables) == 18 and len(measures) == 71, "Schéma inattendu")
copies = {}
check(
    model["expressions"][0]["expression"].startswith('"" meta'), "CheminExcel renseigné"
)
for t, table in tables.items():
    part = table["partitions"][0]
    check(part["mode"] == "import", t)
    expr = "\n".join(part["source"]["expression"])
    check(
        expr == (BI / "Requetes" / (t + ".pq")).read_text(encoding="utf-8").strip(),
        t,
    )
    check(
        "File.Contents" not in expr
        or "then Copie else Excel.Workbook(File.Contents(CheminExcel)" in expr,
        "Source non paramétrée",
    )
    check("Web.Contents" not in expr and "Odbc." not in expr, "Dépendance réseau")
    payload = expr.split("Binary.FromText(", 1)[1].split("BinaryEncoding.Base64", 1)[0]
    compressed = base64.b64decode("".join(re.findall(r'"([A-Za-z0-9+/=]+)"', payload)))
    copies[t] = json.loads(gzip.decompress(compressed))
for name, m in measures.items():
    expr = m["expression"]
    check("2025" not in expr or name == "CA témoin", "Contexte à revoir pour " + name)
    for tab, col in re.findall(r"(?:'([^']+)')?\[([^\]]+)\]", expr):
        check(
            col in (cols[tab] if tab else measures),
            "Référence " + m["name"] + " : " + tab + " " + col,
        )
    cleaned = re.sub(r'"[^"]*"|\[[^\]]+\]', "", expr)
    stack = []
    for ch in cleaned:
        if ch in "({":
            stack.append(ch)
        if ch in ")}":
            check(stack and stack.pop() == {")": "(", "}": "{"}[ch], name)
    check(not stack, name)


def field_info(f):
    typ, e = next(iter(f.items()))
    table = e["Expression"]["SourceRef"]["Entity"]
    prop = e["Property"]
    check(
        table in tables
        and (
            prop in cols[table]
            if typ == "Column"
            else prop in {m["name"] for m in tables[table]["measures"]}
        ),
        prop,
    )
    return table + "." + prop


d = report / "definition"
for pkg in read(d / "report.json")["resourcePackages"]:
    for itm in pkg["items"]:
        check(
            (report / "StaticResources" / pkg["name"] / itm["path"]).is_file(),
            itm["path"],
        )
order = read(d / "pages/pages.json")["pageOrder"]
bookmarks = {
    t["name"]: read(d / "bookmarks" / (t["name"] + ".bookmark.json"))
    for t in read(d / "bookmarks/bookmarks.json")["items"]
}
check(len(order) == 11 and len(bookmarks) == 9, "Navigation")
nvis = 0
nlinks = 0
boxes = []
fields = set()
for ix, page_name in enumerate(order):
    path = d / "pages" / page_name
    page = read(path / "page.json")
    check(page["name"] == page_name, "Renvoi de page erroné")
    if page.get("pageBinding"):
        bind = page["pageBinding"]["parameters"][0]
        check(
            bind["boundFilter"] == page["filterConfig"]["filters"][0]["name"]
            and field_info(bind["fieldExpr"]) == "Regions.Zone",
            page_name,
        )
    boxes = []
    slicers = set()
    links = set()
    bk = None
    for f in sorted(path.rglob("visual.json")):
        j = read(f)
        v = j["visual"]
        xy = j["position"]
        nvis += 1
        check(j["name"] == f.parent.name, "Identifiant de visuel")
        l, t = xy["x"], xy["y"]
        r, b = l + xy["width"], t + xy["height"]
        check(0 <= l < r <= page["width"] and 0 <= t < b <= page["height"], "Hors page")
        for x1, y1, x2, y2 in boxes:
            check(l >= x2 or x1 >= r or t >= y2 or y1 >= b, "Chevauchement")
        boxes.append((l, t, r, b))
        if v["visualType"] == "slicer":
            slicers.add(j["name"])
        for spec in v.get("query", {}).get("queryState", {}).values():
            for obj in spec["projections"]:
                key = field_info(obj["field"])
                fields.add(key)
                check(key == obj["queryRef"], "Projection incohérente")
        for orddef in v.get("query", {}).get("sortDefinition", {}).get("sort", []):
            field_info(orddef["field"])
        vo = v["visualContainerObjects"]
        if "visualLink" in vo:
            nlinks += 1
            props = vo["visualLink"][0]["properties"]
            dec = lambda k: props[k]["expr"]["Literal"]["Value"].strip("'")
            if dec("type") == "PageNavigation":
                links.add(dec("navigationSection"))
            if dec("type") == "Bookmark":
                bk = bookmarks[dec("bookmark")]
        if "visualTooltip" in vo:
            check(
                vo["visualTooltip"][0]["properties"]["section"]["expr"]["Literal"][
                    "Value"
                ].strip("'")
                == order[-1],
                "Infobulle",
            )
    if ix < 9:
        check(links == set(order[:9]), "Cibles de boutons")
    if ix < 9:
        check(set(bk["options"]["targetVisualNames"]) == slicers, "Signet et segments")
        check(
            set(bk["explorationState"]["sections"][page_name]["visualContainers"])
            == slicers,
            "Signet hors page",
        )
print(
    len(order),
    "pages,",
    nvis,
    "visuels,",
    nlinks,
    "actions,",
    len(bookmarks),
    "signets. Cibles et géométrie cohérentes.",
)
print(
    len(tables),
    "tables,",
    len(measures),
    "mesures. Références, parenthèses et sources embarquées vérifiées.",
)
# Les relations marquent le début de mois. Vérifier l'intégralité des clés avant exécution de M.
nomCal = "Dates" if "Dates" in copies else "Calendrier"
mois = {v["Periode"] for v in copies[nomCal]}
check(
    mois == {y * 100 + i for y in range(2022, 2026) for i in range(1, 13)}, "Calendrier"
)
for rel in model["relationships"]:
    check(
        rel["fromCardinality"] == "many"
        and rel["toCardinality"] == "one"
        and rel["crossFilteringBehavior"] == "oneDirection",
        "Sens de filtre",
    )
    a, b = rel["fromTable"], rel["toTable"]
    x, y = rel["fromColumn"], rel["toColumn"]
    check(x in cols[a] and y in cols[b], "Colonne introuvable")
    if b == nomCal:
        y = "Periode"
        x = (
            "MoisCible"
            if a in ("Previsions", "Comparatif")
            and nomCal == "Calendrier"
            and x == "DateMois"
            else "Periode"
        )
    valeurs = {i[y] for i in copies[b]}
    check(len(valeurs) == len(copies[b]), "Duplication en dimension " + b)
    check(all(elem[x] in valeurs for elem in copies[a]), "Clé orpheline " + a)
print(
    len(model["relationships"]),
    "relations. Cardinalités, sens et clés réconciliés dans les instantanés.",
)
roles = {r["name"]: r["tablePermissions"] for r in model["roles"]}
with (ROOT / "17_Tests/Attendus_RLS.csv").open(encoding="utf-8-sig") as f:
    refs = list(csv.reader(f, delimiter=";"))[1:]
check(set(r[0] for r in refs) == set(roles), "Rôles")
for name, scope, *chiffres in refs:
    perm = roles[name]
    check(perm[0]["filterExpression"].endswith('"' + scope + '"'), "Filtre du rôle")
    if nomCal == "Dates":
        points = {item["Site"] for item in copies["Sites"] if item["Zone"] == scope}

        def selection(n):
            return [
                i
                for i in copies[n]
                if i["Periode"] // 100 == 2025 and i["Zone"] == scope
            ]

        ventes = [
            i
            for i in copies["Ventes"]
            if i["Periode"] // 100 == 2025 and i["Site"] in points
        ]
        ca = sum(
            i["Qte"] * i["Poids"] * (i["Prix"] - i["Rabais"]) / 100 for i in ventes
        )
        achats = sum(i["Qte"] * i["Poids"] * i["Cout"] / 100 for i in ventes)
        ebitda = (
            ca
            - achats
            - sum(i["Frais"] for i in selection("Charges"))
            - sum(i["Perte"] for i in selection("Stocks"))
        )
        objectifs = sum(i["Objectif"] for i in selection("Budget"))
        valeurs = (len(points), ca, ebitda, ebitda - objectifs)
    else:
        check(
            perm[1] == {"name": "Evaluation", "filterExpression": "FALSE()"},
            "RLS table globale",
        )
        points = {
            item["Site"]: item["Parc"]
            for item in copies["Sites"]
            if item["Agence"] == scope
        }
        lignes = [
            i
            for i in copies["Mensuel"]
            if i["Periode"] // 100 == 2025 and i["Site"] in points
        ]
        valeurs = (
            len(points),
            sum(points.values()),
            sum(i["Depense"] - i["Budget"] for i in lignes),
            sum((i["VacRotation"] + i["VacTravaux"]) * i["Loyer"] for i in lignes),
        )
    for x, y in zip(valeurs, chiffres, strict=True):
        compare(x, float(y))
print(
    len(roles),
    "périmètres de sécurité réconciliés. Exécution des rôles à vérifier dans Desktop.",
)
