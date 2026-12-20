#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.191 탐색용 — 320px 폭 넘침 · 21px 글자 크기 넘침 점검(실서버)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
PROBE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  const wide = [];
  if (over > 0) {
    document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > de.clientWidth + 2 || r.left < -2)) wide.push((el.className || el.tagName).toString().slice(0, 40));
    });
  }
  return JSON.stringify({over, wide: wide.slice(0, 6)});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(320, 640), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700)
        d = json.loads(pg.evaluate(PROBE))
        if d['over']:
            print('320 OVER', st, d)
    print('errs', errs[:3])
    ctx.close()
    br.close()
