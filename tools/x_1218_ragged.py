#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 줄바꿈 목록에서 칸 폭이 제각각인 묶음 찾기 (390 · 1280)."""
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
  const out = [];
  const seen = new Set();
  document.querySelectorAll('section[data-view]').forEach(sec => {
    if (sec.hidden || sec.closest('[hidden]')) return;
    sec.querySelectorAll('*').forEach(el => {
      const cs = getComputedStyle(el);
      if (cs.display !== 'flex' && cs.display !== 'grid') return;
      if (cs.flexWrap !== 'wrap' && cs.display !== 'grid') return;
      const kids = [...el.children].filter(k => {
        const r = k.getBoundingClientRect();
        return r.width > 4 && r.height > 4 && getComputedStyle(k).display !== 'none';
      });
      if (kids.length < 2) return;
      const ws = kids.map(k => Math.round(k.getBoundingClientRect().width));
      const hs = kids.map(k => Math.round(k.getBoundingClientRect().height));
      const rows = new Set(kids.map(k => Math.round(k.getBoundingClientRect().top)));
      const max = Math.max(...ws), min = Math.min(...ws);
      const varw = max - min;
      const sum = ws.reduce((a, b) => a + b, 0);
      const cw = Math.round(el.getBoundingClientRect().width);
      const key = el.className + '|' + kids.length;
      if (seen.has(key)) return;
      seen.add(key);
      out.push({c: (el.className || el.tagName).toString().slice(0, 44), n: kids.length,
                ws: ws, rows: rows.size, varw: varw, sum: sum, cw: cw,
                x: Math.round(el.getBoundingClientRect().left),
                r: Math.round(el.getBoundingClientRect().right),
                kid: (kids[0].className || kids[0].tagName).toString().slice(0, 30)});
    });
  });
  return JSON.stringify(out);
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
            for g in d:
                flag = 'RAGGED' if g['varw'] > 10 and g['rows'] > 1 else ''
                if not flag:
                    continue
                print('%-12s %-44s n=%d rows=%d  폭 %s  (전체 %d, 합 %d) %s'
                      % (st, g['c'], g['n'], g['rows'], g['ws'][:8], g['cw'], g['sum'], g['kid']))
        print('errs', errs[:2])
        ctx.close()
        br.close()


if __name__ == '__main__':
    run(int(sys.argv[2]) if len(sys.argv) > 2 else 390, int(sys.argv[3]) if len(sys.argv) > 3 else 844,
        len(sys.argv) <= 2 or int(sys.argv[2]) < 700)
