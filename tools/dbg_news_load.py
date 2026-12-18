#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뉴스 로딩 시간 실측 — 모바일 390."""
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    reqs = []
    pg.on('request', lambda r: reqs.append((time.time(), r.url[:90])) if 'spaceflight' in r.url else None)
    t0 = time.time()
    for i in range(16):
        pg.wait_for_timeout(500)
        st = pg.evaluate("() => ({s: (document.getElementById('newsStatus')||{}).textContent, n: document.querySelectorAll('.news-card').length})")
        print('%.1fs' % (time.time() - t0), st)
    for t, u in reqs:
        print('REQ %.1f' % (t - t0), u)
    print('ERRS', errs[:3])
    br.close()
    srv.shutdown()
