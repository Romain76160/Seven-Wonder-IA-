"""One authoritative game context per active room, with atomic checkpoints."""
import json
import os
import secrets
import time
from pathlib import Path
from threading import Lock

import quickjs
from flask import abort, request

rooms = {}
lock = Lock()
engine = Path(__file__).with_name("engine.js").read_text()
directory = Path(os.environ["GAME_DATA"]) if os.getenv("GAME_DATA") else None
if directory:
    directory.mkdir(exist_ok=True, parents=True)


def context():
    ctx = quickjs.Context()
    ctx.set_memory_limit(16 * 1024 * 1024)
    ctx.set_time_limit(3)
    ctx.eval(engine)
    return ctx


def persist(code, r):
    if not directory:
        return
    if r is None:
        (directory / (code + '.json')).unlink(missing_ok=True)
        return
    data = {k: v for k, v in r.items() if k != 'ctx'}
    data['state'] = r['ctx'].get('checkpoint')() if r['ctx'] else None
    tmp = directory / (code + '.tmp')
    tmp.write_text(json.dumps(data))
    tmp.replace(directory / (code + '.json'))


if directory:
    for file in directory.glob('*.json'):
        data = json.loads(file.read_text())
        state = data.pop('state')
        data['ctx'] = context() if state else None
        if state:
            data['ctx'].get('restore')(state)
        data.setdefault('edition', json.loads(state)['record']['version'] if state else 5)
        rooms[file.stem] = data


def tick(r, now):
    ctx = r['ctx']
    phase = ctx.get("clockKey")()
    if phase != r.get('phase'):
        r.update(phase=phase, since=now)
    expired = r['seconds'] and now-r['since'] >= r['seconds']
    absent = [j for j, at in enumerate(r['presence']) if now-at >= 60]
    indices = list(range(len(r['users']))) if expired else absent
    if indices and phase != '18-done':
        before = ctx.get('checkpoint')()
        ctx.get("automate")(json.dumps(indices))
        if before != ctx.get('checkpoint')():
            r['rev'] += 1
        if ctx.get('clockKey')() != phase:
            r.update(phase=ctx.get('clockKey')(), since=now)


def room_request(uid, name='', avatar=''):
    if request.headers.get("X-Jeu") != "1" or not request.is_json:
        abort(403)
    body = request.get_json()
    if not isinstance(body, dict):
        abort(400)
    profile = dict(name=str(name or '')[:32], avatar=str(avatar or '')[:500])
    with lock:
        now = time.time()
        for code in list(rooms):
            if now - rooms[code]["seen"] > 86400:
                del rooms[code]
                persist(code, None)
        cmd = body.get("cmd")
        code = str(body.get("code", "")).upper()
        if cmd == "create":
            mask = body.get('mask', 0)
            if type(mask) is not int or mask not in range(4):
                abort(400)
            edition = body.get('edition', 5)
            if type(edition) is not int or edition not in (4, 5):
                abort(400)
            n, seconds = body.get("size"), body.get("seconds", 0)
            if type(n) is not int or not 3 <= n <= 7 or type(seconds) is not int or seconds not in (0,30,60,90,120):
                abort(400)
            if len(rooms) >= 100 or sum(r["users"][0] == uid and not r['done'] for r in rooms.values()) >= 8:
                abort(429)
            code = secrets.token_hex(5).upper()
            rooms[code] = dict(users=[uid], size=n, seen=now, rev=0, ctx=None, ready=[True],
                               mask=mask, edition=edition, profiles=[profile], presence=[now], seconds=seconds, blocked=[], chat=[],done=False)
        r = rooms.get(code)
        if not r:
            abort(404)
        users, ctx = r["users"], r["ctx"]
        old = r['rev']
        if cmd == "join" and uid not in users:
            if uid in r['blocked']:
                abort(403)
            if ctx or len(users) >= r["size"]:
                abort(409)
            users.append(uid)
            r['ready'].append(False)
            r['profiles'].append(profile)
            r['presence'].append(now)
            r["rev"] += 1
        if uid not in users:
            abort(403)
        i = users.index(uid)
        if now-r['presence'][i]>=60:
            r['rev']+=1
        r['presence'][i]=now
        if ctx:
            tick(r,now)
            if r['rev']!=old:
                persist(code,r)
        if cmd in ('leave','kick'):
            if ctx:
                abort(409)
            j = i if cmd=='leave' else body.get('seat')
            if cmd=='kick':
                if i or type(j) is not int or not 0<j<len(users) or body.get('rev')!=old:
                    abort(403)
                r['blocked'].append(users[j])
            if j==0:
                del rooms[code]
                persist(code,None)
                return {}
            for key in ('users','profiles','ready','presence'):
                r[key].pop(j)
            r['rev']+=1
            if cmd=='leave':
                persist(code,r)
                return {}
        if cmd=='ready':
            if ctx or not i:
                abort(409)
            r['ready'][i]=not r['ready'][i]
            r['rev']+=1
        if cmd=='chat':
            message=body.get('text')
            if not isinstance(message,str) or not 1<=len(message.strip())<=240:
                abort(400)
            r['chat']=(r['chat']+[[profile['name'] or f'Joueur {i+1}',message.strip()]])[-50:]
            r['rev']+=1
        if cmd=='rematch':
            if i or not ctx or ctx.get('phase')()!='done':
                abort(403)
            r.update(ctx=None,done=False,phase=None,ready=[True]+[False]*(len(users)-1))
            ctx=None
            r['rev']+=1
        if cmd == "start":
            if i or ctx:
                abort(403)
            if not all(r['ready']):
                abort(409)
            ctx=context()
            ctx.get("init")(r["size"], len(users), secrets.randbits(30), r["edition"], r.get("mask", 0))
            r["ctx"] = ctx
            r["rev"] += 1
        if cmd in ("move", "face", "bonus","undo"):
            if not ctx or not ctx.get("act")(i, cmd, ctx.parse_json(json.dumps(body))):
                abort(409)
            r["rev"] += 1
        if ctx:
            tick(r,now)
            r['done']=ctx.get('phase')()=='done'
        absent=[j for j,at in enumerate(r['presence']) if now-at>=60]
        if absent!=r.get('absent'):
            r.update(absent=absent,rev=r['rev']+1)
        if cmd!='poll' or not r['done']:
            r["seen"] = now
        if cmd=='create' or old!=r['rev'] or now-r.get('saved',0)>30:
            r['saved']=now
            persist(code,r)
        result = dict(mask=r.get('mask',0), edition=r["edition"], code=code, me=i, size=r["size"], humans=len(users), rev=r["rev"],
                      profiles=r['profiles'], prepared=r['ready'], chat=r['chat'], absent=absent,
                      seconds=r['seconds'],deadline=(r.get('since',now)+r['seconds']-now) if r['seconds'] else None)
        if ctx:
            result.update(json.loads(ctx.get("view")(i).json()))
        return result
