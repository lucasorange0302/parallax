#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/tmp/v3194/shots'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for i, sel in enumerate(['.summary-card', '#today .control-panel', '#today .panel']):
        try:
            pg.evaluate("(s)=>{const e=document.querySelector(s); if(e) e.scrollIntoView({block:'start'});}", sel)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('today_%d.png' % i)))
        except Exception as e: print(e)
    ctx.close(); br.close(); srv.shutdown()
