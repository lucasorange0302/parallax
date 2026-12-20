#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 같은 컴포넌트(클래스)가 화면마다 다른 크기로 그려지는지."""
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

PROBE = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return '{}';
  const out = {};
  root.querySelectorAll('button, a[href], summary, input, select, [role=button]').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const c = (el.className || el.tagName).toString().trim().split(/\s+/)[0] || el.tagName;
    const k = c;
    out[k] = out[k] || [];
    out[k].push([Math.round(r.width), Math.round(r.height)]);
  });
  const res = {};
  Object.entries(out).forEach(([k, v]) => {
    const hs = [...new Set(v.map(x => x[1]))];
    res[k] = {n: v.length, hs: hs.sort((a, b) => a - b).slice(0, 5)};
  });
  return JSON.stringify(res);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, _ = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in VIEWS:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(450)
            r = pg.evaluate(PROBE)
            if not r or r == '{}':
                continue
            d = json.loads(r)
            small = [(k, v) for k, v in d.items() if min(v['hs']) < 32 or len(v['hs']) > 1]
            if small:
                print(st, json.dumps({k: v for k, v in small}, ensure_ascii=False)[:800])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
