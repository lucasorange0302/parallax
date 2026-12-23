#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 before — 겹친 글자·넘침 텍스트·카드 마감 스캔 (20화면 × 5기기)."""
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
SCAN = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  if (!vis.length) return '[]';
  const root = vis[0];
  const leaves = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (el.closest('[hidden]') || el.closest('details:not([open])')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    if (el.closest('.sr-only, .visually-hidden')) continue;
    leaves.push({el, t, r, cs});
  }
  const out = [];
  for (let i = 0; i < leaves.length; i++) {
    for (let j = i + 1; j < leaves.length; j++) {
      const a = leaves[i], b = leaves[j];
      if (a.el === b.el) continue;
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (ox > 3 && oy > 3) {
        const ar = a.r.width * a.r.height, br = b.r.width * b.r.height;
        if (ox * oy > 0.35 * Math.min(ar, br)) {
          out.push({a: a.t.slice(0, 16), b: b.t.slice(0, 16), ox: Math.round(ox), oy: Math.round(oy),
            ac: String(a.el.className || a.el.tagName).slice(0, 26), bc: String(b.el.className || b.el.tagName).slice(0, 26)});
        }
      }
    }
  }
  return JSON.stringify(out.slice(0, 30));
}"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            r = json.loads(pg.evaluate(SCAN))
            if r:
                res['%d:%s' % (w, st)] = r
                print(w, st, len(r), json.dumps(r[:3], ensure_ascii=False)[:400], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT / ('overlap_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== overlap', TAG, sum(len(v) for v in res.values()), 'in', len(res))
