#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
P = """()=>{const g=s=>{const e=document.querySelector(s); const r=e.getBoundingClientRect(); return {y:Math.round(r.y),b:Math.round(r.bottom),h:Math.round(r.height)}};
 const card=document.querySelector('#catalogGrid > *'); return JSON.stringify({search:g('#searchInput'), chips:g('#typeFilters'), sort:g('.sort-row'), count:g('#catalogCount'),
 card: card?{y:Math.round(card.getBoundingClientRect().y),b:Math.round(card.getBoundingClientRect().bottom)}:null, vh:innerHeight,
 cls:document.getElementById('panelObjects').className});}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for (w,h) in [(768,1024),(1024,768),(820,1180)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(w,h), mobile=False)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        inp = pg.query_selector('#searchInput'); inp.click(); inp.type('M42', delay=25); pg.wait_for_timeout(1200)
        print(w,h, pg.evaluate(P))
        ctx.close()
    br.close(); srv.shutdown()
