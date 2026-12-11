# projet-bioinfo
Le code permet de filtrer les données brutes d'un fichier CSV issu d'une expérience de laboratoire et de générer automatiquement les fichiers CSV traités ainsi que les graphiques correspondants (fèces, caecum et iléon).

## Prérequis et organisation des dossiers

Le programme utilise uniquement Python 3 avec les bibliothèques `math` et `matplotlib`.

Avant de lancer le script, il faut que les 3 dossiers suivants soient présents au même endroit que `main_code_bioinfo.py` :
- `input/` : doit contenir le fichier de données nommé `data.csv`
- `output/` : recevra les 3 fichiers CSV générés (`fecal_data.csv`, `cecal_data.csv`, `ileal_data.csv`)
- `images/` : recevra les 3 graphiques générés (`fecal_graph.png`, `cecal_graph.png`, `ileal_graph.png`)

## Comment lancer le programme

  ### Sur Google Colab (utilisé sur iPad)
1. Importer le fichier `data.csv` dans l'onglet Fichiers à gauche.

2. Exécuter une première cellule pour créer les dossiers et placer le fichier d'entrée :
   ```python
   import os, shutil

   os.makedirs('input', exist_ok=True)
   os.makedirs('output', exist_ok=True)
   os.makedirs('images', exist_ok=True)

   if os.path.exists('data.csv'):
       shutil.copy('data.csv', 'input/data.csv')
       print('OK : fichier prêt')
   else:
       print('Fichier introuvable')

3. Coller le code de main_code_bioinfo.py dans une deuxième cellule et l'exécuter.

4. Récupérer les fichiers générés dans les dossiers output et images.

  ### Sur ordinateur (en local)

  1. Placer le fichier brut dans le dossier input sous le nom data.csv.
  
  2. Exécuter le script : python main_code_bioinfo.py.


## Limitations fonctionnelles

- Dossiers non créés automatiquement : le script ne crée pas les dossiers input, output et images tout seul ; ils doivent exister avant l'exécution sinon le programme plante.

- Nom et format du fichier imposés : le fichier source doit obligatoirement s'appeler data.csv, être séparé par des points-virgules (;) et garder exactement les mêmes colonnes dans le même ordre.

- Gestion des erreurs de données : le programme ne vérifie pas si une case est vide ou si le nombre de bactéries vaut 0 (ce qui provoquerait une erreur avec log10).

- Jour fixe pour le caecum et l'iléon : seules les données du jour expérimental 0 (21e jour de vie) sont récupérées pour les diagrammes en boîte.

- Noms des groupes figés : le code fonctionne uniquement si les traitements dans le fichier s'appellent exactement Antibiotic et Placebo.
