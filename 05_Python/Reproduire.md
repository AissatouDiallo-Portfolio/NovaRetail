# Rejouer l’analyse

Aissatou Diallo / NovaRetail

Les commandes ci-dessous partent de la racine du projet extrait, sur Windows avec Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r 05_Python/requirements.txt
.\.venv\Scripts\python.exe 17_Tests/Verifier_structure.py
.\.venv\Scripts\python.exe 17_Tests/Concordance.py
.\.venv\Scripts\python.exe 06_DL/Comparer.py
```

Les deux scripts du dossier 17 lisent les sources sans les écraser. `Comparer.py` remet à jour ses deux tableaux CSV locaux. Les fichiers accompagnant les modèles ne sont jamais téléchargés depuis une source extérieure.

Pour le carnet, utilisez VS Code ou Jupyter avec cet interpréteur et le dossier 05 comme répertoire de travail. Si nécessaire, installez `jupyterlab` et `ipykernel` dans l’environnement. Ouvrez `NovaRetail.ipynb` et lancez toutes les cellules dans l’ordre. La connexion SQLite du carnet est en lecture seule.

## Reconstitution complète

Dans une copie de travail distincte, lancez `python 05_Python/nova.py` avec l’environnement activé. Le générateur écrit des fichiers locaux et reconstruit la base. Les classeurs Excel, les instantanés PBIP et les supports visuels restent figés. Si vous modifiez les hypothèses du générateur, republiez les sources correspondantes et refaites les contrôles avant comparaison.

Le panel est généré avec un poids constant de 200. Les montants des tickets sont unitaires et libellés en centimes. La vue `Flux` convertit une seule fois en euros.
