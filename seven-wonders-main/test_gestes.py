from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport=dict(width=1366,height=850),has_touch=True)
 p.set_default_timeout(2500)
 p.on('pageerror',lambda e: print(e))
 p.set_content(open(Path(__file__).parent / "web/Seven-Wonders.html").read(),timeout=30000)
 c=p.context.new_cdp_session(p)
 def middle(loc):
  r=loc.bounding_box()
  return [round(r['x']+r['width']/2),round(r['y']+r['height']/2)]
 def touch(what,x=0,y=0):
  c.send('Input.dispatchTouchEvent',dict(type='touch'+what,touchPoints=[] if what=='End' else [dict(x=x,y=y)]))
 for mobile in [False,True]:
  p.set_viewport_size(dict(width=375 if mobile else 1366,height=850))
  p.evaluate("size=7;start(3424,true)")
  p.click('#overview');assert p.locator('.neighbors .seat:visible').count()==2
  p.click('#overview');assert p.locator('.neighbors .seat:visible').count()==6
  for a in [-1,1,2,0,1]:
   if a==1 and p.evaluate('t')>0:
    p.evaluate("players[0].cards.push(...['P','A','M','B'].flatMap(e=>Array(4).fill({e,id:'altar',n:'Test'})));render()")
   k=p.evaluate("hands[0].findIndex(x=>options(players[0],x)[0])") if a==0 else 0
   btn=p.locator('main button').nth(k)
   btn.scroll_into_view_if_needed()
   x,y=middle(btn)
   if mobile:touch('Start',x,y);touch('Move',x,y-24)
   else:p.mouse.move(x,y);p.mouse.down();p.mouse.move(x,y-20)
   p.wait_for_selector('#targets')
   tx,ty=middle(p.locator(f'[data-action="{a}"]')) if a>=0 else [4,6]
   before=p.evaluate('t')
   valid=p.evaluate(f'!!options(players[0],hands[0][{k}])[{a}]')
   if mobile:touch('Move',tx,ty);touch('End')
   else:p.mouse.move(tx,ty,steps=4);p.mouse.up()
   p.wait_for_timeout(120)
   if valid:
    assert p.evaluate("t")==before
    p.click("#commitMove")
   print(mobile,a,valid,p.evaluate('[t,modal.open]'))
   assert p.evaluate('t')==before+int(valid) and not p.evaluate('modal.open')
  p.locator('main button').first.click()
  assert p.evaluate('modal.open')
  p.evaluate('modal.close()')
