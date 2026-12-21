#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 사전 탐색 5 — 화면 머리 여백·간격·타이포 위계 일관성."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return 'null';
  const sh = vis.querySelector('.section-head');
  if (!sh) return 'null';
  const cs = getComputedStyle(sh);
  const h2 = sh.querySelector('h2');
  const h2cs = h2 ? getComputedStyle(h2) : null;
  const sub = sh.querySelector('.section-sub');
  const ey = sh.querySelector('.eyebrow');
  const wrap = sh.parentElement;
  const next = sh.nextElementSibling;
  const rc = sh.getBoundingClientRect(), rn = next ? next.getBoundingClientRect() : null;
  return JSON.stringify({
    st: vis.id, mb: cs.marginBottom, mt: cs.marginTop, pb: cs.paddingBottom,
    h2fs: h2cs ? h2cs.fontSize : null, h2lh: h2cs ? h2cs.lineHeight : null, h2ls: h2cs ? h2cs.letterSpacing : null,
    subfs: sub ? getComputedStyle(sub).fontSize : null, subcolor: sub ? getComputedStyle(sub).color : null,
    eyfs: ey ? getComputedStyle(ey).fontSize : null,
    gapToNext: rn ? Math.round(rn.top - rc.bottom) : null,
    nextCls: next ? (next.className || '').toString().slice(0, 30) : null,
    wrapClass: (wrap.className || '').toString().slice(0, 30),
  });
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, f in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, f, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
            print(w, pg.evaluate(PROBE))
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
