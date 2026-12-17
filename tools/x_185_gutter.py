#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 화면마다 본문 왼쪽·오른쪽 끝(거터)이 같은지 잽니다."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '{}';
  const vw = document.documentElement.clientWidth;
  const rows = [];
  const sel = '.card, .panel, .sec-title, .hub-tabs, .wrap > *';
  const seen = new Set();
  sec.querySelectorAll('.card, .panel, .sec-title, h2, .hub-tabs, .wrap').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 120 || r.height < 10) return;
    if (r.bottom < 0 || r.top > document.documentElement.scrollHeight) return;
    const key = [Math.round(r.left), Math.round(r.right), (el.className || '').toString().slice(0, 24)].join('|');
    if (seen.has(key)) return;
    seen.add(key);
    rows.push({cls: (el.className || el.tagName).toString().slice(0, 26), l: Math.round(r.left),
               r: Math.round(vw - r.right), w: Math.round(r.width), t: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 18)});
  });
  return JSON.stringify({vw, rows: rows.slice(0, 14)});
}"""

out = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, tag) in [(390, 844, True, 'm'), (1280, 900, False, 'd')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(750)
            out['%s_%s' % (tag, st)] = json.loads(pg.evaluate(JS))
        ctx.close()
    br.close()

for tag in ('m', 'd'):
    print('====', tag)
    for st in STATES:
        d = out['%s_%s' % (tag, st)]
        ls = sorted({r['l'] for r in d.get('rows', [])})
        rs = sorted({r['r'] for r in d.get('rows', [])})
        print('%-14s left=%s right=%s' % (st, ls, rs))
        for r in d.get('rows', [])[:4]:
            print('      ', r['l'], r['r'], r['w'], r['cls'], '|', r['t'])
