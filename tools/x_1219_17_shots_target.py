#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 before/after targeted shots — v3.201 실서버 ↔ v3.202 로컬."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3202'); SHOT.mkdir(parents=True, exist_ok=True)

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

def scroll_el(pg, sel):
    pg.evaluate("""(sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""", sel)
    pg.wait_for_timeout(350)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200 if MODE == 'before' else 1500)
        # calendar check-inline
        pg.evaluate("() => { location.hash = '#calendar'; }"); pg.wait_for_timeout(1200 if MODE == 'before' else 800)
        scroll_el(pg, '#hidePast')
        pg.screenshot(path=str(SHOT / ('%s_calendar_checkin_%d.png' % (prefix, w))))
        # catalog check-inline
        pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(1200 if MODE == 'before' else 800)
        scroll_el(pg, '#onlyVisible')
        pg.screenshot(path=str(SHOT / ('%s_catalog_checkin_%d.png' % (prefix, w))))
        # sites: check-inline + map
        pg.evaluate("() => { location.hash = '#sites'; }"); pg.wait_for_timeout(2200)
        scroll_el(pg, '#onlyNoBooking')
        pg.screenshot(path=str(SHOT / ('%s_sites_checkin_%d.png' % (prefix, w))))
        scroll_el(pg, '#krMap')
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(SHOT / ('%s_map_region_%d.png' % (prefix, w))))
        try:
            pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
            pg.wait_for_timeout(900)
            scroll_el(pg, '#krMap'); pg.wait_for_timeout(300)
            pg.screenshot(path=str(SHOT / ('%s_map_site_%d.png' % (prefix, w))))
            # together
            pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="both"]'); if (b) b.click(); }""")
            pg.wait_for_timeout(700)
            scroll_el(pg, '#krMap'); pg.wait_for_timeout(300)
            pg.screenshot(path=str(SHOT / ('%s_map_both_%d.png' % (prefix, w))))
            # cards elevation
            pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
            pg.wait_for_timeout(700)
        except Exception as e:
            print('map toggle err', str(e)[:100])
        # elevation card: 태백 매봉산
        scroll_el(pg, '#krMapList')
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(SHOT / ('%s_map_list_%d.png' % (prefix, w))))
        # learn search label
        pg.evaluate("() => { location.hash = '#learn'; }"); pg.wait_for_timeout(1400)
        scroll_el(pg, '.lu-search')
        pg.screenshot(path=str(SHOT / ('%s_learn_search_%d.png' % (prefix, w))))
        ctx.close()
    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done', MODE)
