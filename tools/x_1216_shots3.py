#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""쿠키가 글자 위를 지나는 순간을 찾아 스크린샷 — 수정 전·후 같은 조건(Math.random 고정).

  python3 tools/x_1216_shots3.py https://parallax-kr.vercel.app before_v3174
  python3 tools/x_1216_shots3.py "" after_v3174
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'shots'
VIEW = sys.argv[3] if len(sys.argv) > 3 else 'records'
N = int(sys.argv[4]) if len(sys.argv) > 4 else 16
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)
FIXRND = "Math.random = function(){ return 0.42; };"

SAMPLE = r"""() => {
  function nodeLines(node) {
    var rg = document.createRange(); rg.selectNodeContents(node);
    var out = [], rs = rg.getClientRects();
    for (var i = 0; i < rs.length; i++) if (rs[i].width > 1.5 && rs[i].height > 4) out.push(rs[i]);
    return out;
  }
  function hitAt(x, y) {
    var els = document.elementsFromPoint(x, y);
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (e.id === 'cookieFloat' || (e.closest && e.closest('#cookieFloat'))) continue;
      var tn = [];
      for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) tn.push(n);
      for (var k = 0; k < tn.length; k++) {
        var lines = nodeLines(tn[k]);
        for (var j = 0; j < lines.length; j++) {
          var r = lines[j];
          if (x >= r.left - 1 && x <= r.right + 1 && y >= r.top - 1 && y <= r.bottom + 1)
            return { font: parseFloat(getComputedStyle(e).fontSize), txt: tn[k].nodeValue.replace(/\s+/g, ' ').trim().slice(0, 18) };
        }
      }
    }
    return null;
  }
  const cf = document.getElementById('cookieFloat');
  if (!cf) return { none: true };
  const r = cf.getBoundingClientRect(), cs = getComputedStyle(cf);
  const btn = cf.querySelector('.cookie-float-btn');
  const vis = btn ? btn.getBoundingClientRect() : r;
  const pts = [[r.left + r.width/2, r.top + r.height/2], [r.left + 6, r.top + 6], [r.right - 6, r.top + 6],
               [r.left + 6, r.bottom - 6], [r.right - 6, r.bottom - 6]];
  let hit = null;
  for (const p of pts) { const h = hitAt(p[0], p[1]); if (h) { hit = h; break; } }
  return { x: Math.round(r.x), y: Math.round(r.y), op: Number(cs.opacity).toFixed(2), cls: cf.className,
           visW: Math.round(vis.width), hit: hit };
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + VIEW, viewport=(390, 844), mobile=True,
                                        init_extra=FIXRND)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
            pg.wait_for_timeout(2500)
            for i in range(N):
                pg.wait_for_timeout(1000)
                d = pg.evaluate(SAMPLE)
                pg.screenshot(path=str(SHOT / ('%s_%s_%02d.png' % (TAG, VIEW, i))))
                print('%02d x=%3s y=%3s op=%s cls=%-34s vis=%3s hit=%s' % (
                    i, d.get('x'), d.get('y'), d.get('op'), d.get('cls'), d.get('visW'),
                    (d.get('hit') or {}).get('txt', '')))
            print('errs', errs[:3])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
