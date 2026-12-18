#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 탐색 2 — sites 지도 초록 표식 · 겹침/잘림 훑기"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

GREEN_SITE = r"""() => {
  const strong = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null;
    return (g > r + 25 && g > b + 10) ? String(c) : null; };
  const out = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    ['fill', 'stroke', 'color', 'backgroundColor'].forEach(k => {
      const v = strong(cs[k]);
      if (v) out.push({ k: k, v: v, tag: el.tagName, cls: el.getAttribute('class'),
        f: el.getAttribute('fill'), s: el.getAttribute('stroke'),
        par: el.parentElement ? (el.parentElement.getAttribute('class') || el.parentElement.tagName) : null,
        html: el.outerHTML.slice(0, 160) });
    });
  });
  return JSON.stringify(out);
}
"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(2500)
        pg.keyboard.press('r')
        pg.wait_for_timeout(600)
        print(json.dumps(json.loads(pg.evaluate(GREEN_SITE)), ensure_ascii=False, indent=1)[:3000])
        pg.screenshot(path='/workspace/screenshots/v3177_dev/sites_red_390.png')
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
