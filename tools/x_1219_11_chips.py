#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,base,'mobile.html' if mob else 'desktop.html','#skymap',viewport=(w,h),mobile=mob)
        pg.wait_for_timeout(1600)
        print(w, pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('.tm-chip')].filter(e=>e.getBoundingClientRect().width>0).map(e=>{const r=e.getBoundingClientRect(); return [e.innerText.replace(/\\s+/g,' ').trim(), Math.round(r.width), Math.round(r.height)];}))"""))
        pg.evaluate("location.hash='#live'"); pg.wait_for_timeout(1200)
        print(w, 'live sens', pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('.sens-btn')].filter(e=>e.getBoundingClientRect().width>0).map(e=>{const r=e.getBoundingClientRect(); return [e.innerText.trim(), Math.round(r.width), Math.round(r.height)];}))"""))
        ctx.close()
    srv.shutdown(); br.close()
