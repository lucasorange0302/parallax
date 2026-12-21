#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
OUT=pathlib.Path('/workspace/screenshots/v3222')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(768,1024),(1024,768)]:
        ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#live',viewport=(w,h),mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        pg.screenshot(path=str(OUT/f'before_live_{w}.png'))
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", 'today')
        pg.wait_for_timeout(600)
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", 'calendar')
        pg.wait_for_timeout(800)
        pg.screenshot(path=str(OUT/f'before_calendar_{w}.png'))
        ctx.close()
    br.close()
print('done')
