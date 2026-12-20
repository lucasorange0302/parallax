#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실서버(v3.184) 대표 화면 — screenshots/v3184_remote/"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3184_remote'); OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    for st in ['notices', 'glossary', 'calendar', 'today']:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1400)
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / ('r_m390_%s.png' % st)))
    print('m errs', errs[:1]); ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    for st in ['sites', 'notices', 'today', 'lab']:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1400)
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / ('r_d1280_%s.png' % st)))
    print('d errs', errs[:1]); ctx.close(); br.close()
