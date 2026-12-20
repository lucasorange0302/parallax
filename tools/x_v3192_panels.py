#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 주요 패널 요소 스크린샷(390)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3192')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)

    def shot(sel, name):
        try:
            el = pg.locator(sel).first
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(300)
            el.screenshot(path=str(OUT / ('panel_%s_390.png' % name)), timeout=8000)
            print('ok', name, flush=True)
        except Exception as e:
            print('fail', name, str(e)[:120], flush=True)

    shot('#summaryCard, .summary-card', 'summary')
    shot('.cc-panel, #ccWrap', 'cloud')
    shot('#planetPanel, .planet-panel', 'planets')
    shot('.dday-panel', 'dday')
    shot('.timeline-panel', 'timeline')

    pg.evaluate("() => { location.hash = '#calendar'; }"); pg.wait_for_timeout(1400)
    shot('.skycal-panel', 'skycal')
    shot('.lunar-note', 'lunar')
    pg.evaluate("() => { location.hash = '#sites'; }"); pg.wait_for_timeout(1800)
    shot('#krMapPanel, .krmap-panel', 'krmap')
    shot('.site-card, .sc-card, #siteList > *', 'sitecard')
    pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(1300)
    shot('.obj-card', 'objcard')
    pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(1600)
    shot('#liveHud, .live-hud', 'livehud')
    ctx.close(); br.close(); srv.shutdown()
