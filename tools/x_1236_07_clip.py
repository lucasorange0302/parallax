#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 clipped-content scan — texts/controls cut by an overflow:hidden/clip ancestor."""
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
OUT = pathlib.Path('/workspace/screenshots/v3236')

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

CLIP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  if (!vis.length) return '[]';
  const out = [];
  const seen = new Set();
  const els = vis[0].querySelectorAll('*');
  for (const el of els) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    // nearest clipping ancestor (x), excluding scrollable
    let a = el.parentElement, clip = null;
    while (a && a !== document.body) {
      const acs = getComputedStyle(a);
      if (acs.overflowX === 'hidden' || acs.overflowX === 'clip') { clip = a; break; }
      if (acs.overflowX === 'auto' || acs.overflowX === 'scroll') { clip = null; break; }
      a = a.parentElement;
    }
    if (!clip) continue;
    const cr = clip.getBoundingClientRect();
    const overR = r.right - cr.right, overL = cr.left - r.left;
    if (overR > 1.5 || overL > 1.5) {
      const isLeafText = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      const interactive = el.matches('button, a, input, select, summary, [role="button"]') || el.querySelector('button, a[href], input, select');
      if (!isLeafText && !interactive) continue;
      if (el.closest('.hero-sky')) continue;
      const key = (el.className || el.tagName) + '|' + Math.round(r.right) + '|' + Math.round(overR);
      if (seen.has(key)) continue; seen.add(key);
      out.push({cls: String(el.className || el.tagName).slice(0, 30), tag: el.tagName,
        t: (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').slice(0, 34),
        w: Math.round(r.width), overR: Math.round(overR), overL: Math.round(overL),
        clipCls: String(clip.className || clip.tagName).slice(0, 24)});
    }
  }
  return JSON.stringify(out.slice(0, 60));
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
            r = json.loads(pg.evaluate(CLIP))
            if r:
                res['%d:%s' % (w, st)] = r
                print(w, st, len(r), json.dumps(r[:4], ensure_ascii=False)[:460], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT / ('clipped_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== clipped', TAG, sum(len(v) for v in res.values()), 'items in', len(res), 'views')
