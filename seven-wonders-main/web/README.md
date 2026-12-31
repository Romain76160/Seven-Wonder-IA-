# Seven Wonders · Salons et solo

Pour tester hors ligne, ouvrir Seven-Wonders.html dans un navigateur. Dans le dépôt source, générer ce fichier depuis ce dossier avec `python3 ../portable.py`. Le ZIP le contient déjà.

## Installation derrière le SSO

1. Copier .env.example en .env avec des permissions privées. Remplacer toutes les valeurs par celles du SSO. PUBLIC_URL est l’origine HTTPS du jeu sous teamamour.fr, sans chemin. Autoriser cette origine suivie de / comme retour sur le SSO.
2. Configurer sur le SSO et dans JWT_SECRET une nouvelle clé HS256 aléatoire de 32 octets minimum, idéalement dédiée à ce service. Révoquer la clé divulguée. Vérifier le nom SSO_COOKIE et les champs iss et aud. Le serveur exige également sub et exp. Le SSO doit poser le cookie sur .teamamour.fr avec Path=/, Secure, HttpOnly et SameSite=Lax. N’utiliser un cookie partagé que si tous les sous-domaines sont de confiance.
3. Lancer `docker compose up -d --build`. Placer un proxy HTTPS sur la même machine vers 127.0.0.1:8080. Transmettre le cookie, désactiver le cache et ne pas journaliser les cookies. Ne jamais servir le répertoire du projet directement.
4. Tester en navigation privée. Sans cookie, la redirection doit revenir au jeu après connexion. En cas de boucle, contrôler le domaine et le nom du cookie. Une réponse 401 indique notamment un JWT invalide ou expiré. Arrêter avec `docker compose down`.

Le ZIP inclut des dépendances Python pour Linux x86-64. Pour ARM, retirer les fichiers .whl de wheels avant construction pour laisser pip choisir les versions adaptées. Garder le dossier wheels et son fichier .keep.

Le SSO contrôle le téléchargement du jeu. Une partie déjà chargée fonctionne en mémoire même après expiration du cookie. Aucun mode anonyme dans Docker. Ne pas publier le fichier autonome si sa distribution doit rester privée.

## Salon partagé

Le HTML seul fonctionne avec 2 à 6 bots. Pour tester plusieurs humains sur la même machine depuis le ZIP, installer Python 3.13 dans un environnement virtuel puis lancer ces commandes depuis le dossier extrait.

```sh
python -m pip install -r requirements.txt
python local.py
```

Ouvrir http://127.0.0.1:8081 dans des profils de navigateur distincts. Ce serveur de test sans SSO écoute uniquement en local. Pour jouer depuis plusieurs appareils, utiliser Docker derrière HTTPS avec le SSO et des comptes distincts. Le proxy doit transmettre les requêtes GET / et POST /salon.

L’hôte choisit la capacité totale et crée le salon. Les invités suivent le lien ou saisissent le code. L’hôte lance la partie, les places libres passent aux bots. Les mains sont privées. Chaque tour attend tous les humains. Une déconnexion ne remplace pas un humain par un bot. Pour reprendre, ouvrir le même lien avec le même compte ou le même profil local.

Les salons résident dans un processus Gunicorn unique. Ne pas multiplier les processus ou les réplicas. Un redémarrage ou deux heures sans requête suppriment la partie. Le stockage de la partie solo reste séparé.

Depuis le dépôt, régénérer le HTML et engine.js avec `python3 ../portable.py` avant la construction ou les tests. Lancer `python -m unittest test_rooms test_sso`.
