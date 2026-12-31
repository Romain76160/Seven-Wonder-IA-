from pathlib import Path
import base64,json
root=Path(__file__).parent
assets=root/'sw-ui/src/jsMain/resources/images'
html=(root/'jeu.html').read_text()
def uri(p):
    return 'data:image/'+('png' if p.suffix=='.png' else 'jpeg')+';base64,'+base64.b64encode(p.read_bytes()).decode()
images={p.stem:uri(p) for p in (assets/'cards').glob('*.png')}
for city in ['gizah','rhodos','ephesos','alexandria','babylon','halikarnassus','olympia']:
    images[city]=uri(assets/'wonders'/(city+'A.png'))
html=html.replace("path+'wonders/'+boards[id]+'A.png'", "images[boards[id]]")
for name in ['backgrounds/zeus-temple.jpg']:
    html=html.replace('sw-ui/src/jsMain/resources/images/'+name,uri(assets/name)).replace('${path}'+name,uri(assets/name))
html=html.replace('<script>','<script>const images='+json.dumps(images)+';\n').replace('${path}cards/${x.id}.png','${images[x.id]}')
Path('Seven-Wonders.html').write_text(html)
