#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 화면별 세로 리듬(블록 사이 간격) 실측. 390 · 1280."""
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

PROBE = r"""() => {
  const sec = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden && !s.closest('[hidden]'));
  if (!sec) return JSON.stringify({v: ''});
  let host = sec.querySelector('.wrap') || sec.querySelector('.hub-panel.is-active') || sec;
  let kids = [...host.children].filter(e => {
    const r = e.getBoundingClientRect();
    return r.height > 0 && getComputedStyle(e).display !== 'none';
  });
  if (kids.length === 1 && kids[0].children.length > 2) kids = [...kids[0].children];
  const rows = kids.map(e => {
    const r = e.getBoundingClientRect();
    const cs = getComputedStyle(e);
    return {c: (e.className || e.tagName).toString().slice(0, 40),
            t: Math.round(r.top + scrollY), h: Math.round(r.height),
            mt: Math.round(parseFloat(cs.marginTop)), mb: Math.round(parseFloat(cs.marginBottom))};
  });
  const gaps = [];
  for (let i = 1; i < rows.length; i++) gaps.push(rows[i].t - (rows[i-1].t + rows[i-1].h));
  return JSON.stringify({v: sec.id, host: host.className, rows: rows, gaps: gaps});
}"""


def run(w, h, mob):
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("location.hash = '#%s'" % st)
            pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
            d = json.loads(pg.evaluate(PROBE))
            print('== %d %s  (%s)' % (w, st, d.get('host', '')[:40]))
            for i, r in enumerate(d.get('rows', [])):
                g = d['gaps'][i] if i < len(d.get('gaps', [])) else ''
                print('   %-40s h=%4d  gap→ %s  (mt %d mb %d)' % (r['c'], r['h'], g, r['mt'], r['mb']))
        print('errs', errs[:3])
        ctx.close()
        br.close()


if __name__ == '__main__':
    run(int(sys.argv[2]) if len(sys.argv) > 2 else 390, int(sys.argv[3]) if len(sys.argv) > 3 else 844,
        len(sys.argv) <= 2 or int(sys.argv[2]) < 700)
