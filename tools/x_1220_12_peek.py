#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 미리보기 — 360/768/1024 실서버 화면."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3210_peek'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, tag in [(360, 800, True, '360'), (768, 1024, False, '768'), (1024, 768, False, '1024'), (1280, 800, False, '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1800)
        for st in ('today', 'catalog', 'sites', 'calendar', 'mypage', 'live'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st not in ('live',) else 1400)
            pg.screenshot(path=str(OUT / ('%s_%s.png' % (tag, st))))
        ctx.close()
    br.close()
print('done')
