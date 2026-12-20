#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.191 탐색용 — 20화면의 보이는 글자 덤프(390/1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(__file__).resolve().parent / 'out' / 'v3191_text'
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    b = BASE or base
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, b, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            txt = pg.evaluate("() => { const s = [...document.querySelectorAll('section[data-view]')].find(x => !x.hidden); return s ? s.innerText : ''; }")
            (OUT / ('%s_%d.txt' % (st, w))).write_text(txt, encoding='utf-8')
        ctx.close()
    br.close()
    srv.shutdown()
print('done', OUT)
