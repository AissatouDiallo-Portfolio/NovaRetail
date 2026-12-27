# Aissatou Diallo / NovaRetail
"""Contrôle de concordance hors Desktop, en lecture seule.
Installer pandas et openpyxl dans l'environnement des analyses.
"""

from pathlib import Path
from contextlib import closing
import json, gzip, base64, re, sqlite3, zipfile
import xml.etree.ElementTree as et
import pandas as pd
import openpyxl
from openpyxl.utils.cell import range_boundaries

root = Path(__file__).resolve().parents[1]
dbfile = next((root / "04_SQL").glob("*.sqlite"))
name = dbfile.stem
model = json.loads(
    next(root.glob("01_*/P/*.SemanticModel/model.bim")).read_text(
        encoding="utf8"
    )
)["model"]
source = next((root / "03_Excel").glob("*_Sources.xlsx"))


def compare(left, right, cols):
    def norm(d):
        return d[cols].sort_values(cols, kind="stable").reset_index(drop=True)

    pd.testing.assert_frame_equal(
        norm(left), norm(right), check_dtype=False, atol=1e-7, rtol=1e-12
    )


def decoder(partition):
    txt = "\n".join(partition["source"]["expression"])
    morceaux = re.findall(
        r'"([a-zA-Z0-9/+=]+)"',
        txt.split("Binary.FromText(", 1)[1].split("BinaryEncoding.Base64", 1)[0],
    )
    brut = gzip.decompress(base64.b64decode("".join(morceaux)))
    return pd.DataFrame(json.loads(brut))


def main():
    with closing(sqlite3.connect(dbfile.as_uri() + "?mode=ro", uri=True)) as db:

        def req(s):
            return pd.read_sql_query(s, db)

        assert db.execute("pragma integrity_check").fetchone() == ("ok",)
        assert db.execute("pragma foreign_key_check").fetchall() == []
        controles = req((root / "04_SQL/90_Recette.sql").read_text(encoding="utf8"))
        print(controles.to_string(index=False))
        assert controles["Conforme"].eq(1).all()
        with zipfile.ZipFile(source) as xl:
            tables = [
                et.fromstring(xl.read(f)).attrib
                for f in xl.namelist()
                if f.startswith("xl/tables/table") and f.endswith(".xml")
            ]
            references = {t["displayName"]: t["ref"] for t in tables}
        with closing(
            openpyxl.load_workbook(source, read_only=True, data_only=True)
        ) as book:
            named = 0
            for t in model["tables"]:
                n = t["name"]
                part = t["partitions"][0]
                frame = decoder(part)
                cols = list(frame)
                ident = re.search(
                    r'Item="([^"]+)"', "\n".join(part["source"]["expression"])
                )
                if not ident:
                    continue
                tableid = ident.group(1)
                x, y, X, Y = range_boundaries(references[tableid])
                rows = list(
                    book[n].iter_rows(
                        min_row=y, max_row=Y, min_col=x, max_col=X, values_only=True
                    )
                )
                excel = pd.DataFrame(rows[1:], columns=rows[0])
                compare(frame, excel, cols)
                named += 1
                if name == "NovaRetail":
                    sql = req('SELECT * FROM "' + n + '"')
                elif n == "Sites":
                    sql = req(
                        "SELECT s.*,p.Score,p.Rang FROM Sites s join Previsions p using (Site) where MoisCible=202601"
                    )
                elif n == "Previsions":
                    sql = req("SELECT * FROM Previsions WHERE Cible>=0")
                elif n == "Calendrier":
                    sql = req("SELECT DISTINCT Periode, Annee, Mois FROM v_parc")
                elif n == "Mensuel":
                    sql = req("SELECT * FROM v_parc")
                else:
                    sql = req("SELECT * FROM Evaluation")
                fields = [k for k in cols if k in sql]
                compare(frame, sql, fields)
                print(
                    f"{n} : {len(frame):,} lignes, {len(cols)} champs Excel, {len(fields)} champs SQLite concordants"
                )
            assert named == len(references)
        if name == "Habitat360":
            t = next(t for t in model["tables"] if t["name"] == "Comparatif")
            score = decoder(t["partitions"][0])
            compare(
                score,
                pd.read_csv(root / "07_Data/Test_3_modeles.csv.gz"),
                list(score),
            )
            print("Trois modèles, 5 184 scores du test concordants.")
        print(
            "Contrôles réussis. Les expressions DAX, M et la sécurité restent à tester dans Desktop."
        )


if __name__ == "__main__":
    main()
