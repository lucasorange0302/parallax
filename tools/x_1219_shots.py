#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 20화면 스크린샷(점검용)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/tmp/s2119')
OUT.mkdir(parents=True, exist_ok=True)
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, tag) in [(390, 844, True, 'm390'), (1280, 800, False, 'd1280')]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, _ = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            for st in VIEWS:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                pg.screenshot(path=str(OUT / ('%s_%s.png' % (tag, st))))
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    print('saved', OUT)


if __name__ == '__main__':
    main()
