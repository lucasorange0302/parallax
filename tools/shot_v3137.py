#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.137 회차 — 화면 둘러보기용 스크린샷"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3137-survey')
OUT.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

VIEWS = ['today', 'live', 'skymap', 'catalog', 'lab', 'guide', 'sites', 'plan',
         'mysky', 'board', 'mypage', 'calendar', 'science', 'learn', 'records', 'news', 'notices', 'manual']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for v in VIEWS:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#' + v, viewport=(390, 844))
        pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                    "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / ('p390-%s-1.png' % v)))
        pg.evaluate("window.scrollBy(0, 800)")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('p390-%s-2.png' % v)))
        pg.evaluate("window.scrollBy(0, 800)")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('p390-%s-3.png' % v)))
        if errs:
            print(v, 'ERR', errs[:3])
        ctx.close()
    br.close()
print('done', OUT)
