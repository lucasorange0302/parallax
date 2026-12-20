#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 레드라이트 모드에서 붉지 않은 글자·배경 색 전수."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [ +m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4] ] : null; };
  const rows = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t;
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el);
    const c = parse(cs.color); if (!c || c[3] < 0.05) continue;
    // 붉지 않다 = 초록·파랑이 빨강보다 크거나, 채도가 높고 색상이 붉은 쪽(±35°) 밖
    const [R, G, B] = c; const mx = Math.max(R, G, B), mn = Math.min(R, G, B);
    const sat = mx === 0 ? 0 : (mx - mn) / mx;
    const nonRed = (G > R + 8) || (B > R + 8) || (sat > 0.35 && G > R * 0.75 && B > R * 0.75 && !(R >= G && R >= B));
    if (nonRed) rows.push({c: cs.color, cls: (el.className || el.tagName).toString().slice(0, 30), t: txt.slice(0, 22)});
  }
  // svg shapes with non-red fills/strokes visible
  vis.querySelectorAll('svg *').forEach(e => {
    if (e.closest('[hidden]')) return;
    const cs = getComputedStyle(e);
    ['fill', 'stroke'].forEach(k => {
      const c = parse(cs[k]); if (!c || c[3] < 0.15) return;
      const [R, G, B] = c; const mx = Math.max(R, G, B), mn = Math.min(R, G, B); const sat = mx === 0 ? 0 : (mx - mn) / mx;
      if ((G > R + 20) || (B > R + 20)) rows.push({c: cs[k], cls: 'svg.' + (e.getAttribute('class') || e.tagName).slice(0, 24) + ' ' + k, t: ''});
    });
  });
  return JSON.stringify(rows);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    print('red', pg.evaluate("() => document.body.classList.contains('red')"))
    agg = {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
        for r in json.loads(pg.evaluate(JS)):
            k = (r['cls'], r['c'], r['t'][:14])
            if k not in agg: agg[k] = {**r, 'st': [st]}
            elif st not in agg[k]['st']: agg[k]['st'].append(st)
    print('non-red kinds', len(agg))
    for r in sorted(agg.values(), key=lambda x: -len(x['st']))[:80]:
        print('  ', r['c'], '.%s' % r['cls'], ','.join(r['st'][:3]), r['t'])
    ctx.close(); br.close()
