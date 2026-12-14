#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 작은 글자 하한을 브라우저에서 먼저 실험(파일 수정 없이)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
STATES = (sys.argv[3].split(',') if len(sys.argv) > 3 else
          ['today', 'calendar', 'spacearchive', 'glossary', 'sites', 'catalog'])

CSS = r"""
html[data-layout="mobile"] .panel-note,
html[data-layout="mobile"] .panel-foot,
html[data-layout="mobile"] .field-label,
html[data-layout="mobile"] .vb-txt,
html[data-layout="mobile"] .hour-meta,
html[data-layout="mobile"] .night-legend,
html[data-layout="mobile"] .top3-why,
html[data-layout="mobile"] .side-hint,
html[data-layout="mobile"] .sum-label,
html[data-layout="mobile"] .score-basis,
html[data-layout="mobile"] .coord-note,
html[data-layout="mobile"] .cloud-legend { font-size: .72rem; }
html[data-layout="mobile"] .hour-moon { font-size: .7rem; }
html[data-layout="mobile"] .cc-val, html[data-layout="mobile"] .cc-h { font-size: .64rem; }
html[data-layout="mobile"] .night-seg { font-size: .66rem; }
html[data-layout="mobile"] .night-seg span { font-size: .62rem; }
html[data-layout="mobile"] .night-marker::after { font-size: .62rem; }
html[data-layout="mobile"] .ws-badge { font-size: .66rem; }
html[data-layout="mobile"] .ws-why { font-size: .72rem; }
html[data-layout="mobile"] .data-table th { font-size: .68rem; }
.site-tag { font-size: .72rem; }
.site-region-tag { font-size: .72rem; }
.gloss-group-tag { font-size: .7rem; white-space: nowrap; }
.skc-sc { font-size: .64rem; }
.skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .64rem; }
.skc-dow { font-size: .66rem; }
.ms-date, .ms-pct { font-size: .66rem; }
.badge { font-size: .72rem; }
.type-tag, .event-type { font-size: .7rem; }
.dd-kind, .dd-meta, .dd-go, .dd-rating { font-size: .72rem; }
.mp-act-lab, .ms-meta, .ms-nick { font-size: .72rem; }
.state-tag { font-size: .7rem; }
.lf-tick, .chip-num, .lu-badge, .aim-btn { font-size: .72rem; }
.ease { font-size: .66rem; }
.sa-tag { font-size: .72rem; }
.sa-meta { font-size: .72rem; }
"""

PROBE = r"""() => {
  const small = [];
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (!view) return {n: 0, n2: 0};
  let n = 0; let n2 = 0;
  view.querySelectorAll('*').forEach(el => {
    if (!el.textContent.trim() || el.children.length) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.getBoundingClientRect().width < 2) return;
    const fs = parseFloat(cs.fontSize);
    if (fs < 10.9) n++; if (fs < 10.5) n2++;
  });
  const de = document.documentElement;
  return {n: n, n2: n2, over: Math.max(0, de.scrollWidth - de.clientWidth), h: de.scrollHeight};
}"""

srv, base = (None, BASE) if BASE else T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3163/exp')
OUT.mkdir(parents=True, exist_ok=True)
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        base_res = {}
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1500 if v in ('live', 'skymap', 'sites', 'spacearchive') else 900)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            base_res[v] = pg.evaluate(PROBE)
        pg.add_style_tag(content=CSS)
        pg.wait_for_timeout(600)
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1500 if v in ('live', 'skymap', 'sites', 'spacearchive') else 900)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(300)
            d = pg.evaluate(PROBE)
            print(v, 'before', json.dumps(base_res[v]), 'after', json.dumps(d), 'ERR' if errs else '')
            pg.screenshot(path=str(OUT / ('%s_%d.png' % (v, W))))
        br.close()
finally:
    if srv:
        srv.shutdown()
