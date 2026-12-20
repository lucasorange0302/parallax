#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 실서버(Vercel) 대표 스크린샷 → screenshots/v3192_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3192_remote')
OUT.mkdir(parents=True, exist_ok=True)


def hide(pg):
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    hide(pg); pg.wait_for_timeout(2200)
    for st in ['today', 'calendar', 'sites', 'records', 'notices', 'manual', 'plan']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_390.png' % st)))
        print('saved r_%s_390' % st, flush=True)
    ctx.close()

    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    hide(pg); pg.wait_for_timeout(2400)
    for st in ['today', 'calendar']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_1280.png' % st)))
        print('saved r_%s_1280' % st, flush=True)
    ctx.close()
    br.close()
print('remote shots done')
