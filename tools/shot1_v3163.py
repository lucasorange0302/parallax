#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 한 요소를 3배율로 찍습니다.  python3 tools/shot1_v3163.py [base] [state] [css] [tag] [w]"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATE = sys.argv[2] if len(sys.argv) > 2 else 'today'
SEL = sys.argv[3] if len(sys.argv) > 3 else '.summary-card'
TAG = sys.argv[4] if len(sys.argv) > 4 else 'el'
W = int(sys.argv[5]) if len(sys.argv) > 5 else 390
OUT = pathlib.Path('/workspace/screenshots/v3163') / TAG
OUT.mkdir(parents=True, exist_ok=True)

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx = br.new_context(viewport={'width': W, 'height': 844 if mob else 800}, is_mobile=mob,
                             has_touch=mob, locale='ko-KR', timezone_id='Asia/Seoul', device_scale_factor=3,
                             user_agent=T.UA if mob else None, service_workers='block')
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        pg.goto(base + ('/mobile.html' if mob else '/desktop.html') + '#' + STATE)
        pg.wait_for_timeout(2600)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        loc = pg.locator(SEL).first
        n = pg.locator(SEL).count()
        print('matches', n)
        loc.scroll_into_view_if_needed()
        pg.wait_for_timeout(500)
        loc.screenshot(path=str(OUT / ('%s_%s_%d.png' % (STATE, SEL.replace('.', '').replace('#', '')[:18], W))))
        br.close()
finally:
    if srv:
        srv.shutdown()
