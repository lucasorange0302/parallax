#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 목록 줄 높이가 얼마나 들쭉날쭉한지(같은 목록 안 분포)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

CASES = [
    ('notices', '#ntList .nt-card'),
    ('sites', '.krl-item'),
    ('catalog', '.obj-card'),
    ('calendar', '#skcGrid .skc-day'),
    ('glossary', '#glossary summary'),
    ('records', '.rec-card, .rec-row, .rc-card'),
    ('learn', '.learn-unit-head'),
    ('board', '.bd-post'),
    ('mysky', '.ph-card, .ms-card'),
    ('plan', '.dd-card'),
]

JS = r"""sel => {
  const els = [...document.querySelectorAll(sel)].filter(e => e.getBoundingClientRect().width > 10);
  const hs = els.map(e => Math.round(e.getBoundingClientRect().height * 10) / 10);
  const cnt = {};
  hs.forEach(h => cnt[h] = (cnt[h] || 0) + 1);
  const tops = els.slice(0, 8).map(e => {
    const r = e.getBoundingClientRect();
    return {h: Math.round(r.height), w: Math.round(r.width), t: (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30)};
  });
  return JSON.stringify({n: els.length, dist: cnt, tops});
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 900, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        print('####', w)
        for st, sel in CASES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1400)
            d = json.loads(pg.evaluate(JS, sel))
            print('%-10s n=%-4d %s' % (st, d['n'], sorted(d['dist'].items(), key=lambda x: -x[1])[:6]))
            for t in d['tops'][:4]:
                print('        ', t['h'], t['w'], '|', t['t'])
        ctx.close()
    br.close()
