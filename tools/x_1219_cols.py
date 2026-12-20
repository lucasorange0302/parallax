#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 목록 안 세로 열(2번째 칸)이 줄마다 어긋나는 곳 찾기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'catalog', 'calendar', 'sites', 'learn', 'guide', 'glossary', 'science', 'records',
         'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage', 'board', 'mysky', 'skymap']

PROBE = r"""() => {
  const out = [];
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return '[]';
  const kids = [...root.querySelectorAll('*')].filter(el => {
    const r = el.getBoundingClientRect();
    return r.width > 40 && r.height > 10 && el.offsetParent !== null;
  });
  kids.forEach(el => {
    const ch = [...el.children].filter(c => {
      const r = c.getBoundingClientRect();
      return r.width > 6 && r.height > 6;
    });
    if (ch.length < 2 || ch.length > 5) return;
    // 이 요소가 '줄' 이고, 그 안의 자식들이 칸 — 자식 수가 같은 형제 요소가 여럿인지
    const sibs = [...el.parentElement.children].filter(s => s.children.length === ch.length);
    if (sibs.length < 4) return;
    // 2번째 칸의 왼쪽 x
    const xs = sibs.map(s => {
      const c = [...s.children].filter(k => k.getBoundingClientRect().width > 6);
      return c.length > 1 ? Math.round(c[1].getBoundingClientRect().left) : null;
    }).filter(x => x !== null);
    if (xs.length < 4) return;
    const spread = Math.max(...xs) - Math.min(...xs);
    if (spread >= 5) {
      out.push({cls: (el.className || el.tagName).toString().slice(0, 44), n: sibs.length, spread,
        xs: [...new Set(xs)].slice(0, 6),
        kids: ch.map(c => (c.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 12)).slice(0, 4)});
    }
  });
  const seen = new Set();
  return JSON.stringify(out.filter(o => { const k = o.cls; if (seen.has(k)) return false; seen.add(k); return true; }).slice(0, 14));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
            ctx, pg, _ = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('#####', w)
            for st in VIEWS:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(500)
                r = pg.evaluate(PROBE)
                if r and r != '[]':
                    print(' ', st, r[:900])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
