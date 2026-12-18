#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3137-survey')
BASE = 'https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844))
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    pg.wait_for_timeout(1500)
    tabs = pg.evaluate("()=>[...document.querySelectorAll('#today .tab, #today [data-tab], #today .seg-btn, .today-tabs button')].map(b=>b.textContent.trim())")
    print(tabs)
    ids = pg.evaluate("()=>[...document.querySelectorAll('#today button')].map(b=>b.id+'|'+b.textContent.trim().slice(0,24)).slice(0,30)")
    print('\n'.join(ids))
    ctx.close(); br.close()
