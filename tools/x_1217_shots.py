#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — v3.178 수정 전 화면 캡처(390 · 1280, 첫 방문 안내·쿠키 숨김)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = (sys.argv[2] if len(sys.argv) > 2 else 'v3178')
ONLY = (sys.argv[3].split(',') if len(sys.argv) > 3 else None)
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "localStorage.setItem('bw.cookie.hidden.v1','1');"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1700)
                for v in VIEWS:
                    if ONLY and v not in ONLY:
                        continue
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(1800 if v in ('live', 'skymap', 'sites', 'spacearchive') else 900)
                    pg.evaluate("window.scrollTo(0,0)")
                    pg.wait_for_timeout(350)
                    pg.screenshot(path=str(SHOT / ('%s_%d_%s.png' % (TAG.split('_')[0], w, v))))
                print('errs', errs[:5])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
