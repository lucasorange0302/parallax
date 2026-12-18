#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — 화면별 첫 화면(뷰포트) 캡처"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vp_before'
STATES = sys.argv[3].split(',') if len(sys.argv) > 3 else ['sites', 'plan', 'mysky', 'board', 'spacearchive', 'mypage', 'glossary', 'science']
W = int(sys.argv[4]) if len(sys.argv) > 4 else 390
OUT = pathlib.Path('/workspace/screenshots/v3188')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    mob = W < 768
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                               viewport=(W, 844 if mob else 800), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(800)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1300)
        path = OUT / ('%s_%s_%d.png' % (TAG, st, W))
        pg.screenshot(path=str(path))
        print('saved', path.name)
    ctx.close()
    br.close()
