#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,base,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        r=pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('.aim-btn')].filter(b=>b.innerText.indexOf('찾기')>=0).map(b=>{const r=b.getBoundingClientRect(); const p=b.parentElement.getBoundingClientRect(); return {t:b.innerText.trim(), w:Math.round(r.width), h:Math.round(r.height), right:Math.round(r.right), pright:Math.round(p.right), lines: Math.round(r.height/16), sw:b.scrollWidth, cw:b.clientWidth};}))""")
        print(w, r[:600])
        ctx.close()
    srv.shutdown(); br.close()
