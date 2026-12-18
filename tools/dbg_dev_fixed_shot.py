import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_v3115 import open_page, open_dev, ADMIN
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
with sync_playwright() as pw:
    br=pw.chromium.launch(); ctx,pg,errs,_=open_page(br,BASE,390,844,True,'mobile','#today',session=ADMIN)
    open_dev(pg); pg.click('[data-dev-tab="stats"]'); pg.wait_for_timeout(900)
    pg.evaluate("()=>{const c=[...document.querySelectorAll('.dev-card2')].find(x=>x.textContent.includes('일별 접속'));if(c)c.scrollIntoView({block:'center'})}")
    pg.wait_for_timeout(500)
    pg.screenshot(path='/workspace/screenshots/evening1209/dev-daily-fixed-390.png')
    print(pg.evaluate("()=>{const c=[...document.querySelectorAll('.dev-card2')].find(x=>x.textContent.includes('일별 접속'));return {labels:[...c.querySelectorAll('svg text')].map(t=>t.textContent.trim()).filter(t=>/^\\d+\\/\\d+$/.test(t)),bars:[...c.querySelectorAll('title')].map(t=>t.textContent).slice(0,6)}}"))
    br.close()
