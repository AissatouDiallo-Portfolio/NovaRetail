<p><a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/"><img src="visuels/projets.png" width="129" alt="Mes projets"></a> &nbsp; <a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/#NR/video"><img src="visuels/lecture.png" width="154" alt="Vidéo Power BI"></a> <a href="09_Note/NovaRetail_Synthese.pdf"><img src="visuels/fiche.png" width="147" alt="Synthèse PDF"></a> <a href="#fichiers-et-code"><img src="visuels/sources.png" width="162" alt="Fichiers et code"></a></p>

<img src="visuels/entete.jpg" width="100%" alt="NovaRetail · Pourquoi les ventes progressent-elles alors que l’EBITDA baisse ?">

<table><tr><td width="43%"><a href="https://aissatoudiallo-portfolio.github.io/Horizon-Group/#NR/video"><img src="visuels/demo.jpg" width="100%" alt="Voir la vidéo Power BI · NovaRetail"></a></td><td valign="middle"><strong>En 2025, les achats absorbent 33,53 M€ des 34,55 M€ de ventes supplémentaires. La hausse de 7,53 M€ des frais fixes et des pertes fait ensuite reculer l’EBITDA.</strong><br><br>Je testerais une baisse des remises d’un point pendant huit semaines. Je comparerais la marge et les volumes des boutiques participantes à ceux d’un groupe témoin.</td></tr></table>

| Ventes sur un an | EBITDA sur un an | Écart au budget |
| :--- | :--- | :--- |
| **+14,5 %** | **−16,3 %** | **−5,08 M€** |

Aissatou Diallo · Données simulées · [Télécharger la vidéo MP4](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/14_Videos/NR_PowerBI_Aissatou_Diallo.mp4) · [Rapport détaillé](08_Analyse/NovaRetail_Rapport.pdf)

## Ma démarche

Je rapproche les ventes nettes, les achats, les frais fixes et les pertes de 150 boutiques et du site marchand. Je compare les exercices 2024 et 2025, puis je simule l’effet d’une remise plus faible selon le volume de ventes perdu.

**Point de vigilance**

À prix et assortiment constants, une baisse de volume de 3,01 % suffirait à annuler le gain attendu, avant les frais de déploiement.

## Fichiers et code

<a href="https://github.com/AissatouDiallo-Portfolio/NovaRetail/archive/refs/heads/main.zip"><img src="visuels/zip.png" width="152" alt="Télécharger le projet complet en ZIP"></a>

Pour consulter les résultats sans logiciel supplémentaire, ouvrez la synthèse ou la vidéo. Pour explorer les mesures dans Power BI Desktop, décompressez le ZIP Power BI dans un dossier court et ouvrez **Aissatou_Diallo_NR.pbip** en conservant les dossiers associés. La vidéo illustre le fonctionnement attendu du rapport. Les contrôles locaux sont détaillés dans la [fiche de validation](17_Tests/Validation.pdf).

| Ressource | Contenu | Accès |
| --- | --- | --- |
| Synthèse | Décision proposée et principaux chiffres | [PDF](09_Note/NovaRetail_Synthese.pdf) |
| Analyse détaillée | Hypothèses, résultats et limites | [PDF](08_Analyse/NovaRetail_Rapport.pdf) |
| Power BI | Projet PBIP, modèle et fichiers associés | [ZIP](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/01_BI/NR_BI_Aissatou_Diallo.zip) |
| Guide Power BI | Ouverture du rapport et navigation | [PDF](01_BI/Guide/Guide.pdf) |
| Excel | Classeur de pilotage | [XLSX](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/03_Excel/NovaRetail_Finance.xlsx) |
| Données Excel | Classeur source | [XLSX](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/03_Excel/NovaRetail_Sources.xlsx) |
| SQL | 02_metier.sql | [SQL](04_SQL/02_metier.sql) |
| Base SQLite | Données et vues à interroger | [SQLite](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/04_SQL/NovaRetail.sqlite) |
| Mesures DAX | Définition et calcul des indicateurs | [DAX](01_BI/DAX/Catalogue.dax) |
| Python | Préparation et analyse | [PY](05_Python/nova.py) |
| Notebook | Étapes de calcul et interprétation | [IPYNB](05_Python/NovaRetail.ipynb) |
| Modélisation | Comparaison de modèles et réseau de neurones | [PY](06_DL/Comparer.py) |
| Données | Ventes_nettoyees.csv.gz | [CSV](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/07_Data/Ventes_nettoyees.csv.gz) |
| Présentation | Support de restitution | [PPTX](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/10_Slides/NovaRetail.pptx) |
| Contrôles | Vérifications effectuées et limites | [PDF](17_Tests/Validation.pdf) |
| Vidéo | Aperçu simulé du rapport Power BI | [MP4](https://github.com/AissatouDiallo-Portfolio/NovaRetail/raw/refs/heads/main/14_Videos/NR_PowerBI_Aissatou_Diallo.mp4) |

## Vérifier le résultat

Exécuter la première requête de 02_metier.sql dans NovaRetail.sqlite. L’EBITDA passe de 39 839 876 € en 2024 à 33 339 795 € en 2025, soit une baisse de 6 500 081 €.

[Requêtes SQL](04_SQL) · [Scripts Python](05_Python) · [Données](07_Data) · [Documentation Power BI](01_BI) · [Tests](17_Tests)

---

© Aissatou Diallo · [Conditions de réutilisation](NOTICE.md) · [Mes projets](https://aissatoudiallo-portfolio.github.io/Horizon-Group/)
