#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(1024,768),(768,1024),(1280,720)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(w,h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        r = pg.evaluate("""() => { const st=document.querySelector('#liveStage').getBoundingClientRect();
          const f=document.querySelector('.live-fov-val').getBoundingClientRect(); const z=document.querySelector('.live-zoom').getBoundingClientRect();
          return JSON.stringify({stage:[Math.round(st.top),Math.round(st.bottom)], fov:[Math.round(f.left),Math.round(f.top),Math.round(f.right),Math.round(f.bottom)], zoom:[Math.round(z.top),Math.round(z.bottom)], text:document.querySelector('.live-fov-val').innerText, fs:getComputedStyle(document.querySelector('.live-fov-val')).fontSize}); }""")
        print(w,h,r)
        ctx.close()
    br.close(); SRV.shutdown()
