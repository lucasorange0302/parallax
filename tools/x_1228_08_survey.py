#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','learn','lab','manual','mypage','notices','records','spacearchive']
OUT = pathlib.Path('/workspace/screenshots/v3228/survey'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, ARG, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st in ('live','skymap','sites','spacearchive','catalog','learn') else 650)
            pg.screenshot(path=str(OUT / ('%s_%d_%s.png' % (TAG, w, st))))
        ctx.close()
    br.close()
print('survey done')
