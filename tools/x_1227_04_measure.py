#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.227 measure target-list layout at 5 widths."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

JS = r"""() => {
  const t = document.querySelector('#tonightTargets'); if (!t) return 'null';
  const panel = t.closest('.panel'); const pr = panel.getBoundingClientRect();
  const items = [...t.children].filter(c => c.classList.contains('target-item'));
  const meas = items.slice(0, 3).map(it => {
    const r = it.getBoundingClientRect(); const cs = getComputedStyle(it);
    const geo = it.querySelector('.t-geo'); const btn = it.querySelector('.aim-btn');
    const gr = geo ? geo.getBoundingClientRect() : null; const br = btn ? btn.getBoundingClientRect() : null;
    const head = it.firstElementChild; const hr = head ? head.getBoundingClientRect() : null;
    return {w: Math.round(r.width), right: Math.round(r.right), cols: cs.gridTemplateColumns, minW: cs.minWidth,
      geoW: gr ? Math.round(gr.width) : 0, btnW: br ? Math.round(br.width) : 0, headW: hr ? Math.round(hr.width) : 0,
      stateW: (()=>{const s=it.querySelector('.state-tag'); return s?Math.round(s.getBoundingClientRect().width):0;})(),
      stateRight: (()=>{const s=it.querySelector('.state-tag'); return s?Math.round(s.getBoundingClientRect().right):0;})()};
  });
  const tr = t.getBoundingClientRect(); const ts = getComputedStyle(t);
  return JSON.stringify({vw: innerWidth, panel: {l: Math.round(pr.left), r: Math.round(pr.right), w: Math.round(pr.width)},
    list: {l: Math.round(tr.left), r: Math.round(tr.right), w: Math.round(tr.width), sw: t.scrollWidth, cw: t.clientWidth, cols: ts.gridTemplateColumns},
    items: meas, docOver: document.documentElement.scrollWidth - document.documentElement.clientWidth});
}"""

out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        r = json.loads(pg.evaluate(JS))
        out[w] = r
        print(w, json.dumps(r, ensure_ascii=False), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
pathlib.Path('/workspace/screenshots/v3227/measure_%s.json' % TAG).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
