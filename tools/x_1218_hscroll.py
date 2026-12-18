#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — 가로로 넘치는데 끝 페이드(is-hscroll)가 없는 줄 찾기"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1280, 800, False)]

PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const s of vis) {
    for (const el of [...s.querySelectorAll('*')]) {
      const cs = getComputedStyle(el);
      const ox = cs.overflowX;
      if (!(ox === 'auto' || ox === 'scroll')) continue;
      const over = el.scrollWidth - el.clientWidth;
      if (over < 3 || el.clientWidth < 40) continue;
      const r = el.getBoundingClientRect();
      if (r.height < 4) continue;
      const mask = cs.maskImage || cs.webkitMaskImage || 'none';
      out.push({
        sel: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + '.' + (el.className || '').toString().split(' ').filter(c => c && c !== 'is-hscroll' && c !== 'is-faded-l' && c !== 'is-faded-r').slice(0, 2).join('.'),
        cls: (el.className || '').toString(),
        over, cw: el.clientWidth,
        mask: mask === 'none' ? 'none' : mask.slice(0, 40),
        cls_mask: cs.webkitMaskImage !== 'none',
        kids: el.children.length,
        txt: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 44)
      });
    }
  }
  return out;
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(900)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1000)
            res['%s@%d' % (st, w)] = pg.evaluate(PROBE)
        ctx.close()
    br.close()

for key in sorted(res):
    rows = res[key]
    if not rows:
        continue
    print('==', key)
    for r in rows:
        print('   %-42s over %4d/%4d  mask=%s  | %s' % (r['sel'][:42], r['over'], r['cw'], r['mask'], r['txt']))
