"""Serveur de test limité à la boucle locale, sans SSO."""
import secrets
from flask import Flask, request, send_file
from rooms import room_request

app = Flask(__name__, static_folder=None)
app.config.update(MAX_CONTENT_LENGTH=2048, TRUSTED_HOSTS=["localhost", "127.0.0.1"])


@app.get("/")
def index():
    page = send_file("Seven-Wonders.html")
    if not request.cookies.get("test_id"):
        page.set_cookie("test_id", secrets.token_hex(16), httponly=True, samesite="Strict")
    return page


@app.post("/salon")
def rooms():
    uid = request.cookies.get("test_id")
    return room_request(uid) if uid else ("", 401)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8081)
