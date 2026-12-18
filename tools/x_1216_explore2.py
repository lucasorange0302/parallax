#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 17시 회차 — 실브라우저 탐색용 스크린샷 캡처(수정 전/후 공용)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = (sys.argv[2] if len(sys.argv) > 2 else 'before')
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)
VIEWS = (sys.argv[3].split(',') if len(sys.argv) > 3 else ['today', 'live', 'catalog', 'sites', 'records', 'learn', 'plan', 'quiz'])
DEV = (390, 844, True)


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + VIEWS[0], viewport=DEV[:2], mobile=DEV[2])
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0')}catch(e){}")
            for v in VIEWS:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1500)
                pg.evaluate("window.scrollTo(0,0)")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / ('%s_m390_%s.png' % (TAG, v))))
            # 데스크톱 1장
            ctx.close()
            ctx2 = br.new_context(viewport={'width': 1280, 'height': 800}, locale='ko-KR', timezone_id='Asia/Seoul')
            pg2 = ctx2.new_page()
            pg2.goto(base + '/desktop.html#today', wait_until='load')
            try:
                pg2.wait_for_load_state('networkidle', timeout=8000)
            except Exception:
                pass
            pg2.wait_for_timeout(2200)
            for v in ('today', 'records'):
                pg2.evaluate("location.hash = '#%s'" % v)
                pg2.wait_for_timeout(1500)
                pg2.evaluate("window.scrollTo(0,0)")
                pg2.wait_for_timeout(400)
                pg2.screenshot(path=str(SHOT / ('%s_d1280_%s.png' % (TAG, v))))
            print('errors', errs[:5])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
