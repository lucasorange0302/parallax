#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 대표 화면 스크린샷."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'now'
OUT = pathlib.Path('/workspace/tmp/%s' % TAG)
OUT.mkdir(parents=True, exist_ok=True)
VIEWS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['today', 'calendar', 'sites', 'records']
DEV = [(390, 844, True), (1280, 800, False)]

srv, base = (None, BASE) if BASE else T.local_server()
BASE = base
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in DEV:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1600)
        for v in VIEWS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(1600)
            pg.screenshot(path=str(OUT / ('%d_%s.png' % (w, v))), full_page=(w == 1280))
        print(w, errs[:1])
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
