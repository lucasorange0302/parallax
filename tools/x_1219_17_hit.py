#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 작은 조작·누름 면 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

PROBE = r"""() => {
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('button, a[href], [role=button], summary, label, input, select, [tabindex]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.height >= 30 && r.width >= 24) return;
    out.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 40), type: e.type || '',
      w: +r.width.toFixed(1), h: +r.height.toFixed(1), pad: cs.padding, fs: cs.fontSize, ml: cs.marginLeft,
      t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 30),
      label: e.closest('label') ? (e.closest('label').className || '').toString().slice(0, 30) : ''});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, sts in [(390, 844, True, ['calendar', 'catalog', 'sites', 'plan', 'learn', 'guide']),
                            (1280, 800, False, ['calendar', 'catalog', 'sites', 'plan', 'learn', 'glossary', 'mysky', 'live', 'lab', 'today', 'guide'])]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in sts:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            rows = json.loads(pg.evaluate(PROBE))
            print('===', w, st, len(rows))
            for r in rows:
                print('  ', json.dumps(r, ensure_ascii=False))
        ctx.close()
    br.close()
