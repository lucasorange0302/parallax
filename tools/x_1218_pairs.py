#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — v3.188 before/after 요소 캡처 (표기 비교용)

  python3 tools/x_1218_pairs.py https://parallax-kr.vercel.app before
  python3 tools/x_1218_pairs.py https://parallax-kr.vercel.app after
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3188')
OUT.mkdir(parents=True, exist_ok=True)

JOBS = [
    ('spacearchive', '.sa-card >> nth=0', 'sa_card_meta'),
    ('mysky', '#msGrid .ms-card >> nth=0', 'mysky_card_meta'),
    ('news', 'section[data-view="news"] .news-card >> nth=0', 'news_time'),
    ('today', '#today .panel-note >> nth=0', 'today_nearest'),
    ('calendar', '#nextEvent', 'calendar_next'),
    ('board', '#bdCount', 'board_count'),
    ('sites', '.krmap-foot', 'map_foot'),
    ('calendar', '#eventList .event-item >> nth=0', 'calendar_event_item'),
]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    for st, sel, name in JOBS:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(2600 if st in ('spacearchive', 'news', 'mysky') else 1400)
        try:
            loc = pg.locator(sel.split('>>')[0].strip())
            if 'nth=' in sel:
                n = int(sel.split('nth=')[1])
                loc = loc.nth(n)
            loc.scroll_into_view_if_needed(timeout=4000)
            pg.wait_for_timeout(300)
            path = OUT / ('%s_%s.png' % (TAG, name))
            loc.screenshot(path=str(path))
            print('saved', path.name)
        except Exception as e:
            print('fail', name, str(e)[:120])
    print('errs', errs[:2])
    ctx.close()
    br.close()
