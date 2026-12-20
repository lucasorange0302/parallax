#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 before/after 20화면 전수 스크린샷 — before=v3.200 실서버 · after=v3.201 로컬."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
SHOT = pathlib.Path('/workspace/screenshots/v3201'); SHOT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if MODE == 'before':
        base = 'https://parallax-kr.vercel.app'; prefix = 'before'
    else:
        srv, base = T.local_server(); prefix = 'after'
    wait0 = 2600 if MODE == 'before' else 1600
    waitS = 900 if MODE == 'before' else 650
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(wait0)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(waitS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else waitS + 500)
            pg.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, st, w))))
        ctx.close()
    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done', MODE)
