#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — 폰에서 작은 글자(<10px)·작은 누름판(<40px) 실측"""
import json
import pathlib
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

TINY = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const s of vis) {
    for (const el of s.querySelectorAll('*')) {
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) continue;
      const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.nodeValue.trim()).map(n => n.nodeValue.trim()).join(' ');
      if (!own) continue;
      const fs = parseFloat(cs.fontSize);
      if (fs < 10.4) out.push([Math.round(fs*10)/10, el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], own.slice(0, 60)]);
    }
  }
  return out;
}"""

TAPS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  const sel = 'button, [role=button], a[href], select, input, summary, [onclick], .chip, .tab, .btn, .pill';
  for (const s of vis) {
    for (const el of s.querySelectorAll(sel)) {
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || cs.pointerEvents === 'none') continue;
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) continue;
      const txt = (el.innerText || el.getAttribute('aria-label') || el.value || '').replace(/\s+/g, ' ').trim().slice(0, 40);
      if (r.height < 40 || r.width < 30) out.push([Math.round(r.width), Math.round(r.height), el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], txt]);
    }
  }
  return out;
}"""

tiny_all = {}
tap_all = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(800)
        tiny_all[st] = pg.evaluate(TINY)
        tap_all[st] = pg.evaluate(TAPS)
    ctx.close()
    br.close()

print('== 10px 미만 글자 ==')
for st, rows in tiny_all.items():
    if rows:
        c = Counter((r[0], r[1]) for r in rows)
        print('%s: %d개' % (st, len(rows)))
        for (fs, cls), n in c.most_common(8):
            sample = next(r[2] for r in rows if r[0] == fs and r[1] == cls)
            print('   %s px  %s  x%d  | %s' % (fs, cls, n, sample))

print('\n== 작은 누름판 ==')
for st, rows in tap_all.items():
    if rows:
        print('%s: %d개' % (st, len(rows)))
        for r in rows[:10]:
            print('   %dx%d  %s | %s' % (r[0], r[1], r[2], r[3]))
