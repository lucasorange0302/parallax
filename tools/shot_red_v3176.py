#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 모드 스크린샷 — 파란 색이 남은 자리"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'screenshots/v3176probe')
OUT.mkdir(parents=True, exist_ok=True)
TAG = sys.argv[3] if len(sys.argv) > 3 else 'red'


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1200)
            pg.keyboard.press('r')
            pg.wait_for_timeout(700)
            # 오늘 밤 시간별 구름·비 차트로 스크롤
            for sel, name in [('.cc-scores', 'red_hours'), ('.cc-cols', 'red_cloudchart')]:
                el = pg.query_selector(sel)
                if el:
                    el.scroll_into_view_if_needed()
                    pg.wait_for_timeout(500)
                    pg.screenshot(path=str(OUT / ('%s_%s.png' % (TAG, name))))
            pg.evaluate("location.hash = '#calendar'")
            pg.wait_for_timeout(1500)
            el = pg.query_selector('#skcGrid')
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(600)
                pg.screenshot(path=str(OUT / ('%s_calendar.png' % TAG)))
            pg.evaluate("location.hash = '#learn'")
            pg.wait_for_timeout(1600)
            pg.screenshot(path=str(OUT / ('%s_learn.png' % TAG)))
            el = pg.query_selector('.learn-fig svg, svg.figure, .fig svg')
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(600)
                pg.screenshot(path=str(OUT / ('%s_learn_fig.png' % TAG)))
            print('errs', errs[:3])
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
