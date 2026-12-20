#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.218 실서버 추가 스크린샷 — 스크롤 머리말 그림자(1280) · 칩 묶음 화면(390 도감)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

URL = sys.argv[1]; TAG = sys.argv[2]
OUT = pathlib.Path('/workspace/screenshots/v3218_remote'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, URL, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 460)"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_scrolled_header_1280.png' % TAG)))
    pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(300)
    ctx.close()
    ctx, pg, errs = T.open_page(br, URL, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.screenshot(path=str(OUT / ('%s_catalog_chips_390.png' % TAG)))
    ctx.close()
    br.close()
print('DONE extra', TAG)
