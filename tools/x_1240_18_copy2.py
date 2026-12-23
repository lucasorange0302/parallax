#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG='local'
SRV=None
if ARG=='local': import test_v38 as _T; SRV,BASE=_T.local_server()
else: BASE=ARG
OUT=pathlib.Path('/workspace/screenshots/v3240')
JS=r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  if(!vis) return '[]';
  const out=[]; const seen=new Set();
  for(const el of vis.querySelectorAll('p, small, li, span, div, button, a, summary, label, h3, h4, em, strong, i')){
    if(el.closest('[hidden]')) continue;
    if(el.closest('details:not([open])')) continue;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) continue;
    const r=el.getBoundingClientRect(); if(r.width<4||r.height<4) continue;
    if([...el.children].some(c=>((c.innerText||'').trim().length>0))) continue;
    const t=(el.innerText||'').replace(/\s+/g,' ').trim(); if(t.length<15) continue;
    if(seen.has(t)) continue; seen.add(t);
    out.push({tag:el.tagName, cls:String(el.className||'').slice(0,36), id:el.id||'', len:t.length, t:t});
  }
  out.sort((a,b)=>b.len-a.len);
  return JSON.stringify(out.slice(0,40));
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1600)
    def dump(label, maxn=24):
        r=json.loads(pg.evaluate(JS))
        print('=====',label)
        for x in r[:maxn]:
            print(f"  {x['len']:3d} {x['tag']:6s} .{x['cls']:28s} | {x['t'][:150]}")
    for st, waits in [('plan',1300),('board',1000),('mysky',1200),('spacearchive',1800),('sites',1500),('lab',1200),('mypage',1200),('guide',1000),('glossary',800),('science',800),('learn',1000)]:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(waits)
        dump(st)
        if st=='learn':
            for t in ('curriculum','qna','history','lab'):
                pg.evaluate("(t)=>{ const b=document.querySelector('[data-learn-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
                pg.wait_for_timeout(800); dump('learn:'+t, 14)
        if st=='lab':
            for t in ('exposure','optics','magnitude'):
                pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d=>d.open=true); }", t)
                pg.wait_for_timeout(600); dump('lab:'+t, 14)
        if st=='spacearchive':
            pg.wait_for_timeout(1200); dump('spacearchive2', 12)
    ctx.close(); br.close()
    if SRV: SRV.shutdown()
