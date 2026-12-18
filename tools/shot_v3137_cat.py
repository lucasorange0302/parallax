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
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844))
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    pg.wait_for_timeout(1200)
    # 검색으로 M42
    try:
        pg.fill('#catSearch', 'M42')
    except Exception as e:
        print('fill fail', e)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / 'cat-search.png'))
    pg.evaluate("""() => { const c = document.querySelector('#catGrid .obj-card, #catList .obj-card, .obj-card'); if (c) c.click(); }""")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / 'cat-detail-1.png'))
    pg.evaluate("window.scrollBy(0, 800)")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'cat-detail-2.png'))
    pg.evaluate("window.scrollBy(0, 800)")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'cat-detail-3.png'))
    if errs: print('ERR', errs[:4])
    ctx.close(); br.close()
print('ok')
