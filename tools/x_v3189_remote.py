#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.189 — 실서버(Vercel) 대표 스크린샷 → screenshots/v3189_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3189_remote')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # 화면 전수 — 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2000)
    for st in ['today', 'calendar', 'sites', 'records', 'notices', 'manual', 'plan']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_390.png' % st)))
        print('saved r_%s_390' % st, flush=True)
    ctx.close()

    # 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2400)
    for st in ['today', 'calendar']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_1280.png' % st)))
        print('saved r_%s_1280' % st, flush=True)
    ctx.close()

    # 인쇄(플랜 인쇄 · PDF) 1쪽
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2200)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(500)
    pg.pdf(path=str(OUT / 'r_print_today.pdf'), format='A4', print_background=True)
    pg.screenshot(path=str(OUT / 'r_print_today_1.png'))
    print('saved r_print_today', flush=True)
    ctx.close()
    br.close()
