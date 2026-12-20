#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,base,'mobile.html' if mob else 'desktop.html','#catalog',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        r=pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('#catalog .aim-btn')].slice(0,4).map(b=>{const r=b.getBoundingClientRect(); const cs=getComputedStyle(b); return {t:b.innerText.trim(), w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10, sw:b.scrollWidth, cw:b.clientWidth, ws:cs.whiteSpace, fs:cs.fontSize};}))""")
        print(w, 'catalog', r)
        pg.evaluate("location.hash='#today'"); pg.wait_for_timeout(1200)
        r=pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('.aim-btn')].slice(0,3).map(b=>{const r=b.getBoundingClientRect(); return {t:b.innerText.trim(), w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10, sw:b.scrollWidth, cw:b.clientWidth};}))""")
        print(w, 'today', r, 'over', pg.evaluate("Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)"))
        pg.evaluate("location.hash='#records'"); pg.wait_for_timeout(1200)
        r=pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('#records .rec-guide')].map(b=>({t:b.innerText.slice(0,90), w:Math.round(b.getBoundingClientRect().width), h:Math.round(b.getBoundingClientRect().height)})))""")
        print(w, 'records', r)
        ctx.close()
    srv.shutdown(); br.close()
