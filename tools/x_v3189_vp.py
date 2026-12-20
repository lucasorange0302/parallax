#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면별 뷰포트 캡처 — 읽을 수 있는 크기로 20화면 훑어보기."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vp'
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)

SHOTS = [('today', [0, 700, 1500]), ('calendar', [0, 800]), ('sites', [0, 900]),
         ('learn', [0, 700]), ('records', [0, 700]), ('news', [0, 700]),
         ('board', [0, 400]), ('mysky', [0, 500]), ('spacearchive', [0, 600]), ('manual', [0, 500])]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(900)
    for st, offs in SHOTS:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1300)
        for o in offs:
            pg.evaluate("(y) => window.scrollTo(0, y)", o)
            pg.wait_for_timeout(500)
            path = OUT / ('%s_%s_%d.png' % (TAG, st, o))
            pg.screenshot(path=str(path))
            print('saved', path.name, flush=True)
    ctx.close()
    br.close()
