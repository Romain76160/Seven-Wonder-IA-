# Seven Wonders IA

[Télécharger le jeu HTML](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders.html) · [Télécharger Docker](https://github.com/Romain76160/Seven-Wonder-IA-/raw/refs/heads/main/downloads/Seven-Wonders-Docker.zip)

## Choisir une édition

Dans **Nouvelle partie**, choisis **Classique** pour les cartes et merveilles A/B de la version précédente, ou **2020** pour les cartes révisées et les faces Jour/Nuit. Le navigateur mémorise ton choix et conserve une sauvegarde solo par édition. Pour reprendre une partie, sélectionne son édition.

En ligne, le choix de l’hôte s’applique à tout le salon, y compris aux revanches. Crée un nouveau salon pour changer d’édition.

## Ajouter les extensions

Dans **Nouvelle partie**, coche **Leaders**, **Édifice** ou les deux avant de jouer avec les bots ou de créer un salon. Les cases sont désactivées par défaut. Les deux éditions acceptent les extensions. Les nouvelles merveilles rejoignent le tirage aléatoire. Le salon conserve les options de l’hôte pour la revanche.

- **Leaders** ajoute Rome et Abou Simbel. Avec 6 pièces au départ, choisis successivement trois Leaders en passant les autres à droite. Tu gardes la dernière carte reçue. Au début de chaque âge, recrute un Leader, utilise-le pour une étape ou vends-le. La réserve reste privée.
- **Édifice** ajoute Ur et Carthage. Les trois édifices sont au centre du plateau. Un liseré doré indique l’âge en cours. Les jetons numérotés montrent les participants. Clique sur une carte pour voir les cités participantes, les récompenses et les pénalités. Quand tu construis une étape, sélectionne un paiement avec **Participer** pour investir dans le projet de l’âge. Une construction inachevée pénalise les non-participants avant les conflits.
- **Ensemble**, une étape construite avec un Leader permet aussi de participer. Inspecte une cité pour voir ses recrutements, ses participations et ses dettes.

La galerie montre les 55 Leaders, dont les six liés à Cities qui sont exclus du tirage. Les 15 Édifices ont une face projet et une face construite. Certains choix sont automatiques. Si une pénalité exige de défausser une carte, le jeu retire la plus récente de la couleur demandée. Il retire en priorité les victoires de moindre valeur. Les bonus scientifiques et la copie de guilde sont calculés automatiquement.

## Illustrations

Les versions HTML et Docker embarquent les planches fournies. Le mode 2020 affiche les 77 cartes avec leurs noms français et les plateaux Jour/Nuit. Le mode Classique conserve les illustrations de base précédentes. Les quatre merveilles additionnelles utilisent les mêmes planches dans les deux modes. [Format des planches](seven-wonders-main/edition2020/README.md).

Règles consultées sur les pages de Repos Production pour [Leaders](https://www.rprod.com/fr/games/7-wonders/leaders) et [Édifice](https://www.rprod.com/fr/games/7-wonders/edifice).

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
