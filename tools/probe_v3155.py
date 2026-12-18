#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.155 후보 찾기용 탐침 — 누르기 너무 작은 요소 · 너무 작은 글자 · 대비"""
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
DEV = [(360, 800, True), (390, 844, True), (1280, 800, False)]

TAP = r"""() => {
  const out = [];
  const sel = 'button, a[href], [role="button"], input:not([type=hidden]), select, summary, [tabindex]:not([tabindex="-1"])';
  document.querySelectorAll(sel).forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || cs.pointerEvents === 'none') return;
    if (r.width < 44 || r.height < 44) {
      out.push({ t: (el.textContent || '').trim().slice(0, 26) || el.id || el.className.toString().slice(0, 30),
                 w: Math.round(r.width), h: Math.round(r.height), cls: (el.className.toString() || '').slice(0, 50) });
    }
  });
  return JSON.stringify(out.slice(0, 40));
}"""

SMALL = r"""() => {
  const out = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (!el.childNodes.length) return;
    const txt = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
    if (!txt) return;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 10.5) out.push({ t: txt.slice(0, 30), fs: fs, cls: (el.className.toString() || '').slice(0, 40) });
  });
  return JSON.stringify(out.slice(0, 40));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in DEV:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                print('===== %dx%d' % (w, h))
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(650 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1300)
                    taps = json.loads(pg.evaluate(TAP))
                    small = json.loads(pg.evaluate(SMALL))
                    if taps or small:
                        print(' [%s] 작은 누름 %d · 작은 글자 %d' % (v, len(taps), len(small)))
                        for t in taps[:6]:
                            print('    tap', t)
                        for s in small[:4]:
                            print('    txt', s)
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
