"""Validate the interface catalogue and rebuild its standalone preview."""
import json
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "assets"
items = json.loads((root / "catalogue.json").read_text(encoding="utf-8"))
if not isinstance(items, list) or not items:
    raise ValueError("Liste de ressources vide ou incorrecte")
seen = set()
tiles = []
for item in items:
    key = item["id"]
    if key in seen or not re.fullmatch("[a-z][a-z0-9_]*", key):
        raise ValueError(f"Identifiant invalide ou dupliqué : {key}")
    seen.add(key)
    color = item["color"]
    if not re.fullmatch("#[a-fA-F0-9]{6}", color):
        raise ValueError(f"Couleur incorrecte : {key}")
    if not all(item[k].strip() for k in ("symbol", "label")):
        raise ValueError(f"Libellé ou symbole vide : {key}")
    icon = escape(item["symbol"])
    if "file" in item:
        path = (root / item["file"]).resolve()
        if not path.is_relative_to(root / "images") or not path.is_file():
            raise ValueError(f"Image absente ou chemin interdit : {key}")
        if not all(item.get(k, "").strip() for k in ("source", "licence")):
            raise ValueError(f"Provenance incomplète : {key}")
        from urllib.parse import quote
        icon = f'<img src="{quote(path.relative_to(root).as_posix())}" alt="">'
    tiles.append(f'<article><b style="color:{color}">{icon}</b>'
                 f'<strong>{escape(item["label"])}</strong><code>{key}</code></article>')
page = """<!doctype html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Atelier IA · Symboles</title>
<style>
body{background:#101820;color:#f6f0e2;font:16px system-ui;margin:6vw auto;padding:0 6vw;max-width:900px}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:12px}
article{background:#1b2733;border:1px solid #334453;border-radius:14px;padding:20px;display:grid;gap:6px}
b{font:42px/60px sans-serif}img{height:48px;max-width:100%}code{color:#abc0d1}
small{color:#efc879;letter-spacing:3px}h1{font:42px Georgia;margin:12px 0 32px}
</style><small>ATELIER IA</small><h1>Symboles de simulation</h1><main>"""
(root / "index.html").write_text(page + "".join(tiles) + "</main></html>", encoding="utf-8")
print(f"{len(seen)} ressources validées")
