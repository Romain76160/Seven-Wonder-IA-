import os
import re
from urllib.parse import urlencode

import jwt
from flask import Flask, redirect, request, send_file

from rooms import room_request

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 2048
secret = os.environ["JWT_SECRET"]
origin = os.environ["PUBLIC_URL"].rstrip("/")
cookie = os.environ["SSO_COOKIE"]
issuer = os.environ["JWT_ISSUER"]
audience = os.environ["JWT_AUDIENCE"]
if (len(secret.encode()) < 32 or not issuer or not audience or not cookie
        or not re.fullmatch(r"https://[a-zA-Z0-9.-]+(:[0-9]+)?", origin)):
    raise RuntimeError("Configuration SSO incomplète ou incorrecte")

login = "https://sso.teamamour.fr/login?" + urlencode({"redirect": origin + "/"})


@app.after_request
def protect(response):
    response.headers.update({
        "Cache-Control": "private, no-store",
        "Referrer-Policy": "no-referrer",
        "X-Content-Type-Options": "nosniff",
        "Content-Security-Policy": "default-src 'none'; connect-src 'self'; media-src data:; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: https://teamamour.fr https://*.teamamour.fr; frame-ancestors 'none'; base-uri 'none'",
    })
    return response


@app.post("/salon")
@app.get("/")
def game():
    token = request.cookies.get(cookie)
    if not token and request.method == "POST":
        return "", 401
    if not token:
        if request.query_string:
            return "Cookie SSO absent. Vérifiez le mode de retour du SSO.", 401
        return redirect(login)
    try:
        claims = jwt.decode(token, secret, algorithms=["HS256"], issuer=issuer,
                            audience=audience, options={"require": ["sub", "exp", "iss", "aud"]})
        if not claims["sub"]:
            raise ValueError()
    except (jwt.InvalidTokenError, TypeError, ValueError, OverflowError):
        return '<a href="/login">Session invalide ou expirée. Se reconnecter</a>', 401
    if request.method == "POST":
        return room_request(claims["sub"], claims.get("preferred_username") or claims.get("name"), claims.get("picture") or claims.get("avatar"))
    return send_file("Seven-Wonders.html", conditional=False, etag=False)


@app.get("/login")
def reconnect():
    return redirect(login)
