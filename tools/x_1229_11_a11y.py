#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'a'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3229')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
JS = r"""() => {
 const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
 if (!vis) return '[]';
 const out = [];
 const good = el => {
   const al = el.getAttribute('aria-label'); if (al && al.trim()) return true;
   const lb = el.getAttribute('aria-labelledby'); if (lb) { const t = lb.split(/\s+/).map(i => (document.getElementById(i)||{}).innerText || '').join(' ').trim(); if (t) return true; }
   const txt = (el.innerText || '').trim(); if (txt) return true;
   const img = el.querySelector('img[alt]'); if (img && img.getAttribute('alt').trim()) return true;
   const svg = el.querySelector('svg[aria-label], svg title'); if (svg) return true;
   if (el.getAttribute('title') && el.getAttribute('title').trim()) return true;
   return false;
 };
 for (const el of vis.querySelectorAll('button, a[href], [role="button"], input:not([type="hidden"]), select, textarea, summary, [tabindex]')) {
   if (el.closest('[hidden]')) continue;
   const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
   const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
   if (el.type === 'hidden') continue;
   if (!good(el)) out.push({tag: el.tagName, cls: String(el.className || '').slice(0,34), id: el.id, type: el.type || '', role: el.getAttribute('role') || '', w: Math.round(r.width), h: Math.round(r.height)});
 }
 // inputs without associated label/aria
 const noLbl = [];
 for (const el of vis.querySelectorAll('input:not([type="hidden"]), select, textarea')) {
   if (el.closest('[hidden]')) continue;
   const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
   const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
   const al = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby');
   const lab = el.closest('label') || (el.id && document.querySelector('label[for="'+el.id+'"]'));
   if (!al && !lab && !el.getAttribute('title')) noLbl.push({tag: el.tagName, id: el.id, type: el.type, cls: String(el.className||'').slice(0,24)});
 }
 return JSON.stringify({nameless: out.slice(0, 14), noLbl: noLbl.slice(0, 10), n: out.length});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res = {}
    for w,h,mob,fn in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, fn, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn','records') else 900)
            r = json.loads(pg.evaluate(JS))
            if r['n'] or r['noLbl']: res[f'{w}:{st}'] = r
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / f'a11y_{TAG}.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for k,v in res.items(): print('==',k,'nameless',v['n'], json.dumps(v['nameless'],ensure_ascii=False)[:600], 'noLbl', json.dumps(v['noLbl'],ensure_ascii=False)[:200])
print('total states with issues', len(res))
