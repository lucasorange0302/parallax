#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 6 — 숫자를 품은데 tabular-nums 가 아닌 요소(화면별, 클래스별)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const tx = (t.nodeValue || '').trim(); if (!/\d/.test(tx)) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.closest('.notice-body, .news-body, .bd-body, article p, .science p, .guide p, .learn-body, .q-text, .glossary-body')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (/tnum|tabular/.test(cs.fontVariantNumeric)) continue;
    seen.add(el);
    out.push({cls: (el.className || el.tagName).toString().slice(0, 30), tag: el.tagName, t: tx.slice(0, 22), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10});
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    agg = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'sites', 'news', 'spacearchive') else 1100)
        for x in json.loads(pg.evaluate(JS)):
            k = (x['cls'], x['tag'])
            if k not in agg: agg[k] = {**x, 'n': 0, 'st': [st]}
            agg[k]['n'] += 1
            if st not in agg[k]['st']: agg[k]['st'].append(st)
    ctx.close()
    br.close()
rows = sorted(agg.values(), key=lambda x: -x['n'])
pathlib.Path('/workspace/tools-out/probe6_v3217.json').write_text(json.dumps(rows, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8','replace').decode('utf-8')+'\n')
_p('NON-TABULAR numeric text classes: %d' % len(rows))
for x in rows[:80]:
    _p('  n=%-3d fs=%-5s %-12s %-30s %-22s [%s]' % (x['n'], x['fs'], x['tag'], x['cls'], x['t'], ','.join(x['st'][:3])))
