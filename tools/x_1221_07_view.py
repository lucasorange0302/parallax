#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.218 사전 — 20개 화면 화면 전체 스크린샷(390·1280) 검토용."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    import test_v38 as _T
    SRV, BASE = _T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3218'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, f, dev in [(390, 844, True, 'mobile.html', '390'), (1280, 800, False, 'desktop.html', '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, f, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            if st == 'live':
                pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_view_%s_%s.png' % (TAG, st, dev))))
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
print('DONE view shots', TAG, BASE)
