#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.148 후보 화면 둘러보기 — 업그레이드 대상 고르기용 스크린샷."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3148probe')
SHOT.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
views = sys.argv[2].split(',') if len(sys.argv) > 2 else ['catalog', 'sites', 'guide', 'learn']

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    for v in views:
        for (w, h, m) in [(390, 844, True), (1280, 800, False)]:
            f = 'mobile.html' if m else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, f, '#' + v, viewport=(w, h), mobile=m)
            pg.screenshot(path=str(SHOT / ('%s_%d.png' % (v, w))), full_page=True)
            print(v, w, 'errs', errs[:2])
            ctx.close()
    br.close()
    if srv:
        srv.shutdown()
