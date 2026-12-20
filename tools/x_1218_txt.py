#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 20화면 텍스트 덤프(390·1280) 로 표기 이상 찾기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/v3187_txt')
OUT.mkdir(parents=True, exist_ok=True)

for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
    page = 'mobile.html' if mob else 'desktop.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        for v in VIEWS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(700)
            txt = pg.evaluate("() => document.body.innerText")
            (OUT / ('%d_%s.txt' % (w, v))).write_text(txt, encoding='utf-8')
        print(w, 'errs', errs[:2])
        br.close()
