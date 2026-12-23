#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3240')
tag = sys.argv[1] if len(sys.argv) > 1 else 'after'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,nm in [(390,844,True,'390'),(360,800,True,'360')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        pg.evaluate("()=>{ const s=document.querySelector('#heroSummary'); if(s) s.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-8); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / f'{tag}_hero_{nm}.png'))
        ctx.close()
    br.close(); SRV.shutdown()
