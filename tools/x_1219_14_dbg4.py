#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360,800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(2000)
    print(pg.evaluate("""() => { const cs=[...document.querySelectorAll('.cc-cols')]; return JSON.stringify(cs.map(e=>[e.className, getComputedStyle(e).gap, e.children.length, getComputedStyle(e).gridTemplateColumns.slice(0,80), e.getBoundingClientRect().width])); }"""))
    print(pg.evaluate("""() => { const g=document.querySelector('.cc-scores'); return JSON.stringify([getComputedStyle(g).gap, g.getBoundingClientRect().width, getComputedStyle(document.querySelector('.cloud-chart')).width, document.querySelector('.cloud-panel').getBoundingClientRect().width, getComputedStyle(document.querySelector('.cloud-panel')).paddingLeft]); }"""))
    ctx.close(); srv.shutdown(); br.close()
