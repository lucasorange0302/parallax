#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 개발용 — 쿠키 상태·자리·크기 + 순수 글자와 겹친 넓이를 잇달아 찍습니다."""
import sys
import time
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

INK = r"""() => {
  const panel = document.querySelector('section[data-view]:not([hidden])') || document.body;
  const walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT);
  const boxes = []; let n;
  while ((n = walker.nextNode())) {
    const s = (n.nodeValue || '').trim();
    if (s.length < 2) continue;
    const pe = n.parentElement; if (!pe) continue;
    const cs = getComputedStyle(pe);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
    if (pe.closest('[hidden], .cookie-float')) continue;
    if (pe.closest('button, a[href], [role="button"]')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) {
      if (r.width < 3 || r.height < 3) continue;
      boxes.push([r.left, r.top, r.right, r.bottom]);
    }
  }
  window.__ink = boxes;
  return boxes.length;
}"""

STATE = """() => { const cf = document.getElementById('cookieFloat');
  if (!cf) return 'none';
  const r = cf.getBoundingClientRect();
  const tf = getComputedStyle(cf.querySelector('.cookie-float-btn')).transform;
  let sc = 1; const m = /matrix\\(([^)]+)\\)/.exec(tf);
  if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }
  let a = 0;
  for (const b of (window.__ink || [])) {
    const ix = Math.min(r.right, b[2]) - Math.max(r.left, b[0]);
    const iy = Math.min(r.bottom, b[3]) - Math.max(r.top, b[1]);
    if (ix > 0 && iy > 0) a += ix * iy;
  }
  return [cf.className, +(+getComputedStyle(cf).opacity).toFixed(2), +sc.toFixed(2), Math.round(r.x), Math.round(r.y),
          Math.round(a) + '/' + Math.round(r.width * r.height)]; }"""


def main():
    view = sys.argv[1] if len(sys.argv) > 1 else 'science'
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    base_url = (sys.argv[3] if len(sys.argv) > 3 else '').rstrip('/')
    srv, base = (None, base_url) if base_url else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + view, viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        print('ink boxes', pg.evaluate(INK))
        for i in range(n):
            print(pg.evaluate(STATE))
            time.sleep(0.35)
        print('errs', errs[:3])
        br.close()


if __name__ == '__main__':
    main()
