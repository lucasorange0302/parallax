#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3240'); OUT.mkdir(exist_ok=True)
tag = sys.argv[1] if len(sys.argv) > 1 else 'before'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const p=document.querySelector('#cloudPanel'); if(p) p.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-60); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / f'{tag}_cloud_strip_390.png'))
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const p=document.querySelector('#cloudPanel'); if(p) p.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-60); }")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / f'{tag}_cloud_picked_390.png'))
    ctx.close(); br.close(); SRV.shutdown()
