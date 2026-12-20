#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — title 에만 뜻이 있는 조작(390) 실측."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

JS = r"""() => {
  const out = [];
  document.querySelectorAll('section[data-view]:not([hidden]) [title]').forEach(el => {
    const t = (el.getAttribute('title') || '').trim();
    if (t.length < 6) return;
    const r = el.getBoundingClientRect();
    if (r.width < 6 || r.height < 6) return;
    const own = (el.innerText || '').trim().slice(0, 40);
    out.push({own, title: t.slice(0, 70), cls: (el.className || '').toString().slice(0, 30)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1600)
    for v in VIEWS:
        pg.evaluate("v => { location.hash = '#' + v; }", v)
        pg.wait_for_timeout(800)
        d = json.loads(pg.evaluate(JS))
        print('#### %s %d' % (v, len(d)))
        for x in d[:10]:
            print('   ', json.dumps(x, ensure_ascii=False)[:220])
    br.close()
