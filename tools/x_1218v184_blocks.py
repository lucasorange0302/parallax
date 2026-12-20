#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 화면의 '판'이 놓인 자리: 판 사이 세로 간격 · 안쪽 여백으로 정해지는 글자 왼쪽 끝 · 테두리/모서리.

  사용: python3 tools/x_1218v184_blocks.py [base] [width]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
W = int(sys.argv[2] if len(sys.argv) > 2 else 390)
STATES = ['today', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide',
          'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const wrap = sec.querySelector('.wrap') || sec;
  const kids = [...wrap.children].filter(c => {
    const r = c.getBoundingClientRect();
    return r.width > 200 && r.height > 30;
  });
  const rows = kids.map(c => {
    const s = getComputedStyle(c);
    const r = c.getBoundingClientRect();
    const first = c.querySelector('p, h2, h3, li, span, div');
    let textX = null;
    if (first) {
      const t = document.createTreeWalker(c, NodeFilter.SHOW_TEXT);
      let n;
      while ((n = t.nextNode())) {
        if (n.textContent.trim().length > 3) {
          const rg = document.createRange(); rg.selectNodeContents(n);
          const b = rg.getBoundingClientRect();
          if (b.width > 0) { textX = Math.round(b.x); break; }
        }
      }
    }
    return {cls: (c.className || c.tagName).toString().slice(0, 34), y: Math.round(r.y), h: Math.round(r.h),
      x: Math.round(r.x), w: Math.round(r.width), pad: s.padding.replace(/px/g, ''),
      rad: s.borderRadius, bc: s.borderTopColor, bw: s.borderTopWidth, textX,
      mb: s.marginBottom, gapAfter: null};
  });
  for (let i = 1; i < rows.length; i++) rows[i - 1].gapAfter = rows[i].y - (rows[i - 1].y + rows[i - 1].h);
  return JSON.stringify({rows: rows.slice(0, 14),
    secPad: getComputedStyle(sec).padding.replace(/px/g, ''),
    wrapPad: getComputedStyle(wrap).padding.replace(/px/g, ''),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    mob = W <= 560
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(W, 900), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(850)
            d = json.loads(pg.evaluate(PROBE))
            print('\n=== %s  sec=%s wrap=%s over=%s' % (st, d['secPad'], d['wrapPad'], d['over']))
            for r in d['rows']:
                print('   %-30s y=%-5s h=%-4s x=%-4s w=%-4s pad=%-16s rad=%-6s textX=%-5s gap=%s' % (
                    r['cls'], r['y'], r['h'], r['x'], r['w'], r['pad'], r['rad'], r['textX'], r['gapAfter']))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
