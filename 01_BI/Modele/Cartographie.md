# NovaRetail | Chemins de filtre

Aissatou Diallo / NovaRetail

Les flèches suivent la propagation depuis les tables de référence vers le détail. Une flèche pointillée indique une relation inactive. Les paramètres de scénario peuvent rester sans relation physique.

```mermaid
flowchart LR
  T1["Fournisseurs"] --> T2["Produits"]
  T0["Regions"] --> T4["Sites"]
  T5["Dates"] --> T6["Ventes"]
  T4["Sites"] --> T6["Ventes"]
  T2["Produits"] --> T6["Ventes"]
  T3["Clients"] --> T6["Ventes"]
  T5["Dates"] --> T7["Charges"]
  T0["Regions"] --> T7["Charges"]
  T5["Dates"] --> T8["Stocks"]
  T0["Regions"] --> T8["Stocks"]
  T2["Produits"] --> T8["Stocks"]
  T5["Dates"] --> T9["Budget"]
  T0["Regions"] --> T9["Budget"]
  T5["Dates"] --> T10["Previsions"]
  T0["Regions"] --> T10["Previsions"]
```

## Lecture du modèle

Le CA net de l’exercice antérieur atteint 237 539 470 €. Vérifier également que le solde de réconciliation des effets est nul.

La prévision de ventes 2026 totalise 279 370 771 €. La comparaison sur 2025 doit rester distincte des montants projetés.

Les ventes peuvent être filtrées plus finement que certaines charges. Contrôler le niveau d’analyse avant d’attribuer un budget ou une charge commune à un produit.

## Habilitations

Les rôles restreignent des périmètres de lecture. Pour tester, ouvrir Modélisation, choisir Afficher comme et activer un seul rôle. Vérifier les totaux, le détail, les exclusions et le comportement après effacement. Les comptes et groupes se gèrent dans le service Power BI si le rapport est publié. Les droits de modification du modèle et les appartenances multiples demandent une vérification distincte.

Le fichier transmis peut être inspecté ou modifié par son destinataire. Les données intégrées à cet exercice sont simulées. Un rôle ne protège pas les copies locales des sources.

## Traçabilité

[Indicateurs et formules](Indicateurs.csv) · [Champs](Champs.csv) · [Relations et clés](Relations.csv) · [Permissions de lecture](Habilitations.csv)

La source de référence est le modèle sémantique du projet PBIP. Les exports Power Query et DAX séparés sont des copies pour lecture. Toute mise à jour impose de versionner les entrées, de rapprocher les agrégats et de rejouer la recette.
