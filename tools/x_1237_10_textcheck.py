import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    print(pg.evaluate("()=>document.querySelector('#calendar, section[data-view]:not([hidden])')?.innerText?.slice(0,1200)"))
    ctx.close(); br.close()
