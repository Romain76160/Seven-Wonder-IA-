"""Salons éphémères pour un seul processus Gunicorn."""
import json
import secrets
import time
from pathlib import Path
from threading import Lock

import quickjs
from flask import abort, request

rooms = {}
lock = Lock()
engine = Path(__file__).with_name("engine.js").read_text()


def room_request(uid):
    if request.headers.get("X-Jeu") != "1" or not request.is_json:
        abort(403)
    body = request.get_json()
    if not isinstance(body, dict):
        abort(400)
    with lock:
        now = time.monotonic()
        for code in list(rooms):
            if now - rooms[code]["seen"] > 7200:
                del rooms[code]
        cmd = body.get("cmd")
        code = str(body.get("code", "")).upper()
        if cmd == "create":
            n = body.get("size")
            if type(n) is not int or not 3 <= n <= 7:
                abort(400)
            if len(rooms) >= 100 or sum(r["users"][0] == uid for r in rooms.values()) >= 8:
                abort(429)
            code = secrets.token_hex(5).upper()
            rooms[code] = dict(users=[uid], size=n, seen=now, rev=0, ctx=None)
        r = rooms.get(code)
        if not r:
            abort(404)
        users, ctx = r["users"], r["ctx"]
        if cmd == "join" and uid not in users:
            if ctx or len(users) >= r["size"]:
                abort(409)
            users.append(uid)
            r["rev"] += 1
        if uid not in users:
            abort(403)
        i = users.index(uid)
        if cmd == "leave":
            if ctx:
                abort(409)
            if i == 0:
                del rooms[code]
            else:
                users.remove(uid)
                r["rev"] += 1
            return {}
        if cmd == "start":
            if i or ctx:
                abort(403)
            ctx = quickjs.Context()
            ctx.set_memory_limit(12 * 1024 * 1024)
            ctx.set_time_limit(2)
            ctx.eval(engine)
            ctx.get("init")(r["size"], len(users), secrets.randbits(30))
            r["ctx"] = ctx
            r["rev"] += 1
        if cmd in ("move", "face", "bonus"):
            if not ctx or not ctx.get("act")(i, cmd, ctx.parse_json(json.dumps(body))):
                abort(409)
            r["rev"] += 1
        r["seen"] = now
        result = dict(code=code, me=i, size=r["size"], humans=len(users), rev=r["rev"])
        if ctx:
            result.update(json.loads(ctx.get("view")(i).json()))
        return result
