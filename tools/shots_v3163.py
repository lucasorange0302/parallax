#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 화면 눈으로 보기 — 지정 화면 스크린샷

  python3 tools/shots_v3163.py [base-url] [states] [width] [tag]
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = sys.argv[2].split(',') if len(sys.argv) > 2 else ['today']
W = int(sys.argv[3]) if len(sys.argv) > 3 else 390
TAG = sys.argv[4] if len(sys.argv) > 4 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3163') / TAG
OUT.mkdir(parents=True, exist_ok=True)

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1800 if v in ('live', 'skymap', 'sites', 'spacearchive') else 1000)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(500)
            try:
                pg.screenshot(path=str(OUT / ('%s_%d.png' % (v, W))), full_page=False)
            except Exception as e:
                print(v, 'ERR', e)
            print('shot', v, W)
        if errs:
            print('ERR', errs[:4])
        br.close()
finally:
    if srv:
        srv.shutdown()
