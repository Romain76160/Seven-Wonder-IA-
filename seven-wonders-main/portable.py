from pathlib import Path
import base64,json
root=Path(__file__).parent
assets=root/'sw-ui/src/jsMain/resources/images'
html=(root/'jeu.html').read_text()
def uri(p):
    return 'data:image/'+{'.webp':'webp','.png':'png'}.get(p.suffix,'jpeg')+';base64,'+base64.b64encode(p.read_bytes()).decode()
images={p.stem:uri(p) for p in (assets/'cards').glob('*.png')}
for kind in ('cards','boards'):
    for suffix in ('.webp','.png','.jpg','.jpeg'):
        sheet=root/'edition2020'/(kind+suffix)
        if sheet.is_file():
            images['atlas-'+kind]=uri(sheet)
            break
for name in ('leaders','edifice_cards','edifice_cards_back'):
    images[name]=uri(root/'extensions'/(name+'.webp'))
for token in (assets/'tokens').rglob('*.png'):
    images['token/'+str(token.relative_to(assets/'tokens'))]=uri(token)
html=html.replace("path+'tokens/'+file+'.png'", "images['token/'+file+'.png']")
for age in range(1,4):
    name=f'cards/back/age{age}.png'
    html=html.replace('sw-ui/src/jsMain/resources/images/'+name,uri(assets/name))
for city in ['gizah','rhodos','ephesos','alexandria','babylon','halikarnassus','olympia']:
    for face in 'AB':
        images[city+face]=uri(assets/'wonders'/(city+face+'.png'))
html=html.replace("path+'wonders/'+boards[id]+face+'.png'", "images[boards[id]+face]")
for name in ['backgrounds/zeus-temple.jpg']:
    html=html.replace('sw-ui/src/jsMain/resources/images/'+name,uri(assets/name)).replace('${path}'+name,uri(assets/name))
html=html.replace('<script>','<script>const images='+json.dumps(images)+';\n').replace('${path}cards/${x.id}.png','${images[x.id]}')
for clip in (root/'audio').glob('*.mp3'):
    html=html.replace('audio/'+clip.name, 'data:audio/mpeg;base64,'+base64.b64encode(clip.read_bytes()).decode())
Path('Seven-Wonders.html').write_text(html)
source=(root/'jeu.html').read_text().split('<script>')[1].split('// Salon réseau')[0]
(root/'web/engine.js').write_text((root/'web/server.js').read_text()+'\n'+source)
