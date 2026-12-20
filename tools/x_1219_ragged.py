#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 카드 격자의 들쭉날쭉(같은 줄 높이·발치 정렬) 재기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""(sel) => {
  const cards = [...document.querySelectorAll(sel)].filter(c => {
    const r = c.getBoundingClientRect();
    return r.width > 20 && r.height > 20 && c.offsetParent !== null;
  });
  if (!cards.length) return 'null';
  const rows = {};
  cards.forEach(c => {
    const r = c.getBoundingClientRect();
    const k = Math.round(r.top / 4);
    (rows[k] = rows[k] || []).push({h: Math.round(r.height), b: Math.round(r.bottom),
      w: Math.round(r.width), t: (c.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 24)});
  });
  const out = Object.values(rows).filter(g => g.length > 1).map(g => {
    const hs = g.map(x => x.h), bs = g.map(x => x.b);
    return {n: g.length, hmin: Math.min(...hs), hmax: Math.max(...hs),
      bspread: Math.max(...bs) - Math.min(...bs),
      ws: [...new Set(g.map(x => x.w))].slice(0, 4),
      t: g.map(x => x.t).slice(0, 6)};
  });
  return JSON.stringify({n: cards.length, rows: out.slice(0, 6)});
}"""

FOOT = r"""(cardSel, footSel) => {
  const cards = [...document.querySelectorAll(cardSel)].filter(c => c.offsetParent !== null);
  if (!cards.length) return 'null';
  const rows = {};
  cards.forEach(c => {
    const f = c.querySelector(footSel);
    const r = c.getBoundingClientRect();
    if (!f) return;
    const fr = f.getBoundingClientRect();
    const k = Math.round(r.top / 4);
    (rows[k] = rows[k] || []).push({cardH: Math.round(r.height), footTopFromTop: Math.round(fr.top - r.top),
      footGapBelow: Math.round(r.bottom - fr.bottom)});
  });
  const out = Object.values(rows).filter(g => g.length > 1).map(g => ({
    n: g.length,
    tops: [...new Set(g.map(x => x.footTopFromTop))],
    gaps: [...new Set(g.map(x => x.footGapBelow))],
    hs: [...new Set(g.map(x => x.cardH))]}));
  return JSON.stringify(out.slice(0, 6));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(1280, 800, False, 'desktop.html'), (390, 844, True, 'mobile.html')]:
            ctx, pg, _ = T.open_page(br, base, page, '#catalog', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('#####', w)
            for st, sel in [('today', '.target-item'), ('today', '.dd-card'), ('today', '.top3-item'),
                            ('catalog', '.obj-card'), ('sites', '.site-card'), ('calendar', '.event-item'),
                            ('calendar', '.skc'), ('glossary', '.gloss-item'), ('news', '.nc'),
                            ('spacearchive', '.sa-card'), ('records', '.rec-item'), ('notices', '.nt-item'),
                            ('learn', '.learn-topic'), ('learn', '.learn-qna')]:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(500)
                r = pg.evaluate(PROBE, sel)
                if r and r != 'null':
                    print(' ', st, sel, r[:700])
            print('  FOOT catalog', pg.evaluate(FOOT, '.obj-card') if False else '')
            pg.evaluate("location.hash = '#catalog'")
            pg.wait_for_timeout(600)
            print('  FOOT obj', pg.evaluate(FOOT, ['.obj-card', '.aim-row'])[:400])
            print('  FOOT site', pg.evaluate(FOOT, ['.site-card', '.site-links'])[:400])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
