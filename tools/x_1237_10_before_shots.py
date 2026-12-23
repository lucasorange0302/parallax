#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3237'); OUT.mkdir(exist_ok=True)
BASE = 'https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    pg.screenshot(path=str(OUT/'before_today_390.png'))
    for st in ['calendar','sites','plan','board','mypage']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(OUT/('before_%s_390.png' % st)))
    ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    pg.screenshot(path=str(OUT/'before_today_1280.png'))
    for st in ['calendar','sites','plan']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(OUT/('before_%s_1280.png' % st)))
    ctx.close(); br.close()
print('ok')
