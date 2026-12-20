#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.183 — 화면 캡처(before/after · 로컬/실서버)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

# (이름, 상태, 폭, 높이, 모바일, 스크롤Y)
SHOTS = [
    ('today390', 'today', 390, 844, True, 0),
    ('live390', 'live', 390, 844, True, 0),
    ('catalog390_card', 'catalog', 390, 844, True, 0),
    ('calendar390', 'calendar', 390, 844, True, 0),
    ('notices390', 'notices', 390, 844, True, 0),
    ('news390', 'news', 390, 844, True, 0),
    ('records390', 'records', 390, 844, True, 0),
    ('learn390', 'learn', 390, 844, True, 0),
    ('d1280_today', 'today', 1280, 800, False, 0),
    ('d1280_catalog', 'catalog', 1280, 800, False, 0),
    ('d1280_learn', 'learn', 1280, 800, False, 0),
    ('d1280_notices', 'notices', 1280, 800, False, 0),
]


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
    outdir = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/screenshots/v3183')
    prefix = sys.argv[3] if len(sys.argv) > 3 else ''
    outdir.mkdir(parents=True, exist_ok=True)
    srv = None
    if not base:
        srv, base = T.local_server()
    with sync_playwright() as p:
        br = p.chromium.launch()
        for (name, st, w, h, mob, sy) in SHOTS:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("location.hash = '#%s'" % st)
            pg.wait_for_timeout(1400)
            if sy:
                pg.evaluate("window.scrollTo(0, %d)" % sy)
                pg.wait_for_timeout(400)
            pg.screenshot(path=str(outdir / (prefix + name + '.png')))
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    print('saved →', outdir)


if __name__ == '__main__':
    main()
