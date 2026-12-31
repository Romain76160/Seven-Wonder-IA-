# Seven Wonders IA

[Télécharger le jeu HTML](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders.html) · [Télécharger Docker](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders-Docker.zip)

## Choisir une édition

Dans **Nouvelle partie**, choisis **Classique** pour les cartes et merveilles A/B de la version précédente, ou **2020** pour les cartes révisées et les faces Jour/Nuit. Le navigateur mémorise ton choix et conserve une sauvegarde solo par édition. Pour reprendre une partie, sélectionne son édition.

En ligne, le choix de l’hôte s’applique à tout le salon, y compris aux revanches. Crée un nouveau salon pour changer d’édition.

## Adaptation de l’édition 2020

Le mode 2020 utilise le catalogue de 77 cartes distinctes, les chaînages révisés et les 14 faces Jour et Nuit. Les parties déjà commencées conservent leurs anciennes règles. Les valeurs sont transcrites depuis les planches fournies et les fiches de l’éditeur. Les petits symboles de coût restent à confirmer sur des images haute définition.

Le fichier HTML et Docker utilisent les illustrations du projet avec les noms français. Trois illustrations sont réutilisées pour le Ludus, le Castrum et les Décorateurs. Le menu **Illustrations personnalisées** permet de charger les deux planches sur l’appareil pour la session. [Format et intégration des planches](seven-wonders-main/edition2020/README.md).

## Jouer à 3, 4, 5, 6 ou 7

En ouvrant le HTML hors ligne, choisis le nombre total de places puis **Jouer avec les bots**. La partie solo se sauvegarde dans ton navigateur.

Sur le serveur, choisis le nombre de places et clique sur **Créer un salon**. Partage le lien ou le code. Attends les invités avant de lancer, car les bots prennent les places restantes. Chaque humain choisit sa face selon l’édition. Seuls les deux voisins directs participent aux échanges et aux conflits.

Cette adaptation HTML reste indépendante du [projet Kotlin](seven-wonders-main/).

Pour héberger le jeu avec le cookie SSO TeamAmour, suis le [guide Docker](seven-wonders-main/web/). Le SSO protège uniquement la version hébergée. Le fichier autonome est public. Les paramètres du SSO réel restent à vérifier.

## Galerie initiale


Projet expérimental pour comparer des agents dans un jeu de draft et de développement de cités.

Ouvrir [la galerie](assets/index.html) dans un navigateur. Les identifiants de [catalogue.json](assets/catalogue.json) permettent de séparer les données de simulation de leur présentation. Les symboles Unicode dépendent de la police disponible.

Après toute modification du catalogue, lancer `python3 tools/check_assets.py` depuis la racine pour le valider et reconstruire la galerie hors ligne. Python 3.10+ suffit.

Pour ajouter une illustration, placer le fichier dans assets/images et ajouter les champs file (chemin relatif à assets), source et licence à l’entrée correspondante. Vérifier les droits de diffusion avant publication. Réserver assets/local aux fichiers de travail exclus de Git.

Ce premier lot contient uniquement des symboles génériques pour l’interface.

Les réglages audio séparent musique et effets. La musique est coupée au premier lancement. Chaque âge a sa piste.

Dans un salon, chaque invité doit se déclarer prêt. Tu peux annuler ton choix tant que le tour reste en attente. L’hôte peut régler le chrono et proposer une revanche. Voir les [instructions Docker et sauvegardes](seven-wonders-main/web/README.md).
