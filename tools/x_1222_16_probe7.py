#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
OUT=pathlib.Path('/workspace/screenshots/v3222')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(360,800),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    inp=json.loads(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#today input')].map(i=>({id:i.id,type:i.type,sw:i.scrollWidth,cw:i.clientWidth,val:i.value})))"""))
    print('inputs 360', inp)
    pg.screenshot(path=str(OUT/'before_today_360.png'))
    ctx.close()
    br.close()
