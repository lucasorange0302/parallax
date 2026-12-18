#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 17시 — 첫 방문 안내·쿠키를 숨긴 상태(재방문 사용자)로 화면별 캡처."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = (sys.argv[2] if len(sys.argv) > 2 else 'before2')
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)
VIEWS = ['today', 'calendar', 'board', 'mysky', 'guide', 'glossary', 'science',
         'spacearchive', 'notices', 'lab', 'manual', 'mypage', 'records', 'news']


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','1');"
                        "const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                        "document.querySelectorAll('.first-visit-wrap').forEach(e=>e.style.display='none');}catch(e){}")
            for v in VIEWS:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1600)
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / ('%s_m390_%s.png' % (TAG, v))))
                pg.evaluate("window.scrollTo(0, 900)")
                pg.wait_for_timeout(500)
                pg.screenshot(path=str(SHOT / ('%s_m390_%s_s2.png' % (TAG, v))))
            print('errors', errs[:6])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
