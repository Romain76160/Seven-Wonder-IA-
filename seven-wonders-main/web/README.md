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

L’hôte choisit de 3 à 7 places et un délai par tour de 30, 60, 90 ou 120 secondes, ou sans limite. Les invités confirment leur présence. L’hôte peut exclure un invité avant le départ. Les bots prennent les places libres. Un choix reste annulable avant résolution. Le salon conserve les 50 derniers messages.

Après 60 secondes d’absence, un bot joue à la place du joueur jusqu’à son retour. Les délais sont traités à chaque requête du salon. Sans navigateur connecté, la partie attend la prochaine requête.

Garder un seul processus Gunicorn et une seule instance. Docker conserve les salons dans le volume parties monté sur /data. Les salons expirent après 24 h d’inactivité. Protéger ce volume qui contient les identifiants, les messages et les mains privées. Le serveur local de test utilise la mémoire par défaut.
