#!/usr/bin            python3
# -*- coding: utf-8 -*-
"""레드라이트에서 학습관 그림 전체(LearnFigs.keys)의 파란 색 목록"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
JS = r"""() => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs';
    host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:1;background:#000'; document.body.appendChild(host); }
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.12) return null; return (b > r + 25 && b > g + 10) ? String(c) : null; };
  const seen = {};
  window.LearnFigs.keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    host.querySelectorAll('svg *').forEach(el => {
      const cs = getComputedStyle(el);
      [['fill', cs.fill], ['stroke', cs.stroke]].forEach(p => { const v = bluish(p[1]);
        if (v) { const key = el.tagName + '|' + p[0] + '|' + v; seen[key] = (seen[key] || 0) + 1; } });
    });
  });
  host.innerHTML = '';
  return JSON.stringify({ keys: window.LearnFigs.keys.length, seen: seen });
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1500)
            pg.keyboard.press('r')
            pg.wait_for_timeout(400)
            r = json.loads(pg.evaluate(JS))
            print('figs', r['keys'], 'total hits', sum(r['seen'].values()))
            for k, n in sorted(r['seen'].items(), key=lambda x: -x[1]):
                print(' %3d  %s' % (n, k))
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
