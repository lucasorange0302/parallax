#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 화면 안에서 '판'들이 세로로 놓인 간격."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
W = int(sys.argv[2] if len(sys.argv) > 2 else 390)
STATES = ['today','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary',
          'science','records','news','spacearchive','notices','lab','manual','mypage']
PROBE = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const cand = [...sec.querySelectorAll('.panel, .card, .hub-panel, .plan-panel')].filter(el => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    if (r.width < 250 || r.height < 60) return false;
    // 중첩된 판은 바깥 판만
    let p = el.parentElement, nest = false;
    while (p && p !== sec) { if (p.matches && p.matches('.panel, .card, .hub-panel')) { nest = true; break; } p = p.parentElement; }
    return !nest;
  });
  const rows = cand.map(el => { const r = el.getBoundingClientRect();
    return {cls: (el.className || '').toString().slice(0, 30), top: Math.round(r.top + scrollY), bot: Math.round(r.bottom + scrollY), w: Math.round(r.width)}; })
    .sort((a, b) => a.top - b.top);
  const gaps = [];
  for (let i = 1; i < rows.length; i++) gaps.push({g: rows[i].top - rows[i-1].bot, a: rows[i-1].cls, b: rows[i].cls});
  return JSON.stringify({rows, gaps});
}"""
def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    mob = W <= 560
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(W, 900), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(PROBE))
            print('\n=== %s  판 %d개' % (st, len(d['rows'])))
            for g in d['gaps'][:8]:
                print('    gap %-4s  %s → %s' % (g['g'], g['a'], g['b']))
        print('errs', errs[:2])
        ctx.close(); br.close()
    if srv: srv.shutdown()
if __name__ == '__main__':
    main()
