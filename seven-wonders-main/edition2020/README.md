# Planches graphiques

Le menu accepte les fichiers WebP, PNG et JPEG de la disposition suivante. La première case est en haut à gauche. Les noms français sont ajoutés lors du rendu.

- **cards.webp** contient 10 colonnes × 8 lignes, sans marge. La dernière rangée contient sept cartes et trois cases vides. Voir `atlasOrder` dans jeu.html pour la correspondance.
- **boards.webp** contient les sept faces Jour suivies des sept faces Nuit. L’ordre est Gizeh, Babylone, Olympie, Rhodes, Éphèse, Alexandrie et Halicarnasse. Huit rangées complètent la bande fournie, Ur et Carthage Jour puis Nuit, Abou Simbel et Rome Jour puis Nuit. Le menu accepte également une bande de 14 rangées.

Pour inclure les planches dans la distribution autonome, placer ces fichiers ici et exécuter `python ../portable.py` depuis le dossier web. Les fichiers de même nom en .png ou .jpg sont acceptés si le .webp est absent. Les planches Leaders et Édifice se trouvent dans le dossier extensions.

Après la génération, lancer `node audit.cjs` et `node test_extensions.cjs` depuis seven-wonders-main pour vérifier le moteur. Depuis web, lancer `python -m unittest test_rooms test_sso` avec les dépendances de requirements.txt installées.
