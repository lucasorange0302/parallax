#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2.163 — 11px 미만 글자에 실제로 font-size 를 정하는 규칙(선택자)을 찾습니다."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
STATES = (sys.argv[3].split(',') if len(sys.argv) > 3 else
          ['today', 'calendar', 'sites', 'catalog', 'spacearchive', 'glossary', 'skymap', 'live'])

PROBE = r"""() => {
  const rules = [];
  for (const sheet of document.styleSheets) {
    let rl; try { rl = sheet.cssRules; } catch (e) { continue; }
    const walk = list => {
      for (const r of list) {
        if (r.cssRules) { if (!r.conditionText || window.matchMedia(r.conditionText).matches) walk(r.cssRules); continue; }
        if (r.style && r.style.fontSize) rules.push([r.selectorText, r.style.fontSize]);
      }
    };
    walk(rl);
  }
  const out = {};
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (!view) return out;
  view.querySelectorAll('*').forEach(el => {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.getBoundingClientRect().width < 2) return;
    if (parseFloat(cs.fontSize) >= 10.9) return;
    if (el instanceof SVGElement) return;
    let hit = null;
    for (const [sel, fs] of rules) {
      try { if (el.matches(sel)) hit = sel + ' → ' + fs; } catch (e) {}
    }
    const k = hit || ('inherit ← ' + (el.parentElement ? el.parentElement.className : ''));
    out[k] = (out[k] || 0) + 1;
  });
  return out;
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        agg = collections.Counter()
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1400 if v in ('live', 'skymap', 'sites', 'spacearchive') else 700)
            d = pg.evaluate(PROBE)
            for k, n in d.items():
                agg[k] += n
        for k, n in agg.most_common(40):
            print(n, '|', k[:110])
        print('TOTAL', sum(agg.values()))
        br.close()
finally:
    if srv:
        srv.shutdown()
