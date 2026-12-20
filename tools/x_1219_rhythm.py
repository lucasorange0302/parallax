#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 화면 리듬(블록 사이 간격) · 제목 크기/자간 · 본문 줄 길이 재기."""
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

RHYTHM = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return 'null';
  const kids = [...root.children].filter(k => k.getBoundingClientRect().height > 8 && k.offsetParent !== null);
  const gaps = [];
  for (let i = 1; i < kids.length; i++) {
    const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
    gaps.push(Math.round(b.top - a.bottom));
  }
  const heads = [...root.querySelectorAll('h1,h2,h3')].slice(0, 8).map(h => {
    const cs = getComputedStyle(h);
    return {t: h.tagName, fs: cs.fontSize, lh: cs.lineHeight, ls: cs.letterSpacing,
      mt: cs.marginTop, mb: cs.marginBottom, fw: cs.fontWeight};
  });
  // 본문 문단 줄 길이
  const paras = [...root.querySelectorAll('.section-sub, .hero-sub, .cat-panel-lead, p')]
    .filter(p => p.offsetParent !== null && p.textContent.trim().length > 40)
    .slice(0, 6).map(p => {
      const cs = getComputedStyle(p);
      const w = p.getBoundingClientRect().width;
      const fs = parseFloat(cs.fontSize);
      return {ch: Math.round(w / (fs * 0.62)), w: Math.round(w), fs: fs, lines: Math.round(p.getBoundingClientRect().height / parseFloat(cs.lineHeight || fs * 1.6))};
    });
  return JSON.stringify({gaps: gaps.slice(0, 10), heads: heads, paras: paras});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(1280, 800, False, 'desktop.html'), (390, 844, True, 'mobile.html')]:
            ctx, pg, _ = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('#####', w)
            for st in VIEWS:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(450)
                r = pg.evaluate(RHYTHM)
                if r and r != 'null':
                    d = json.loads(r)
                    print(' ', st, 'gaps', d['gaps'], 'heads', [(x['t'], x['fs'], x['mb']) for x in d['heads']],
                          'paras', [(x['ch'], x['lines']) for x in d['paras']])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
