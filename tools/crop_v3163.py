#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 특정 요소를 고배율로 찍고 그 글자를 그대로 출력"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATE = sys.argv[2] if len(sys.argv) > 2 else 'skymap'
SEL = sys.argv[3] if len(sys.argv) > 3 else 'p.section-sub'
OUT = pathlib.Path('/workspace/screenshots/v3163/crop')
OUT.mkdir(parents=True, exist_ok=True)

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#%s' % STATE,
                                   viewport=(390, 844), mobile=True)
        ctx.close()
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                             locale='ko-KR', timezone_id='Asia/Seoul',
                             device_scale_factor=3, user_agent=T.UA, service_workers='block')
        pg = ctx.new_page()
        pg.goto(base + '/mobile.html#%s' % STATE)
        pg.wait_for_timeout(2500)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        els = pg.query_selector_all(SEL)
        for i, el in enumerate(els[:6]):
            try:
                print(i, repr(el.inner_text()[:400]))
                el.screenshot(path=str(OUT / ('%s_%d_%d.png' % (STATE, i, 390))))
            except Exception as e:
                print(i, 'ERR', e)
        br.close()
finally:
    if srv:
        srv.shutdown()
