# Comparaison avec la deuxième édition de 7 Wonders

> Audit historique avant migration. Les nouvelles parties intègrent désormais les modifications du catalogue. Voir le [guide actuel](README.md).

Version examinée [a0dce2e](https://github.com/Romain76160/Seven-Wonder-IA-/commit/a0dce2e), moteur HTML et salons, nouvelles parties. Le moteur utilise un catalogue différent de la deuxième édition. Changer les étiquettes des faces laisserait ces écarts en place.

## Comparaison des cartes

J’ai comparé les 68 entrées de bâtiments par âge et les 10 guildes à la fiche française de l’éditeur. Les trois productions grises figurent à deux âges, ce qui donne 75 identifiants distincts. Les rapprochements reposent sur l’effet et la distribution quand la traduction diffère. Les seuils ci-dessous indiquent à combien de joueurs un exemplaire entre dans la pioche.

| Carte | Jeu actuel | Deuxième édition |
|---|---|---|
| Autel, Théâtre | 2 points chacun | 3 chacun |
| Temple | 3 points | 4 points |
| Prêteur | 3 points, aucune suite | Le Puits occupe cette place et donne accès à la Statue |
| Autel | Ouvre le Temple, puis le Panthéon | Ouvre directement le Panthéon |
| Théâtre | Ouvre la Statue, puis les Jardins | Ouvre directement les Jardins |
| Hôtel de ville | 3+, 5+, 6+ | 3+, 6+ |
| Arène | 3+, 5+, 7+ | 3+, 5+ |
| Arsenal | 3+, 4+, 7+ | 3+, 5+ |
| Cirque | 4+, 5+, 6+ | 4+, 6+ |
| Ludus et Castrum | Absents | Présents à partir de 5 et 4 joueurs respectivement |
| Guildes | Stratèges, liée aux défaites des voisins | Décorateurs, liée à l’achèvement de sa merveille |

Les autres seuils des bâtiments rapprochés concordent. Les autres liens de construction gratuite concordent après rapprochement des noms. Exemple de différence de traduction sans différence de lien observée, les Thermes correspondent aux Bains et mènent à l’Aqueduc.

À quatre joueurs, la deuxième carte Arsenal occupe la place du Castrum. À sept, les quatre exemplaires excédentaires compensent les deux Ludus et les deux Castrum. Tester uniquement la taille des paquets masque donc les écarts. La réserve complète du jeu actuel compte 148 cartes avec les dix guildes, comme celle de l’éditeur.

## Merveilles et scores

Les sept cités ont chacune deux faces A/B. Le test vérifie les 14 parcours étape par étape pour détecter les coûts vides, les récompenses absentes et les scores non numériques. La fiche des effets de la deuxième édition décrit des gratuités selon la couleur ou la première ou dernière carte d’un âge. Le moteur propose à Olympie une gratuité par âge sur A et la copie d’une guilde voisine en fin de parcours sur B. Une simple conversion A/B en Jour/Nuit serait trompeuse.

Le code attribue 1, 3 et 5 points par victoire militaire selon l’âge et retire un point par défaite. Il compte un point par tranche de trois pièces, additionne les carrés des séries scientifiques et ajoute sept points par trio. Il départage les égalités par le trésor puis partage la victoire. Ces principes concordent avec le livret. Les valeurs des cartes et les pouvoirs différents peuvent néanmoins changer le gagnant.

## Portée et reproduction

Depuis seven-wonders-main/web, lancer `python ../portable.py` puis revenir dans le dossier parent et lancer `node audit.cjs`. Le script vérifie la cohérence interne des 15 paquets, le nombre de guildes distinctes, les liens dans les deux sens et les étapes des merveilles. Il imprime les quantités cumulées de 3 à 7 joueurs puis les effets internes et les suites. La comparaison avec les documents de l’éditeur est manuelle.

La fiche des cartes ne donne pas tous les coûts de construction. Les coûts individuels, les 14 faces officielles étape par étape et toutes les interactions de pouvoirs restent à confronter à un exemplaire de l’édition visée. Aucun changement de règles ni de sauvegarde dans cet audit.

## Sources de Repos Production

- [Livret français, deuxième édition](https://cdn.svc.asmodee.net/production-rprod/storage/downloads/games/7wonders/fr/sev-fr02-rules-1716387275nDwy0.pdf)
- [Cartes et chaînages, page 2](https://cdn.svc.asmodee.net/production-rprod/storage/downloads/games/7wonders/fr/sev-fr02-chain-list-1598889237D5BsR.pdf)
- [Description des effets](https://cdn.svc.asmodee.net/production-rprod/storage/downloads/games/7wonders/fr/sev-fr02-effects-description-1716387373rcHEf.pdf)
