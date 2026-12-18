#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 탐색 — 글자 잘림(text-overflow/scrollWidth 초과) 탐지, 390·1280"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '[]';
  const bad = [];
  const walk = el => {
    if (el.offsetParent === null) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    // text-bearing leaf-ish nodes
    if (el.children.length === 0) {
      const t = (el.textContent || '').trim();
      if (t && el.scrollWidth > el.clientWidth + 1 && cs.overflowX !== 'visible' && el.clientWidth > 0) {
        const r = el.getBoundingClientRect();
        bad.push({t: t.slice(0, 50), cw: el.clientWidth, sw: el.scrollWidth, cls: (el.className || '').toString().slice(0, 40),
                  tag: el.tagName, w: Math.round(r.width), x: Math.round(r.x)});
      }
    }
    // ellipsis-based clipping: scrollWidth > clientWidth with overflow hidden even with children
    if (el.children.length > 0 && el.scrollWidth > el.clientWidth + 1 && cs.overflow !== 'visible' && cs.overflowX === 'hidden' && el.clientWidth > 0) {
      const t = (el.textContent || '').replace(/\s+/g, ' ').trim();
      if (t && t.length > 3) {
        const r = el.getBoundingClientRect();
        bad.push({t: t.slice(0, 60), cw: el.clientWidth, sw: el.scrollWidth, cls: (el.className || '').toString().slice(0, 40),
                  tag: el.tagName, w: Math.round(r.width), x: Math.round(r.x), parent: true});
      }
    }
    for (const c of el.children) walk(c);
  };
  walk(sec);
  return JSON.stringify(bad.slice(0, 30));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(1200)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(1000 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1800)
                    bad = json.loads(pg.evaluate(PROBE))
                    if bad:
                        print('=== %dx%d #%s (%d)' % (w, h, v, len(bad)))
                        for b in bad[:12]:
                            print('   ', json.dumps(b, ensure_ascii=False))
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
