#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 — 390/360에서 10.5px 미만 글자 요소를 셀렉터·클래스와 함께 나열."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 10.5) { seen.add(el);
      out.push({fs: Math.round(fs * 100) / 100, tag: el.tagName, id: el.id, cls: (el.className || '').toString().slice(0, 40),
                par: el.parentElement ? (el.parentElement.tagName + '.' + (el.parentElement.className || '').toString().slice(0, 30)) : '', t: t.slice(0, 22)}); }
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    for W, H in [(390, 844), (360, 800)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(W, H), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
            for x in json.loads(pg.evaluate(JS)):
                k = (x['tag'], x['cls'], x['id'], x['par'], x['fs'])
                if k not in agg: agg[k] = {**x, 'st': st, 'count': 1}
                else: agg[k]['count'] += 1
        print('\n== %d px — <10.5px kinds %d ==' % (W, len(agg)))
        for v in sorted(agg.values(), key=lambda x: x['fs']):
            print('   %.2fpx %s#%s.%s (parent %s) [%s] x%d %r' % (v['fs'], v['tag'], v['id'], v['cls'], v['par'], v['st'], v['count'], v['t']))
        ctx.close()
    if srv: srv.shutdown()
    br.close()
