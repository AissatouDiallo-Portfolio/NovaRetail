# Aissatou Diallo / NovaRetail
"""Prévisions à origine fixe. Aucun ajustement sur les résultats de 2025.
Usage : python Comparer.py. Réécrit uniquement les deux fichiers de ce dossier.
"""

from pathlib import Path
import sqlite3
from contextlib import closing
import numpy as np
import pandas as pd
from sklearn.compose import TransformedTargetRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

ICI = Path(__file__).resolve().parent
DB = ICI.parent / "04_SQL" / "NovaRetail.sqlite"
GRAINES = (17, 41, 63)


def comparer():
    with closing(sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)) as con:
        data = pd.read_sql_query(
            "SELECT Periode,Zone,CA FROM Mensuel ORDER BY Zone,Periode", con
        )
        reference = pd.read_sql_query("SELECT Periode,Zone,RF FROM Previsions", con)
    data["Annee"] = data.Periode // 100
    data["N1"] = data.groupby("Zone").CA.shift(12)
    data["Origine"] = data.groupby("Zone").Periode.shift(12)
    data = data.dropna().copy()
    assert (data.Periode - data.Origine == 100).all() and (data.N1 > 0).all()
    angle = (data.Periode % 100 - 1) * np.pi / 6
    data["Sinus"] = np.sin(angle)
    data["Cosinus"] = np.cos(angle)
    categories = pd.get_dummies(data.Zone, dtype=float, prefix="zone")
    x = pd.concat([data[["N1", "Sinus", "Cosinus"]], categories], axis=1)
    y = data.CA / data.N1
    result = []
    for exercice in (2024, 2025):
        entrainement = data.Annee < exercice
        test = data.Annee == exercice
        evalset = data.loc[test, ["Periode", "Zone", "CA", "N1"]].copy()
        assert len(evalset) == 60 and data.loc[test, "Origine"].max() < exercice * 100
        for seed in GRAINES:
            # Les deux normalisations sont apprises sur le passé uniquement.
            reseau = TransformedTargetRegressor(
                regressor=make_pipeline(
                    StandardScaler(),
                    MLPRegressor(
                        hidden_layer_sizes=(12, 6),
                        activation="tanh",
                        alpha=3.0,
                        max_iter=1200,
                        solver="lbfgs",
                        random_state=seed,
                    ),
                ),
                transformer=StandardScaler(),
            )
            reseau.fit(x[entrainement], y[entrainement])
            evalset[f"MLP_{seed}"] = (
                (evalset.N1 * reseau.predict(x[test])).clip(lower=0).round()
            )
        evalset["MLP_median"] = evalset[[f"MLP_{s}" for s in GRAINES]].median(axis=1)
        if exercice == 2025:
            evalset = evalset.merge(reference, on=["Periode", "Zone"], validate="1:1")
            assert len(evalset) == 60
        result.append(evalset)
    detail = pd.concat(result, ignore_index=True)
    lines = []
    for exercice, cohorte in detail.groupby(detail.Periode // 100):
        for zone, g in [("Total", cohorte), *list(cohorte.groupby("Zone"))]:
            for m in ["N1", "MLP_median", "RF", *[f"MLP_{s}" for s in GRAINES]]:
                if g[m].isna().all():
                    continue
                erreur = g[m] - g.CA
                assert not erreur.isna().any()
                lines.append(
                    dict(
                        Exercice=exercice,
                        Zone=zone,
                        Modele=m,
                        N=len(g),
                        WAPE=erreur.abs().sum() / g.CA.sum(),
                        Biais=erreur.sum() / g.CA.sum(),
                        MAE_euros=erreur.abs().mean(),
                        RMSE_euros=np.sqrt((erreur**2).mean()),
                    )
                )
    return detail, pd.DataFrame(lines)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        detail, synthese = comparer()
    for nom, table in [("Erreurs", synthese), ("Estimations", detail)]:
        table.to_csv(
            ICI / (nom + ".csv"),
            sep=";",
            encoding="utf-8-sig",
            decimal=",",
            index=False,
            float_format="%.8f",
        )
    print(synthese[synthese.Zone == "Total"].to_string(index=False))
