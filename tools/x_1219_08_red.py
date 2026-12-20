#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 레드라이트 픽셀 점검 — 남은 푸른 픽셀 비율."""
import json, pathlib, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/v3199/red'); OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('red?', pg.evaluate("() => document.body.classList.contains('red')"))
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1400)
        f = OUT / ('red_%s.png' % st)
        pg.screenshot(path=str(f))
        im = Image.open(f).convert('RGB')
        px = im.load(); w, h = im.size
        blue = 0; bright = 0; tot = 0
        for y in range(0, h, 3):
            for x in range(0, w, 3):
                r, g, b = px[x, y]; tot += 1
                if b > 45 and b > r * 0.55: blue += 1
                if r + g + b > 600: bright += 1
        print('%-13s blue %.2f%% bright %.2f%%' % (st, blue * 100.0 / tot, bright * 100.0 / tot), flush=True)
    ctx.close()
    if srv: srv.shutdown()
    br.close()
