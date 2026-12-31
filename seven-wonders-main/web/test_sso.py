import os
import secrets
import time
import unittest

import jwt

os.environ.update(JWT_SECRET=secrets.token_hex(32), SSO_COOKIE="token",
                  JWT_ISSUER="test", JWT_AUDIENCE="game", PUBLIC_URL="https://jeu.teamamour.fr")
from app import app, secret


class Auth(unittest.TestCase):
    def test_gate(self):
        client = app.test_client()
        self.assertEqual(client.get("/").location,
                         "https://sso.teamamour.fr/login?redirect=https%3A%2F%2Fjeu.teamamour.fr%2F")
        self.assertEqual(client.get("/Seven-Wonders.html").status_code, 404)
        self.assertEqual(client.get("/?token=fake").status_code, 401)
        claims = dict(sub="test", iss="test", aud="game", exp=int(time.time())+60)
        for override in [dict(exp=0), dict(iss="other"), dict(aud="other"), dict(sub="")]:
            client.set_cookie("token", jwt.encode(claims | override, secret))
            self.assertEqual(client.get("/").status_code, 401)
        client.set_cookie("token", jwt.encode(claims, secrets.token_hex(32)))
        self.assertEqual(client.get("/").status_code, 401)
        client.set_cookie("token", jwt.encode(claims, secret))
        with client.get("/") as page:
            self.assertEqual(page.status_code, 200)
            self.assertIn(b"Seven Wonders", page.data)
            self.assertNotIn(secret.encode(), page.data)
