#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 눈으로 보기 위한 몇 장(390)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3203_probe/look'); OUT.mkdir(parents=True, exist_ok=True)
STATES = sys.argv[2].split(',') if len(sys.argv) > 2 else ['today', 'calendar', 'catalog', 'sites', 'guide', 'science', 'glossary', 'manual']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1100 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1500)
        pg.screenshot(path=str(OUT / ('look_%s_1.png' % st)))
        pg.evaluate("window.scrollBy(0, 760)")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('look_%s_2.png' % st)))
    ctx.close(); br.close()
print('done')
