#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 화면에서 글자가 가장 작은 자리(9px 미만)를 찾습니다.

  사용: python3 tools/x_1218v184_tiny.py [base] [width]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
W = int(sys.argv[2] if len(sys.argv) > 2 else 390)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const out = [];
  const seen = {};
  document.querySelectorAll('body *').forEach(el => {
    if (!el.closest('section[data-view]:not([hidden])')) return;
    if (!el.textContent || !el.textContent.trim()) return;
    if (el.children.length && ![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none') return;
    const fs = parseFloat(s.fontSize);
    if (fs >= 9) return;
    const key = [fs, (el.className || el.tagName).toString().slice(0, 30), s.color].join('|');
    if (seen[key]) { seen[key].n++; return; }
    const o = {fs: fs, cls: (el.className || el.tagName).toString().slice(0, 34), c: s.color,
      ls: s.letterSpacing, t: el.textContent.replace(/\s+/g, ' ').trim().slice(0, 20),
      w: Math.round(r.width), n: 1};
    seen[key] = o; out.push(o);
  });
  const cells = [...document.querySelectorAll('#skcGrid .skc-day')].slice(0, 40).map(c => {
    const p = c.querySelector('.skc-pct');
    if (!p) return null;
    const pr = p.getBoundingClientRect(), cr = c.getBoundingClientRect();
    const s = getComputedStyle(p);
    return {txt: p.textContent, w: Math.round(pr.width), cellW: Math.round(cr.width),
      fs: s.fontSize, ls: s.letterSpacing, over: Math.round(cr.right - pr.right)};
  }).filter(Boolean);
  return JSON.stringify({out, cells});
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
            print('\n=== %s' % st)
            for o in d['out'][:12]:
                print('   %s', json.dumps(o, ensure_ascii=False))
            if d['cells']:
                print('   CELLS', json.dumps(d['cells'][:10], ensure_ascii=False))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
