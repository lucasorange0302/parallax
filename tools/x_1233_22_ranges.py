#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""모든 range 입력의 누름 높이 실측 (390·768·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3233')
JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  if(!vis) return '[]';
  const out=[];
  for(const e of vis.querySelectorAll('input[type=range]')){
    if(e.closest('[hidden]')) continue;
    const cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden') continue;
    const r=e.getBoundingClientRect(); if(r.width<5) continue;
    out.push({id:e.id||'', cls:String(e.className||'').slice(0,26), w:Math.round(r.width), h:Math.round(r.height), mt:cs.marginTop, mb:cs.marginBottom, sec:vis.id});
  }
  return JSON.stringify(out);
}"""
res = {}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        res[str(w)]={}
        # live with controls open (mobile ⚙ 조작 열기 / desktop controls visible)
        pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
        pg.wait_for_timeout(600)
        res[str(w)]['live']=json.loads(pg.evaluate(JS))
        # plan (checklist + log form)
        pg.evaluate("()=>{ location.hash='#plan'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1200)
        # open log form / details
        pg.evaluate("()=>{ document.querySelectorAll('#plan details').forEach(d=>d.open=true); const b=document.getElementById('logFormOpen')||document.querySelector('#plan .log-open'); }")
        pg.wait_for_timeout(400)
        res[str(w)]['plan']=json.loads(pg.evaluate(JS))
        # lab tabs
        pg.evaluate("()=>{ location.hash='#lab'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1200)
        for t in ('exposure','optics','magnitude'):
            pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d=>d.open=true); }", t)
            pg.wait_for_timeout(500)
            res[str(w)]['lab:'+t]=json.loads(pg.evaluate(JS))
        # live time card slider (in live)
        pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1200)
        pg.evaluate("()=>{ const b=document.getElementById('liveTimeBtn'); if(b) b.click(); }")
        pg.wait_for_timeout(500)
        res[str(w)]['livetime']=json.loads(pg.evaluate(JS))
        # skymap time dock slider
        pg.evaluate("()=>{ location.hash='#skymap'; window.scrollTo(0,0); }")
        pg.wait_for_timeout(1200)
        res[str(w)]['skymap']=json.loads(pg.evaluate(JS))
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('ranges_%s.json'%TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for wk,d in res.items():
    print('==',wk)
    for k,v in d.items():
        print('  ',k, json.dumps(v, ensure_ascii=False)[:400])
