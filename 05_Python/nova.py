# Aissatou Diallo / NovaRetail
"""NovaRetail. Générer, contrôler, charger SQLite et projeter les ventes."""

from pathlib import Path
import json, sqlite3
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "07_Data"
SQL = ROOT / "04_SQL"
Z = ["Nord", "Ouest", "Sud", "Est", "Web"]
CAT = ["Maison", "Mode", "Beauté", "Loisirs"]
P = [
    "Lampe Alba",
    "Fauteuil Iro",
    "Vase Onda",
    "Trench Léo",
    "Sac Nola",
    "Pull Lima",
    "Eau Iris",
    "Crème Lune",
    "Sérum Sola",
    "Vélo Zéphyr",
    "Casque Alto",
    "Gourde Koa",
]
BASE = [89, 245, 49, 159, 119, 75, 81, 45, 66, 315, 109, 34]


def frame(cols, rows):
    return pd.DataFrame(rows, columns=cols.split())


def generate():
    rng = np.random.default_rng(440)
    t = {
        "Regions": frame("Zone", [[z] for z in Z]),
        "Fournisseurs": frame(
            "Fournisseur Nom", enumerate(["Orbe", "Tisséo", "Néroli", "Plein Air"])
        ),
        "Produits": frame(
            "Produit Libelle Famille Fournisseur",
            [(i, p, CAT[i // 3], i // 3) for i, p in enumerate(P)],
        ),
        "Clients": frame(
            "Client Segment",
            [(i, ["Club", "Standard", "Découverte"][i % 3]) for i in range(2400)],
        ),
        "Sites": frame(
            "Site Zone Canal Enseigne",
            [
                (
                    i,
                    Z[i % 4] if i < 150 else "Web",
                    "Boutique" if i < 150 else "Internet",
                    f"NR {i+1:03d}" if i < 150 else "E-shop",
                )
                for i in range(151)
            ],
        ),
        "Dates": frame(
            "Periode Annee Mois",
            [(a * 100 + m, a, m) for a in range(2022, 2026) for m in range(1, 13)],
        ),
    }
    ventes = []
    for d, a, m in t["Dates"].itertuples(index=False, name=None):
        high = int(a == 2025)
        saison = [0.9, 0.72, 0.86, 0.94, 1, 0.92, 1.14, 0.77, 0.98, 1.07, 1.41, 1.65][
            m - 1
        ]
        for site in range(151):
            web = int(site == 150)
            mult = [1.16, 1.04, 1.12, 0.93][site % 4] if not web else 1.07
            # Tickets représentatifs. La pondération de 200 est la même à chaque date.
            n = rng.poisson(
                (2.6 + web * 86)
                * saison
                * mult
                * (1 + 0.047 * (a - 2022) + high * (0.06 + 0.14 * web))
            )
            for j in range(n):
                k = int(
                    rng.choice(
                        4,
                        p=(
                            [0.27, 0.33, 0.23, 0.17]
                            if not high
                            else [0.24, 0.36, 0.21, 0.19]
                        ),
                    )
                )
                i = k * 3 + rng.integers(3)
                pr = round(
                    BASE[i] * 100 * (1.023 ** (a - 2022)) * rng.uniform(0.97, 1.03)
                )
                discount = max(
                    0,
                    rng.normal(
                        0.055
                        + 0.04 * web
                        + 0.045 * (m in [1, 7, 11])
                        + 0.007 * k
                        + high * [0.008, 0.054, 0.007, 0.02][k],
                        0.054,
                    ),
                )
                cout = round(
                    BASE[i]
                    * 100
                    * [0.57, 0.49, 0.40, 0.61][k]
                    * 1.028 ** (a - 2022)
                    * (1 + high * [0.025, 0.039, 0.021, 0.072][k])
                )
                seg = int(rng.choice(3, p=[0.48, 0.32, 0.2]))
                client = 3 * rng.integers([300, 640, 800][seg]) + seg
                q = 1 + rng.poisson(0.55 * (1 - discount) ** (-1.35))
                ventes.append(
                    [
                        len(ventes) + 1,
                        d,
                        site,
                        i,
                        client,
                        q,
                        200,
                        pr,
                        round(pr * discount),
                        cout,
                    ]
                )
    v = frame("Ticket Periode Site Produit Client Qte Poids Prix Rabais Cout", ventes)
    brut = pd.concat([v, v.iloc[:13]], ignore_index=True)
    brut.loc[len(brut)] = [0, 202501, 151, 2, 0, -1, 200, 89, 0, 60]
    brut.to_csv(
        OUT / "Ventes_brutes.csv.gz",
        index=False,
        compression={"method": "gzip", "mtime": 0},
    )
    return t


def clean(t):
    v = pd.read_csv(OUT / "Ventes_brutes.csv.gz")
    distinct = v.drop_duplicates()
    assert distinct.Ticket.is_unique, "Conflit sur une clé"
    good = (
        (distinct.Qte > 0)
        & (distinct.Cout > 0)
        & (distinct.Poids > 0)
        & (distinct.Rabais >= 0)
        & (distinct.Prix > distinct.Rabais)
        & distinct.notna().all(axis=1)
    )
    for field, dim in [
        ("Site", "Sites"),
        ("Produit", "Produits"),
        ("Client", "Clients"),
        ("Periode", "Dates"),
    ]:
        good &= distinct[field].isin(t[dim][field])
    print("Doublons", len(v) - len(distinct), "rejets", sum(~good))
    distinct[~good].to_csv(OUT / "Rejets.csv", index=False)
    t["Ventes"] = distinct[good].copy()
    t["Ventes"].to_csv(
        OUT / "Ventes_nettoyees.csv.gz",
        index=False,
        compression={"method": "gzip", "mtime": 0},
    )
    return t["Ventes"].merge(t["Sites"], on="Site", validate="m:1")


def plan(t, v):
    rng = np.random.default_rng(172)
    v["CA"] = v.Qte * v.Poids * (v.Prix - v.Rabais) / 100
    v["Achat"] = v.Qte * v.Poids * v.Cout / 100
    ag = v.groupby(["Periode", "Zone", "Produit"]).Achat.sum()
    rev = v.groupby(["Periode", "Zone"]).CA.sum()
    charges = []
    stocks = []
    budget = []
    for d, a, m in t["Dates"].itertuples(index=False, name=None):
        for z in Z:
            # Budget de démonstration sur le mois homologue. Base calibrée en 2022.
            ref = rev.loc[max(d - 100, 202200 + m), z]
            target = round(ref * (1.18 if z == "Web" else 1.10))
            budget.append([d, z, target, round(target * 0.145)])
            frais = round(
                (785000 if z != "Web" else 1030000)
                * 1.055 ** (a - 2022)
                * (1 + 0.045 * (a == 2025))
                * (1 + 0.09 * (m > 10))
            )
            charges.append([d, z, frais])
            for i in range(len(P)):
                x = ag.get((d, z, i), 0)
                stock = round(
                    (x + 4500) * rng.uniform(0.68, 1.64) * (1 + 0.7 * (i == 4))
                )
                slow = round(stock * (0.27 if i == 4 else rng.uniform(0.02, 0.09)))
                stocks.append(
                    [
                        d,
                        z,
                        i,
                        stock,
                        slow,
                        int(rng.random() < (0.25 if i == 9 else 0.055)),
                        round(x * (0.012 + 0.007 * (a == 2025) + 0.019 * (i == 4))),
                    ]
                )
    t.update(
        Charges=frame("Periode Zone Frais", charges),
        Stocks=frame("Periode Zone Produit Valeur Dormant Rupture Perte", stocks),
        Budget=frame("Periode Zone Cible Objectif", budget),
    )


def project(s):
    """Origine fixe. Apprendre la croissance sur le même mois douze mois avant."""
    u = s[["Periode", "Zone", "CA"]].sort_values(["Zone", "Periode"]).copy()
    u["N1"] = u.groupby("Zone").CA.shift(12)
    u["Mois"] = u.Periode % 100
    u["Web"] = (u.Zone == "Web").astype(int)
    u["Index"] = u.Zone.map(dict(zip(Z, range(5))))

    def predict(train, test):
        x = train.dropna()
        features = ["Mois", "Web", "Index", "N1"]
        forest = RandomForestRegressor(
            n_estimators=220, min_samples_leaf=7, random_state=41
        )
        forest.fit(x[features], x.CA / x.N1)
        return (forest.predict(test[features]) * test.N1).round().astype(int)

    test = u[u.Periode >= 202501].copy()
    test["RF"] = predict(u[u.Periode < 202501], test)
    test["Projection"] = predict(u, test.assign(N1=test.CA))
    test["ErreurRF"] = (test.CA - test.RF).abs()
    test["ErreurNaive"] = (test.CA - test.N1).abs()
    scores = {k: test["Erreur" + k].sum() / test.CA.sum() for k in ["RF", "Naive"]}
    if scores["RF"] >= scores["Naive"]:
        test["Projection"] = test.CA
    print("WAPE", scores, "Prévision", test.Projection.sum())
    return test[
        ["Periode", "Zone", "RF", "Projection", "ErreurRF", "ErreurNaive"]
    ].reset_index(drop=True)


def elasticity(v):
    # Log de la quantité par ticket selon le prix net, avec effets fixes.
    k = v.assign(Mois=v.Periode % 100, Annee=v.Periode // 100)
    controls = pd.get_dummies(
        k[["Mois", "Annee", "Zone", "Produit"]].astype(str),
        drop_first=True,
        dtype=float,
    )
    X = np.column_stack([np.ones(len(v)), np.log(v.Prix - v.Rabais), controls])
    y = np.log(v.Qte.to_numpy())
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    resid = y - X @ b
    A = np.linalg.inv(X.T @ X)
    meat = X.T @ ((resid**2)[:, None] * X)
    se = np.sqrt((A @ meat @ A)[1, 1])
    return [float(b[1]), float(se)]


def database(t):
    dest = SQL / "NovaRetail.sqlite"
    c = sqlite3.connect(":memory:")
    c.execute("PRAGMA foreign_keys=ON")
    pk = {
        "Stocks": "Periode,Zone,Produit",
        "Budget": "Periode,Zone",
        "Charges": "Periode,Zone",
        "Previsions": "Periode,Zone",
    }
    keys = {v.columns[0]: k for k, v in t.items() if k not in pk}
    ddl = []
    for name, df in t.items():
        cols = []
        for f, dtype in df.dtypes.items():
            typ = {"i": "INTEGER", "f": "REAL", "O": "TEXT"}[dtype.kind]
            fk = f" REFERENCES {keys[f]}({f})" if f in keys and keys[f] != name else ""
            cols.append(f"{f} {typ} NOT NULL{fk}")
        cols.append("PRIMARY KEY(" + pk.get(name, df.columns[0]) + ")")
        ddl.append("CREATE TABLE " + name + " (\n  " + ",\n  ".join(cols) + "\n);")
        c.execute(ddl[-1])
        c.executemany(
            "INSERT INTO " + name + " VALUES (" + ",".join("?" * len(df.columns)) + ")",
            df.itertuples(index=False, name=None),
        )
    (SQL / "00_tables.sql").write_text(
        "PRAGMA foreign_keys=ON;\n" + "\n".join(ddl), encoding="utf8"
    )
    c.executescript((SQL / "01_vues.sql").read_text(encoding="utf8"))
    c.executescript((SQL / "02_metier.sql").read_text(encoding="utf8"))
    assert not c.execute("PRAGMA foreign_key_check").fetchall()
    assert c.execute("SELECT count(*) FROM Flux").fetchone()[0] == len(t["Ventes"])
    c.commit()
    if "Previsions" in t:
        with sqlite3.connect(dest) as db:
            c.backup(db)
    return c


def run():
    OUT.mkdir(exist_ok=True)
    t = generate()
    v = clean(t)
    plan(t, v)
    c = database(t)
    m = pd.read_sql("SELECT * FROM Mensuel ORDER BY Periode,Zone", c)
    assert len(m) == 240
    print(m.groupby(m.Periode // 100).sum(numeric_only=True).T.to_string())
    t["Previsions"] = project(m)
    b, se = elasticity(v)
    print("Elasticité et écart-type", b, se, len(v))
    database(t).close()
    return t, m, b, se


if __name__ == "__main__":
    run()
