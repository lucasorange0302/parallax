#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 떠다니는 쿠키가 실제 글자(줄 상자)를 덮는지 재는 계측 (수정 전·후 공용).

  · 화면마다 12초 동안 300ms 간격으로 쿠키 자리를 표본으로 잡고,
    쿠키 원 안(중심·가장자리 4점)에 **글자 줄 상자**가 걸리는지 Range.getClientRects 로 잽니다.
  · 걸린 표본에서 쿠키의 opacity·크기 배율·클래스(is-title/is-text/is-over)를 함께 기록합니다.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = (sys.argv[2].split(',') if len(sys.argv) > 2 else
         ['records', 'sites', 'catalog', 'learn', 'today', 'board'])
SECS = float(sys.argv[3]) if len(sys.argv) > 3 else 12.0

SETUP = r"""() => {
  window.__cfProbe = (function () {
    var cache = new Map();
    function nodeLines(node) {
      var rg = document.createRange();
      rg.selectNodeContents(node);
      var out = [];
      var rs = rg.getClientRects();
      for (var i = 0; i < rs.length; i++) if (rs[i].width > 1.5 && rs[i].height > 4) out.push(rs[i]);
      return out;
    }
    function hitAt(x, y) {
      var els = document.elementsFromPoint(x, y);
      for (var i = 0; i < els.length; i++) {
        var e = els[i];
        if (e.id === 'cookieFloat' || (e.closest && e.closest('#cookieFloat'))) continue;
        var cs = getComputedStyle(e);
        if (cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
        var tn = [];
        for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) tn.push(n);
        if (!tn.length) continue;
        for (var k = 0; k < tn.length; k++) {
          var lines = nodeLines(tn[k]);
          for (var j = 0; j < lines.length; j++) {
            var r = lines[j];
            if (x >= r.left - 1 && x <= r.right + 1 && y >= r.top - 1 && y <= r.bottom + 1) {
              return { tag: e.tagName + '.' + (e.className || '').toString().slice(0, 40),
                       font: cs.fontSize, rect: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)],
                       txt: (tn[k].nodeValue || '').replace(/\s+/g, ' ').trim().slice(0, 26) };
            }
          }
        }
      }
      return null;
    }
    function sample() {
      var cf = document.getElementById('cookieFloat');
      if (!cf) return { none: true };
      var cs = getComputedStyle(cf);
      if (cs.display === 'none') return { hidden: true, cls: cf.className };
      var b = cf.getBoundingClientRect();
      var btn = cf.querySelector('.cookie-float-btn');
      var bs = btn ? getComputedStyle(btn).transform : '';
      var pts = [[b.left + b.width / 2, b.top + b.height / 2], [b.left + 4, b.top + 4],
                 [b.right - 4, b.top + 4], [b.left + 4, b.bottom - 4], [b.right - 4, b.bottom - 4]];
      var hits = [];
      for (var i = 0; i < pts.length; i++) {
        var h = hitAt(pts[i][0], pts[i][1]);
        if (h) hits.push(h);
      }
      return { x: Math.round(b.left), y: Math.round(b.top), w: Math.round(b.width), h: Math.round(b.height),
               opacity: Number(cs.opacity).toFixed(2), cls: cf.className, btnTransform: bs,
               hits: hits.length, hit: hits[0] || null };
    }
    return { sample: sample };
  })();
  return 'ok';
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
            pg.evaluate(SETUP)
            print('errs', errs[:3])
            for v in VIEWS:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(2600)
                n = int(SECS / 0.3)
                rows = []
                for i in range(n):
                    rows.append(json.loads(pg.evaluate("JSON.stringify(window.__cfProbe.sample())")))
                    pg.wait_for_timeout(300)
                live = [r for r in rows if not r.get('none') and not r.get('hidden')]
                over = [r for r in live if r.get('hits')]
                # 연속으로 걸린 최장 구간
                best = cur = 0
                for r in live:
                    cur = cur + 1 if r.get('hits') else 0
                    best = max(best, cur)
                ops = sorted({r['opacity'] for r in over})
                clss = sorted({r['cls'] for r in over})
                fonts = sorted({r['hit']['font'] for r in over if r.get('hit')})
                txts = [r['hit']['txt'] for r in over if r.get('hit')][:4]
                print('%s: 표본 %d · 쿠키 보임 %d · 글자 위 %d (%.0f%%) · 최장 연속 %d표본(%.1fs) · opacity %s · class %s · fonts %s'
                      % (v, len(rows), len(live), len(over), 100.0 * len(over) / max(1, len(live)), best, best * 0.3,
                         ops, clss, fonts))
                for t in txts:
                    print('     글자:', t)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
