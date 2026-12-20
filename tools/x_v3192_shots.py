#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 20화면 스크린샷(before/after). 인자: 접두사 [base]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'before'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3192')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, local = T.local_server()
    b = BASE or local
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, b, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT / ('%s_%s_%d.png' % (PREFIX, st, w))), full_page=False)
        ctx.close()
    br.close()
    srv.shutdown()
print('shots done', PREFIX, b)
