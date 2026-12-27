# Les réseaux changent-ils la prévision des ventes ?

Aissatou Diallo / NovaRetail

L’historique fournit 240 observations, soit 48 mois pour cinq zones. Après création du décalage de douze mois, 180 lignes sont exploitables. Le petit échantillon limite l’intérêt d’un réseau profond. Cette expérience teste précisément cette limite.

## Protocole

La cible est le rapport du CA d’un mois au CA du même mois un an plus tôt. Les variables comprennent le niveau passé, le mois sous forme cyclique et une indicatrice par zone. Les normalisations sont apprises uniquement sur l’entraînement. Pour 2024, seul 2023 est disponible en entrée supervisée. Pour 2025, 2023 et 2024 sont disponibles. Chaque exercice est prédit en bloc à fin décembre précédent. Les ventes réalisées en cours d’année de test ne sont jamais réutilisées.

Le perceptron possède deux couches cachées de 12 et 6 unités. On retient la médiane de trois initialisations fixées avant calcul. Le témoin reconduit le CA de l’année précédente. La forêt publiée est le modèle du carnet de référence, évalué uniquement sur 2025. Son choix initial ayant tenu compte de 2025, cette comparaison reste rétrospective.

| Méthode | WAPE 2025 | Biais annuel |
|---|---:|---:|
| Forêt aléatoire | 15,90 % | −11,47 % |
| Même mois en N−1 | 16,10 % | −12,70 % |
| Réseau médian | 16,16 % | −12,35 % |

Le réseau améliore le témoin en 2024, puis perd cet avantage en 2025. Les trois approches sous-estiment les ventes. La croissance réelle excède les tendances apprises. Le gain de la forêt sur le témoin reste modeste. Une nouvelle période indépendante permettrait de juger sa stabilité.

`Estimations.csv` donne le résultat de chaque mois et de chaque zone. `Erreurs.csv` détaille les écarts. Le WAPE divise le total des erreurs absolues par le CA réel. Le biais rapporte les erreurs signées au CA réel. MAE et RMSE sont en euros par observation. L’absence de forêt pour 2024 est volontaire. Les estimations de cette expérience ne remplacent pas la projection 2026 du rapport.
