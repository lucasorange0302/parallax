#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 작은 글자(<11px) 분포."""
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
  if (!root) return 'null';
  const buckets = {};
  let thin = 0;
  root.querySelectorAll('*').forEach(el => {
    if (!el.childNodes.length) return;
    let hasText = false;
    el.childNodes.forEach(n => { if (n.nodeType === 3 && n.textContent.trim().length > 1) hasText = true; });
    if (!hasText) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    const px = Math.round(parseFloat(cs.fontSize) * 10) / 10;
    if (px >= 11) return;
    thin++;
    const key = px + 'px ' + (el.className || el.tagName).toString().slice(0, 40);
    (buckets[key] = buckets[key] || {n: 0, t: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 22)}).n++;
  });
  return JSON.stringify({thin, top: Object.entries(buckets).sort((a, b) => b[1].n - a[1].n).slice(0, 12)});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, _ = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        tot = 0
        for st in VIEWS:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(450)
            r = pg.evaluate(PROBE)
            if r and r != 'null':
                d = json.loads(r)
                tot += d['thin']
                print(st, d['thin'], json.dumps(d['top'][:6], ensure_ascii=False)[:400])
        print('TOTAL thin', tot)
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
