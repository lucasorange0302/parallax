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
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390, 844))
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    pg.wait_for_timeout(1200)
    el = pg.query_selector('#skyCalPanel')
    el.scroll_into_view_if_needed()
    box = el.bounding_box()
    print(box)
    pg.screenshot(path=str(OUT / 'cal-panel.png'), clip=box)
    # 확대
    pg.evaluate("document.body.style.zoom='2'")
    pg.wait_for_timeout(400)
    el = pg.query_selector('#skyCalPanel')
    box = el.bounding_box()
    pg.screenshot(path=str(OUT / 'cal-panel-zoom.png'), clip={'x': 0, 'y': max(0, box['y']), 'width': 780, 'height': 440})
    ctx.close()
    br.close()
print('ok')
