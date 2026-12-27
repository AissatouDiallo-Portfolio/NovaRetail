# NovaRetail | Guide de lecture du modèle

Aissatou Diallo / NovaRetail

## Prise en main

Ouvrez le projet `Aissatou_Diallo_NR.pbip` avec son dossier de rapport et son dossier de modèle. Le paramètre facultatif `CheminExcel` vide conserve les copies JSON compressées dans les requêtes. Pour relire les tables de gestion depuis Excel, renseignez le chemin absolu local du classeur `NovaRetail_Sources.xlsx` et actualisez. Rétablissez le paramètre vide avant diffusion.

L’édition cible les 48 mois de janvier 2022 à décembre 2025. Power Query contrôle les volumes, les clés, les types, les périodes et certaines bornes métier. Les tables de paramètres restent embarquées. Le changement de source sert à relire le même contrat de données. Changer de période ou de modèle demanderait aussi une mise à jour des contrôles et des instantanés.

## Navigation

Une zone sélectionnée dans le graphique de la synthèse ouvre **Fiche zone** par le menu d’extraction. Sur **Réseau**, la hiérarchie fait passer de la zone au point de vente. Sur **Produits**, elle relie une famille à ses articles.

Le survol du graphique de synthèse appelle une infobulle dédiée. Utilisez **Ctrl + clic** sur les boutons en mode édition. Chaque page conserve ses segments. Le signet **Réinitialiser** rétablit les valeurs de départ de la page. Le bouton **Retour** de la fiche restitue le contexte précédent. Les images, vidéos et la démonstration web montrent la version web de cette même étude. Le rapport PBIP privilégie les graphiques natifs, l’extraction et les segments.

## Périodes et cardinalités

`Dates` étend les 48 mois en 1 461 dates civiles continues. La hiérarchie descend de l’année au trimestre et au mois. Les faits sont mensuels et pointent sur le premier jour. Ne pas interpréter la date comme un suivi quotidien. Les comparaisons N−1 demandent une seule année. La première année ne dispose d’aucun historique antérieur. Pour comparer des plages partielles, sélectionnez des mois contigus.

Les relations vont du côté unique des dimensions vers le côté multiple des faits. Les paramètres de scénario n’ont volontairement pas de relation physique. ## Ventes, coûts et prévisions

Le modèle sépare cinq faits. `Ventes` est au ticket, `Stocks` au mois, produit et zone. `Charges`, `Budget` et `Previsions` sont mensuels par zone. Les produits sont reliés à leur fournisseur. Les ventes passent par les sites pour rejoindre la dimension des zones. Les autres faits rejoignent directement cette dimension.

Les tickets portent un poids de 200. Le chiffre d’affaires net convertit en euros le prix unitaire moins la remise, multiplié par les quantités et le poids. La marge brute retranche les achats. L’EBITDA retranche ensuite les pertes de stock et les charges fixes. Un filtre direct de site, canal, client, fournisseur ou produit rend les indicateurs de résultat complet indisponibles. Les charges ne sont pas ventilées arbitrairement. La marge brute reste disponible.

L’effet volume valorise l’évolution globale des unités à la marge antérieure. Le mix compare ce calcul aux variations référence par référence. Les effets prix catalogue, remises et achats sont valorisés sur les quantités courantes. La variation des pertes et celle des frais complètent le pont. Le contrôle de rapprochement doit être nul, à l’arrondi près.

Les comparaisons temporelles portent sur les exercices observés de 2022 à 2025. Les projections sont calculées en Python puis conservées dans `Previsions` avec le mois de référence du test. **Prévision** affiche le CA 2025 du test et celui du même mois projeté en 2026. Le filtre d’année 2025 de `CA témoin` est volontaire et limité à cette évaluation. Les 15 relations sont actives. Le test et la projection partagent le mois de référence, sans seconde date de comptabilisation.

La simulation applique des variations relatives au prix, au coût, au volume et aux pertes. La remise varie en points de pourcentage. Les frais restent fixes. Au niveau du parc de magasins, retirer un point de remise avec 2 % de volume en moins et 10 % de pertes en moins donne 1 399 386,04 € de variation annuelle. Sans réduction des pertes, le résultat rejoint le scénario de l’analyse écrite, proche de 1,03 M€.


## Accès et gouvernance

La colonne de sécurité est `Regions[Zone]`. Dans **Modélisation**, choisir **Afficher comme** et sélectionner un seul rôle à la fois. Comparer les résultats du rapport avec `17_Tests/Attendus_RLS.csv`. Tester aussi une extraction, la fiche de détail et le retour à la vue globale.

Le rôle `Zone_Nord` doit donner 62 159 638 € de ventes en 2025 et 10 399 803 € d’EBITDA. Les zones Est, Ouest, Sud et Web doivent disparaître du détail et des exports. Les tables de catalogue et le référentiel du panel sont communs. Les identifiants du panel sont synthétiques. Une sécurité sur les personnes demanderait une politique d’accès distincte.

Les filtres RLS sont définis dans le modèle. Les affectations d’utilisateurs et la diffusion contrôlée relèvent du service Power BI. Les rôles cumulés peuvent étendre le périmètre. La distribution du projet source, des données et du fichier modifiable ne constitue pas un contrôle d’accès. Réserver ces livrables à l’étude de données simulées.

## Pièces de référence

Le fichier `Schema_initial.pdf` décrit le modèle de départ. La structure actuelle est celle du fichier `model.bim` et du présent guide. Les requêtes du dossier `Requetes` sont des copies lisibles des partitions. `DAX/Catalogue.dax` rassemble les définitions pour revue. Seules les requêtes `Verification.dax` et `Perimetres.dax` sont destinées à une exécution directe dans la vue Requête DAX.
