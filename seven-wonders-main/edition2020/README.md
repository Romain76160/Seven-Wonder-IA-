# Planches graphiques

Le menu accepte les fichiers PNG et JPEG de la disposition suivante. La première case est en haut à gauche. Les noms français sont ajoutés lors du rendu.

- **cards.jpg** contient 10 colonnes × 8 lignes, sans marge. La dernière rangée contient sept cartes et trois cases vides. Voir `atlasOrder` dans jeu.html pour la correspondance.
- **boards.jpg** contient les sept faces Jour suivies des sept faces Nuit. L’ordre est Gizeh, Babylone, Olympie, Rhodes, Éphèse, Alexandrie et Halicarnasse.

Pour inclure les planches dans la distribution autonome, placer ces fichiers ici et exécuter `python ../portable.py` depuis le dossier web. Les extensions .png et .jpeg sont également acceptées. Sans ces fichiers, le générateur utilise les illustrations intégrées du projet.

Après la génération, lancer `node audit.cjs` depuis seven-wonders-main pour vérifier le moteur. Depuis web, lancer `python -m unittest test_rooms test_sso` avec les dépendances de requirements.txt installées.
