#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 탐색 — 「라이브뷰」가 화면 어디에 보이는지(390/360) 전수."""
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
  if (!vis) return JSON.stringify([]);
  const out = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t || t.indexOf('라이브뷰') < 0) continue;
    let el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('script') || el.closest('style')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    seen.add(el);
    out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), t: t.slice(0, 60),
      w: Math.round(r.width*10)/10, h: Math.round(r.height*10)/10, fs: getComputedStyle(el).fontSize});
  }
  // attributes too
  vis.querySelectorAll('[title],[aria-label],[placeholder]').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
    for (const a of ['title','aria-label','placeholder']) {
      const v = el.getAttribute(a) || ''; if (v.indexOf('라이브뷰') < 0) continue;
      out.push({tag: 'ATTR:' + el.tagName, cls: (el.className || '').toString().slice(0, 40), attr: a, t: v.slice(0, 80)});
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    for w,h,mob in [(390,844,True)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w,h), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news') else 1200)
            rows = json.loads(pg.evaluate(JS))
            if not rows: continue
            agg = {}
            for x in rows:
                k = (x['tag'], x['cls'], x.get('attr',''), x['t'][:40])
                agg.setdefault(k, {**x, 'n': 0}); agg[k]['n'] += 1
            print('\n==', st, len(rows))
            for v in agg.values():
                print('  ', v['n'], v['tag'], '.' + v['cls'], v.get('attr',''), v.get('w'), 'x', v.get('h'), v.get('fs',''), repr(v['t']))
        ctx.close()
    if srv: srv.shutdown()
    br.close()
