#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 제목 위계·글자 크기·줄 길이 목록(390·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

HEAD = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('h1, h2, h3, h4, h5, [role=heading], .grad, .sec-title, .sec-head').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10,
      fw: cs.fontWeight, lh: cs.lineHeight, mt: cs.marginTop, mb: cs.marginBottom,
      t: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 40)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
            rows = json.loads(pg.evaluate(HEAD))
            print('=== %d %s (%d)' % (w, st, len(rows)))
            for r in rows[:28]:
                print('   %s.%s %spx w%s | %s' % (r['tag'], r['cls'], r['fs'], r['fw'], r['t']))
        ctx.close()
    br.close()
