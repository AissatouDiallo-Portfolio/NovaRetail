# NovaRetail | Contrôles hors Power BI Desktop

Aissatou Diallo / NovaRetail

## Exécuté sur cette édition

- Base ouverte en lecture seule. Vérifications SQLite `integrity_check` et `foreign_key_check` sans anomalie. Les huit tests de `04_SQL/90_Recette.sql` renvoient chacun 1.
- Les données du modèle ont été décodées et comparées aux lignes des tableaux structurés d’Excel. Les valeurs numériques acceptent une tolérance absolue de 10⁻⁷ et relative de 10⁻¹².
- Le script `nova.py` a été exécuté dans une copie distincte. Les cellules de code du carnet ont été rejouées dans l’ordre avec les assertions, puis le comparatif du dossier 06 a été exécuté.
- La structure du rapport comprend 11 pages dont 2 pages techniques, 242 conteneurs, 91 actions et 9 signets. Les cibles, les références et les coordonnées ont été vérifiées statiquement.
- Le modèle comporte 18 tables, 71 mesures et 15 relations. Le script standard contrôle le sens des filtres, la présence des clés et les chiffres des 5 périmètres locaux à partir des instantanés.

Le modèle réconcilie 27 242 tickets, 2 880 inventaires et 240 couples zone et mois. Les 11 tables sources Excel concordent intégralement avec leurs données embarquées et SQLite. Sur 2025, la forêt donne 15,90 % de WAPE contre 16,10 % pour la reconduction et 16,16 % pour le réseau médian. La projection 2026 s’élève à 279 370 771 €.

## Rejouer

Depuis la racine extraite, lancez `python 17_Tests/Verifier_structure.py` puis `python 17_Tests/Concordance.py`. Le premier script utilise la bibliothèque standard Python. Le second utilise les dépendances du dossier 05. Les journaux locaux sont regroupés sous `Controles_sources`.

## À faire dans Desktop

Après chargement des données, lancer les 14 contrôles de `01_BI/DAX/Verification.dax` dans la vue Requête DAX hors rôle. Comparer la sortie de `Perimetres.dax` aux références du fichier `Attendus_RLS.csv`. Refaire les essais dans le rapport via **Afficher comme**, un rôle à la fois. Vérifier les interactions, l’infobulle, les filtres de période, la réinitialisation et l’extraction. Enregistrer un PBIX puis le rouvrir sur une machine distincte.

La vérification structurelle ne calcule pas les expressions dans le moteur Microsoft et ne juge pas le rendu de l’écran. Aucun passage dans Desktop, test réel de RLS, calcul VBA ou contrôle d’un PBIX n’est revendiqué.
