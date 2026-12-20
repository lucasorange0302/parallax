#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 요소 단위 확대 스크린샷."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'el'
OUT = pathlib.Path('/workspace/tmp/%s' % TAG)
OUT.mkdir(parents=True, exist_ok=True)
# (name, view, selector)
ITEMS = [('summary', 'today', '#today .summary-card'),
         ('hours', 'today', '#today .hourly, #today [id*=hour]'),
         ('hero', 'today', '#today .hero-card, #today .hero'),
         ('sites_top', 'sites', '#sites .sites-wrap'),
         ('records_top', 'records', '#records .rec-grid'),
         ('notices_top', 'notices', '#notices .nt-list'),
         ('glossary_top', 'glossary', '#glossary .gloss-list')]

srv, base = (None, BASE) if BASE else T.local_server()
BASE = base
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1800)
        for name, v, sel in ITEMS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(1500)
            try:
                loc = pg.locator(sel).first
                if loc.count() == 0:
                    print('miss', name, sel); continue
                loc.scroll_into_view_if_needed()
                pg.wait_for_timeout(300)
                loc.screenshot(path=str(OUT / ('%d_%s.png' % (w, name))))
            except Exception as e:
                print('err', name, str(e)[:100])
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
print('done')
