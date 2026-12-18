#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.154 사전 점검용 — 20개 화면 상태 스크린샷 (390·768·1280)

  python3 tools/shot_v3154_before.py [base_url]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3154')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive',
          'notices', 'lab', 'manual', 'mypage']
DEVICES = [(390, 844, True, 'm'), (768, 1024, False, 't'), (1280, 800, False, 'd')]
SLOW = ('live', 'skymap', 'sites', 'spacearchive', 'news')


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob, tag) in DEVICES:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(2600 if v in SLOW else 900)
                    path = OUT / ('%s_%s%s.png' % (TAG, tag, w if v == 'today' else '', ))
                    f = OUT / ('%s_%s_%s.png' % (TAG, tag, v))
                    pg.screenshot(path=str(f), full_page=False)
                print('[%dx%d] shots done, errs %d %s' % (w, h, len(errs), errs[:3]))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
