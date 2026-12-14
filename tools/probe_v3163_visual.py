#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 시각 결함 후보 측정: 데코 달 겹침 · 잘린 카드 · 넘친 글자 · 글자 크기 분포"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = (sys.argv[2].split(',') if len(sys.argv) > 2 else
          ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
           'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
           'lab', 'manual', 'mypage'])
W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280

PROBE = r"""() => {
  const out = {glow: [], cut: [], clip: [], sizes: {}, radii: {}, shadows: {}};
  const de = document.documentElement;
  const glow = document.querySelector('.hero-glow');
  function inter(a, b) {
    const x = Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left));
    const y = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
    return Math.round(x * y);
  }
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (glow && view) {
    const g = glow.getBoundingClientRect();
    out.glow.push({rect: [Math.round(g.left), Math.round(g.top), Math.round(g.width), Math.round(g.height)],
                   pe: getComputedStyle(glow).pointerEvents});
    let hits = 0;
    view.querySelectorAll('button, a, input, select, .chip, .card').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width < 4) return;
      const a = inter(g, r);
      if (a > 400) { hits++; if (out.glow.length < 14) out.glow.push({o: a, t: (el.textContent || el.className || '').toString().trim().slice(0, 30)}); }
    });
    out.glow.push({hits: hits});
  }
  view && view.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width < 10 || r.height < 6) return;
    if ((cs.overflowY === 'auto' || cs.overflowY === 'scroll') && el.scrollHeight > el.clientHeight + 2) {
      out.cut.push({cls: (el.className || '').toString().slice(0, 44), h: Math.round(r.height),
                    sh: el.scrollHeight, id: el.id});
    }
    if (cs.overflow === 'hidden' && el.scrollHeight > el.clientHeight + 2 && el.childElementCount < 3 &&
        (el.textContent || '').trim().length > 3) {
      out.clip.push({cls: (el.className || '').toString().slice(0, 40), t: (el.textContent || '').trim().slice(0, 30),
                     h: Math.round(r.height), sh: el.scrollHeight});
    }
    if ((el.textContent || '').trim().length > 2 && (!el.children.length || el.childElementCount === 0)) {
      const fs = Math.round(parseFloat(cs.fontSize) * 100) / 100;
      if (fs < 30) out.sizes[fs] = (out.sizes[fs] || 0) + 1;
    }
    if (cs.borderTopLeftRadius && cs.borderTopLeftRadius !== '0px' && r.width > 60 && r.height > 30) {
      out.radii[cs.borderTopLeftRadius] = (out.radii[cs.borderTopLeftRadius] || 0) + 1;
    }
  });
  return out;
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1500 if v in ('live', 'skymap', 'sites', 'spacearchive') else 800)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            d = pg.evaluate(PROBE)
            print('==', v, W)
            print('  glow', json.dumps(d['glow'][:8], ensure_ascii=False))
            for it in d['cut'][:6]:
                print('  cut', json.dumps(it, ensure_ascii=False))
            for it in d['clip'][:4]:
                print('  clip', json.dumps(it, ensure_ascii=False))
            top = sorted(d['sizes'].items(), key=lambda kv: -kv[1])[:10]
            print('  sizes', json.dumps(top, ensure_ascii=False))
            print('  radii', json.dumps(sorted(d['radii'].items(), key=lambda kv: -kv[1])[:6], ensure_ascii=False))
        if errs:
            print('ERR', errs[:2])
        br.close()
finally:
    if srv:
        srv.shutdown()
