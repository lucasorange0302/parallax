#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 UI 탐색 — 390 작은 글자·작은 조작 영역 전수."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({tiny: [], taps: []});
  const tiny = [], taps = [];
  const seen = new Set();
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walk.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen.add(el);
    const fs = parseFloat(cs.fontSize);
    if (fs < 11) tiny.push({fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 26)});
  }
  vis.querySelectorAll('button, a[href], [role=button], summary, select, input, textarea').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (r.height < 32 || r.width < 32) {
      const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').replace(/\s+/g, ' ').trim().slice(0, 22);
      taps.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, t, id: el.id, ty: el.type || ''});
    }
  });
  return JSON.stringify({tiny, taps});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    agg_t, agg_s = {}, {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        d = json.loads(pg.evaluate(PROBE))
        for x in d['tiny']: agg_t.setdefault((x['cls'], x['t'], x['fs']), {**x, 'st': st})
        for x in d['taps']: agg_s.setdefault((x['tag'], x['cls'], x['t'], x['w'], x['h'], x['ty']), {**x, 'st': st})
    print('== tiny(<11px) %d kinds ==' % len(agg_t))
    for v in sorted(agg_t.values(), key=lambda x: (x['st'], x['fs'])):
        print('   [%s] %.1fpx .%s %r' % (v['st'], v['fs'], v['cls'], v['t']))
    print('== taps(<32px) %d kinds ==' % len(agg_s))
    for v in sorted(agg_s.values(), key=lambda x: (x['st'], x['cls'])):
        print('   [%s] %s.%s %sx%s %r (type=%s)' % (v['st'], v['tag'], v['cls'], v['w'], v['h'], v['t'], v['ty']))
    ctx.close()
    if srv: srv.shutdown()
    br.close()
