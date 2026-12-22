#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3229')
JS = r"""() => {
 const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
 const out = [];
 for (const el of vis.querySelectorAll('*')) {
   if (el.closest('[hidden]')) continue;
   const cs = getComputedStyle(el);
   if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && cs.overflowX !== 'auto' && cs.overflowX !== 'scroll') {
     const r = el.getBoundingClientRect(); const p = el.parentElement; const pr = p.getBoundingClientRect();
     out.push({tag: el.tagName, cls: String(el.getAttribute('class')||''), sw: el.scrollWidth, cw: el.clientWidth,
       w: Math.round(r.width), h: Math.round(r.height), l: Math.round(r.left), rr: Math.round(r.right),
       pl: Math.round(pr.left), prr: Math.round(pr.right), pcls: String(p.className||p.tagName).slice(0,30), pov: getComputedStyle(p).overflow,
       vb: el.getAttribute('viewBox'), txt: (el.innerText||'').trim().slice(0,24)});
   }
 }
 return out;
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,fn in [(768,1024,False,'desktop.html'),(1280,800,False,'desktop.html'),(390,844,True,'mobile.html')]:
        ctx, pg, errs = T.open_page(br, BASE, fn, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1200)
        for i in range(6):
            pg.evaluate("(i)=>{ const a=document.querySelectorAll('#records .rec-card, #records details, #records summary, #records section'); if(a[i]) a[i].scrollIntoView({block:'center'}); }", i)
            pg.wait_for_timeout(200)
        res = pg.evaluate(JS)
        print('===', w, json.dumps(res, ensure_ascii=False)[:1800])
        pg.evaluate("()=>{ window.scrollTo(0,0); }")
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / f'meas_records_{w}.png'), full_page=False)
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
