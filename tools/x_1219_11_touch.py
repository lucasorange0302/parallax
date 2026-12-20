#!/usr/bin/env python3
"""v3.200 손끝 크기 before/after 측정 — 인자 없으면 로컬, 주면 그 주소."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
JS = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e=>e.getBoundingClientRect().width>0).map(e=>{const r=e.getBoundingClientRect(); return [Math.round(r.width*10)/10, Math.round(r.height*10)/10, (e.innerText||'').replace(/\s+/g,' ').trim().slice(0,16)];}))"""
def dims(pg, sel, n=99):
    return json.loads(pg.evaluate(JS, sel))[:n]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}"); pg.wait_for_timeout(1600)
    print('390 cc-sc', dims(pg, '.cc-sc', 3))
    print('390 cp-collapse', dims(pg, '#cpCollapseBtn'))
    print('390 btnPrintPlan', dims(pg, '#btnPrintPlan'))
    pg.evaluate("location.hash='#lab'"); pg.wait_for_timeout(900)
    print('390 lab explain', dims(pg, '.explain summary', 2))
    pg.evaluate("location.hash='#guide'"); pg.wait_for_timeout(900)
    print('390 guide explain', dims(pg, '#guide .explain summary', 2))
    pg.evaluate("location.hash='#records'"); pg.wait_for_timeout(900)
    print('390 rec-qa', dims(pg, '.rec-qa summary', 3))
    pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(900)
    print('390 catalog src-link', dims(pg, 'button.src-link'))
    pg.evaluate("location.hash='#spacearchive'"); pg.wait_for_timeout(1200)
    print('390 spacearchive src-link', dims(pg, 'button.src-link'))
    pg.evaluate("location.hash='#skymap'"); pg.wait_for_timeout(1200)
    print('390 tm-chip', dims(pg, '.tm-chip'))
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#skymap', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1700)
    print('1280 tm-chip', dims(pg, '.tm-chip'))
    pg.evaluate("location.hash='#live'"); pg.wait_for_timeout(1200)
    print('1280 sens-btn', dims(pg, '.sens-btn'))
    pg.evaluate("location.hash='#today'"); pg.wait_for_timeout(1400)
    print('1280 cc-sc', dims(pg, '.cc-sc', 3))
    pg.evaluate("location.hash='#records'"); pg.wait_for_timeout(900)
    print('1280 rec-qa', dims(pg, '.rec-qa summary', 2))
    pg.evaluate("location.hash='#lab'"); pg.wait_for_timeout(900)
    print('1280 lab explain', dims(pg, '.explain summary', 2))
    ctx.close()
    if srv: srv.shutdown()
    br.close()
