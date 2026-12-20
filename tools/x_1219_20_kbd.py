#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 키보드로 닿지 않는 포인터 조작(cur) · role=button 인데 키 없는 것."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'lab', 'manual', 'mypage']

J = r"""() => {
  const out = []; const seen = new Set();
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('*').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (cs.cursor !== 'pointer') return;
    if (e.matches('button, a[href], input, select, textarea, summary, label, [role=button], [tabindex]')) return;
    // skip if an ancestor is interactive
    if (e.closest('button, a[href], label, summary, [role=button], [tabindex]')) return;
    const key = (e.className || e.tagName).toString().slice(0, 34) + '|' + (e.innerText || '').trim().slice(0, 18);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 34), t: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 24)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        print('#####', w)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
            rows = json.loads(pg.evaluate(J))
            if rows:
                print('===', st, len(rows))
                for r in rows[:10]: print('   ', json.dumps(r, ensure_ascii=False))
        ctx.close()
    br.close()
