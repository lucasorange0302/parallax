#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""학습관 그림을 레드라이트에서 그려 파란 색이 남는지 (그림 키 여러 개)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
KEYS = sys.argv[2:] or ['seasons', 'eclipse', 'onion-shell', 'cosmic-budget', 'inertia', 'tides']

JS = r"""(keys) => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs';
    host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:1;background:#000'; document.body.appendChild(host); }
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.15) return null; return (b > r + 25 && b > g + 10) ? String(c) : null; };
  const out = {};
  keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    const hits = [];
    host.querySelectorAll('svg *').forEach(el => {
      const cs = getComputedStyle(el);
      [['fill', cs.fill], ['stroke', cs.stroke]].forEach(p => { const v = bluish(p[1]); if (v) hits.push(el.tagName + ' ' + p[0] + '=' + v); });
    });
    out[k] = hits;
  });
  host.innerHTML = '';
  return JSON.stringify(out);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for red in (False, True):
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(1500)
                if red:
                    pg.keyboard.press('r')
                    pg.wait_for_timeout(500)
                r = json.loads(pg.evaluate(JS, KEYS))
                tot = sum(len(v) for v in r.values())
                print('[%s] 합계 %d' % ('red' if red else 'normal', tot))
                for k, v in r.items():
                    print('  %-14s %d %s' % (k, len(v), json.dumps(v[:4], ensure_ascii=False)))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
