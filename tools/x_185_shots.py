#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색용 — 20화면 첫 화면 스크린샷 + 몽타주"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/x185_shots')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, tag) in [(390, 844, True, 'm'), (1280, 900, False, 'd')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT / ('%s_%s.png' % (tag, st))), full_page=False)
        if errs:
            print('errs', w, errs[:3])
        ctx.close()
    br.close()
print('done', len(list(OUT.glob('*.png'))))
