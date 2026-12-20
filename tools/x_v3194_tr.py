#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for mob, w, h, path in [(True,390,844,'mobile.html'),(False,1280,800,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#glossary', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        for st, sel in [('glossary','#glossary summary'),('records','#records .rec-head'),('sites','#sites .krl-item'),('calendar','#calendar .dd-card'),('skymap','#skymap .lf-tick'),('today','#today .hour-obj')]:
            pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(600)
            d = pg.evaluate("(sel) => { const e=document.querySelector(sel); if(!e) return null; const cs=getComputedStyle(e); return {tr: cs.transition, bg: cs.backgroundColor}; }", sel)
            print(w, st, sel, json.dumps(d))
        ctx.close()
    br.close(); srv.shutdown()
