#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — before 화면 캡처(실서버)"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)

SHOTS = [
    (390, 844, True, ['today', 'calendar', 'sites', 'records', 'learn', 'news', 'spacearchive', 'notices', 'board', 'mysky', 'plan', 'catalog']),
    (1280, 800, False, ['today', 'calendar', 'records', 'sites']),
]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, states in SHOTS:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(900)
        for st in states:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1200)
            path = OUT / ('%s_%s_%d.png' % (TAG, st, w))
            pg.screenshot(path=str(path), full_page=True)
            print('saved', path.name)
        ctx.close()
    br.close()
