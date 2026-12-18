#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""오늘 화면 세로 훑기 스크린샷(390) — 섹션별로 잘라 본다."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3173_explore')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(2500)
            h = pg.evaluate("document.documentElement.scrollHeight")
            print('height', h)
            i = 0
            y = 0
            while y < h and i < 12:
                pg.evaluate("window.scrollTo(0, %d)" % y)
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(OUT / ('today_scroll_%02d.png' % i)))
                y += 760
                i += 1
            print('errs', errs)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
