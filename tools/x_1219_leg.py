#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sites 범례 · catalog 탭 정렬 실측."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

LEG = r"""() => {
  const el = document.querySelector('.krmap-legend');
  if (!el) return 'null';
  const cs = getComputedStyle(el);
  const items = [...el.children].map(k => {
    const r = k.getBoundingClientRect();
    return {x: Math.round(r.left), w: Math.round(r.width), t: Math.round(r.top),
      txt: (k.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 14)};
  });
  return JSON.stringify({cls: el.className, display: cs.display, gtc: cs.gridTemplateColumns, gap: cs.gap, items});
}"""

CATTABS = r"""() => {
  const el = document.querySelector('#catalog .cat-tabs, #catalog .cat2-tabs, .cat-tabs');
  if (!el) return 'null';
  const cs = getComputedStyle(el);
  const items = [...el.children].map(k => {
    const r = k.getBoundingClientRect();
    const b = k.querySelector('b, strong, span');
    return {x: Math.round(r.left), w: Math.round(r.width), right: Math.round(r.right),
      t: Math.round(r.top), jc: getComputedStyle(k).justifyContent, ta: getComputedStyle(k).textAlign,
      txt: (k.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 16)};
  });
  return JSON.stringify({cls: el.className, display: cs.display, gtc: cs.gridTemplateColumns, items});
}"""

BADGE = r"""() => {
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.position === 'fixed' && cs.display !== 'none' && el.getBoundingClientRect().width > 4) {
      const r = el.getBoundingClientRect();
      out.push({cls: (el.className || el.tagName).toString().slice(0, 40), x: Math.round(r.left), y: Math.round(r.top),
        w: Math.round(r.width), h: Math.round(r.height), txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 20)});
    }
  });
  return JSON.stringify(out.slice(0, 8));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (402, 874, True, 'mobile.html'), (768, 1024, False, 'desktop.html')]:
            ctx, pg, _ = T.open_page(br, base, page, '#sites', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(700)
            print('##', w, 'LEG', pg.evaluate(LEG)[:700])
            pg.evaluate("location.hash='#catalog'")
            pg.wait_for_timeout(700)
            print('##', w, 'CAT', pg.evaluate(CATTABS)[:700])
            pg.evaluate("location.hash='#today'")
            pg.wait_for_timeout(700)
            print('##', w, 'FIXED', pg.evaluate(BADGE)[:400])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
