#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
CLIP=r"""()=>{
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  vis.querySelectorAll('*').forEach(el=>{
    if(el.closest('[hidden]')||el.closest('svg')) return;
    const cs=getComputedStyle(el);
    if(!/hidden|clip/.test(cs.overflowX+cs.overflowY)) return;
    const r=el.getBoundingClientRect(); if(r.width<4||r.height<4) return;
    const hclip = el.scrollWidth>el.clientWidth+1, vclip=el.scrollHeight>el.clientHeight+1;
    if(!hclip&&!vclip) return;
    if(el.matches('html,body,main,section,.wrap')) return;
    if(el.className && /scroll|table|rail|chip-row|tabs|swipe|gallery/.test(el.className.toString())) return;
    if(el.scrollWidth>el.clientWidth*1.8||el.scrollHeight>el.clientHeight*1.8) return;
    out.push({cls:(el.className||'').toString().slice(0,36), tag:el.tagName, sw:el.scrollWidth, cw:el.clientWidth, sh:el.scrollHeight, ch:el.clientHeight, t:(el.innerText||'').replace(/\s+/g,' ').slice(0,36)});
  });
  return JSON.stringify(out.slice(0,25));
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            pg.evaluate("(s)=>{ if(location.hash==='#'+s){window.scrollTo(0,0);} else location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(550 if st not in ('live','sites','news','spacearchive') else 950)
            r=json.loads(pg.evaluate(CLIP))
            if r: print(w,st,json.dumps(r,ensure_ascii=False)[:500])
        ctx.close()
    br.close()
