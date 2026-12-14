#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 가로로 넘치는 줄과 그 끝맺음(페이드) 상태 점검"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = (sys.argv[2].split(',') if len(sys.argv) > 2 else
          ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
           'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
           'lab', 'manual', 'mypage'])
W = int(sys.argv[3]) if len(sys.argv) > 3 else 390

PROBE = r"""() => {
  const out = [];
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (!view) return out;
  view.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    if (!(cs.overflowX === 'auto' || cs.overflowX === 'scroll')) return;
    const over = el.scrollWidth - el.clientWidth;
    if (over <= 2) return;
    out.push({cls: (el.className || '').toString().slice(0, 40), id: el.id, over: over,
              fade: el.classList.contains('is-hscroll'),
              mask: (cs.maskImage || cs.webkitMaskImage || 'none').slice(0, 24)});
  });
  return out;
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1400 if v in ('live', 'skymap', 'sites', 'spacearchive') else 800)
            d = pg.evaluate(PROBE)
            if d:
                print('==', v, W)
                for it in d:
                    print('  ', json.dumps(it, ensure_ascii=False))
        if errs:
            print('ERR', errs[:2])
        br.close()
finally:
    if srv:
        srv.shutdown()
