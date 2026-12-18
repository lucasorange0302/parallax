#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""여러 화면 스크린샷 — v3.176 점검용"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'screenshots/v3176probe')
OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [(390, 844, True), (1280, 800, False)]
STATES = ['today', 'calendar', 'plan', 'board', 'mysky', 'science', 'spacearchive', 'news', 'notices', 'lab', 'mypage', 'sites']


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in TARGETS:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(1200 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 2200)
                    pg.screenshot(path=str(OUT / ('%s_%d.png' % (v, w))), full_page=False)
                print('errs', errs[:3])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
