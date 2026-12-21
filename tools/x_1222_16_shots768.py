#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
OUT=pathlib.Path('/workspace/screenshots/v3222')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(768,1024,False),(1024,768,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#today',viewport=(w,h),mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ['today','catalog','calendar','learn','sites']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT/f'before_{st}_{w}.png'))
        ctx.close()
    br.close()
print('done')
