import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_v3115 import open_page, open_more, ADMIN
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
with sync_playwright() as pw:
    br=pw.chromium.launch()
    ctx,pg,errs,_=open_page(br,BASE,360,800,True,'mobile','#today',session=ADMIN)
    open_more(pg); pg.wait_for_timeout(400)
    print(pg.evaluate("""()=>{const m=document.getElementById('moreMenu');const d=document.getElementById('moreDevLink');const r=d?d.getBoundingClientRect():null;const mm=m.getBoundingClientRect();return {menu:{h:mm.height,top:mm.top,scrollH:m.scrollHeight,clientH:m.clientHeight},dev:r?{top:r.top,bottom:r.bottom,h:r.height,visible:r.top>=0&&r.bottom<=innerHeight}:null,items:document.querySelectorAll('#moreMenu button,#moreMenu a').length}}"""))
    pg.click('#moreDevLink'); pg.wait_for_timeout(900)
    print(pg.evaluate("""()=>{const w=document.querySelector('.dev-wrap')||document.querySelector('.dev-modal')||document.querySelector('[class*=dev-][role=dialog]');const tabs=[...document.querySelectorAll('.dev-tab')].map(b=>{const r=b.getBoundingClientRect();return [b.textContent.trim().slice(0,12),Math.round(r.width),Math.round(r.height)]});return {ovf:document.documentElement.scrollWidth-innerWidth, tabs}}"""))
    pg.click('[data-dev-tab="stats"]'); pg.wait_for_timeout(800)
    print('stats ovf', pg.evaluate("()=>document.documentElement.scrollWidth-innerWidth"))
    pg.screenshot(path='/workspace/screenshots/evening1209/dev-stats-360.png')
    print('errors',errs[:4])
    br.close()
