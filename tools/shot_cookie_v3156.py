#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 전후 스크린샷 — 쿠키가 글자 위에 있을 때를 잡아 찍습니다.

  사용: python3 tools/shot_cookie_v3156.py before https://parallax-kr.vercel.app
        python3 tools/shot_cookie_v3156.py after            (로컬)
  · 창을 150ms 마다 재어, 쿠키가 글자(잉크)를 12% 넘게 덮는 순간을 기다렸다가 전체 화면을 찍습니다.
  · after(로컬 v3.156)는 그 순간 쿠키가 작아져(is-text) 있어야 합니다.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

TAG = sys.argv[1] if len(sys.argv) > 1 else 'after'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3156')
OUT.mkdir(parents=True, exist_ok=True)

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

SAMPLE = r"""() => {
  const cf = document.getElementById('cookieFloat');
  if (!cf) return null;
  const r = cf.getBoundingClientRect();
  const cs = getComputedStyle(cf);
  const btn = cf.querySelector('.cookie-float-btn');
  const tf = getComputedStyle(btn).transform;
  let sc = 1; const m = /matrix\(([^)]+)\)/.exec(tf);
  if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }
  let a = 0;
  for (const b of (window.__ink || [])) {
    const ix = Math.min(r.right, b[2]) - Math.max(r.left, b[0]);
    const iy = Math.min(r.bottom, b[3]) - Math.max(r.top, b[1]);
    if (ix > 0 && iy > 0) a += ix * iy;
  }
  return [cf.className, +(+cs.opacity).toFixed(2), +sc.toFixed(2), a, Math.round(r.width * r.height)];
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for v in ['records', 'science', 'glossary']:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1600)
            pg.evaluate(INK)
            got = None
            for i in range(160):
                s = pg.evaluate(SAMPLE)
                if s and s[3] > s[4] * 0.12 and 'is-title' not in s[0]:
                    got = s
                    break
                pg.wait_for_timeout(150)
            pg.screenshot(path=str(OUT / ('%s_%s_390.png' % (TAG, v))))
            print(v, 'captured' if got else 'no overlap found', got)
            ctx.close()
        br.close()


if __name__ == '__main__':
    main()
