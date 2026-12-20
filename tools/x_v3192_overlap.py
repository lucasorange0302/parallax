#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 20화면 텍스트 겹침·패널 밖 넘침 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return JSON.stringify({ov: []});
  const items = [];
  const all = vis.querySelectorAll('*');
  all.forEach(e => {
    if (e.closest('svg')) return;
    if (e.children.length) return;
    const t = (e.innerText || '').trim(); if (!t) return;
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    if (r.bottom < 0 || r.top > 4000) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
    items.push({e, r, t: t.slice(0, 20), cls: (e.className||'').toString().slice(0,25), tag: e.tagName});
  });
  const ov = [];
  for (let i = 0; i < items.length; i++) {
    for (let j = i + 1; j < items.length; j++) {
      const a = items[i], b = items[j];
      if (a.e.contains(b.e) || b.e.contains(a.e)) continue;
      const x = Math.max(0, Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left));
      const y = Math.max(0, Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top));
      if (!x || !y) continue;
      const area = x * y;
      const small = Math.min(a.r.width*a.r.height, b.r.width*b.r.height);
      if (area / small > 0.35 && small > 20) ov.push({a: a.t, ac: a.cls, b: b.t, bc: b.cls, f: +(area/small).toFixed(2)});
    }
  }
  // fixed/sticky elements covering: skip
  return JSON.stringify({ov: ov.slice(0, 12), n: ov.length});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            d = json.loads(pg.evaluate(JS))
            if d['n']:
                print(w, st, d['n'], json.dumps(d['ov'][:6], ensure_ascii=True)[:500], flush=True)
        print('done', w, flush=True)
        ctx.close()
    br.close(); srv.shutdown()
