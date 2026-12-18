#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 한 화면 전체(스크롤 포함) 캡처."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEW = sys.argv[2] if len(sys.argv) > 2 else 'today'
TAG = sys.argv[3] if len(sys.argv) > 3 else 'v3178_full'
W = int(sys.argv[4]) if len(sys.argv) > 4 else 390
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            mob = W < 700
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#' + VIEW, viewport=(W, 844 if mob else 800), mobile=mob)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                        "localStorage.setItem('bw.cookie.hidden.v1','1');"
                        "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                        "}catch(e){}")
            pg.wait_for_timeout(2200)
            h = pg.evaluate("() => { const s=document.querySelector('section[data-view]:not([hidden])'); return s ? s.scrollHeight : 0; }")
            print('height', h)
            pg.screenshot(path=str(SHOT / ('full_%d_%s.png' % (W, VIEW))), full_page=True)
            print('errs', errs[:4])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
