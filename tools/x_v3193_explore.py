#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 디자인·UI 실측 탐색: 같은 부품의 반지름·여백·글자 크기·터치 크기·전환."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

SMALL = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '{}';
  const out = [];
  vis.querySelectorAll('button, a, [role=button], select, input, summary').forEach(e => {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (r.bottom < 0 || r.top > 5000) return;
    const h = Math.round(r.height), w = Math.round(r.width);
    if (h < 44 || w < 44) {
      const name = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || e.getAttribute('placeholder') || '').replace(/\s+/g, ' ').trim().slice(0, 36);
      if (name) out.push({t: name, w, h, c: (e.className || '').toString().split(' ')[0], tag: e.tagName.toLowerCase()});
    }
  });
  return JSON.stringify(out);
}"""

EYEBROW = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '{}';
  const ebs = [...vis.querySelectorAll('.eyebrow, .hub-head .eyebrow, h2.sec-title')].filter(e => e.getBoundingClientRect().height > 0).slice(0, 4);
  return JSON.stringify(ebs.map(e => { const cs = getComputedStyle(e);
    return {t: e.innerText.replace(/\s+/g, ' ').trim().slice(0, 30), fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, lh: cs.lineHeight, mt: cs.marginTop, mb: cs.marginBottom, cls: e.className}; }));
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for mob, w, h, path in [(True, 390, 844, 'mobile.html'), (False, 1280, 800, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650)
            sm = json.loads(pg.evaluate(SMALL))
            eb = json.loads(pg.evaluate(EYEBROW))
            if sm:
                print('== %d %s small(%d): %s' % (w, st, len(sm), json.dumps(sm[:6], ensure_ascii=True)[:500]), flush=True)
            if eb and w == 390:
                print('   eb', json.dumps(eb, ensure_ascii=True)[:300], flush=True)
        ctx.close()
    br.close()
    srv.shutdown()
