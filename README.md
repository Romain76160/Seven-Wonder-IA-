# Seven Wonders IA

[Télécharger le jeu HTML](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders.html) · [Télécharger Docker](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders-Docker.zip)

Ouvre le fichier HTML dans ton navigateur pour jouer hors ligne contre deux adversaires. Trois cités distinctes sont tirées au sort parmi les sept merveilles à chaque nouvelle partie. Après le tirage, utilise **Retourner** pour comparer les faces A et B avant de confirmer. Les deux adversaires restent sur la face A. Les sauvegardes de la version à trois cités restent propres à cette ancienne version. La dernière partie en cours se sauvegarde dans le navigateur si le stockage local est disponible. Cette adaptation solo simplifiée est indépendante du [projet Kotlin multijoueur](seven-wonders-main/).

Pour héberger le jeu avec le cookie SSO TeamAmour, suis le [guide Docker](seven-wonders-main/web/). Le SSO protège uniquement la version hébergée. Le fichier autonome est public. Les paramètres du SSO réel restent à vérifier.

## Galerie initiale


Projet expérimental pour comparer des agents dans un jeu de draft et de développement de cités.

Ouvrir [la galerie](assets/index.html) dans un navigateur. Les identifiants de [catalogue.json](assets/catalogue.json) permettent de séparer les données de simulation de leur présentation. Les symboles Unicode dépendent de la police disponible.

Après toute modification du catalogue, lancer `python3 tools/check_assets.py` depuis la racine pour le valider et reconstruire la galerie hors ligne. Python 3.10+ suffit.

Pour ajouter une illustration, placer le fichier dans assets/images et ajouter les champs file (chemin relatif à assets), source et licence à l’entrée correspondante. Vérifier les droits de diffusion avant publication. Réserver assets/local aux fichiers de travail exclus de Git.

Ce premier lot contient uniquement des symboles génériques pour l’interface.
