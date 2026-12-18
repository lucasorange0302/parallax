#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.127 회차 — 화면 눈으로 보기용 스크린샷 도구.

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
  python3 -u tools/shots_v3127.py https://parallax-kr.vercel.app 390 today,news,archive
"""
import os
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
VIEWS = (sys.argv[3] if len(sys.argv) > 3 else 'today').split(',')
TAG = sys.argv[4] if len(sys.argv) > 4 else 'v3127'
OUT = '/workspace/screenshots/' + TAG
os.makedirs(OUT, exist_ok=True)

DISMISS = """() => {
  ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.remove(); });
  document.querySelectorAll('.first-visit button').forEach(b => { if ((b.textContent||'').indexOf('계속') >= 0) b.click(); });
  document.querySelectorAll('.toast').forEach(e => e.remove());
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
    path = 'mobile.html' if W < 700 else 'desktop.html'
    mobile = W < 700
    ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(W, 844 if mobile else 800), mobile=mobile)
    for v in VIEWS:
        name, _, act = v.partition(':')
        pg.evaluate("v => { location.hash = '#' + v; }", name)
        pg.wait_for_timeout(1800)
        pg.evaluate(DISMISS)
        if act:
            try:
                pg.evaluate(act)
                pg.wait_for_timeout(1200)
            except Exception as e:
                print('act fail', name, e)
        pg.screenshot(path=os.path.join(OUT, '%d-%s.png' % (W, name)), full_page=False)
        print('shot', name)
    ctx.close()
    br.close()
