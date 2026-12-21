#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650)
            d=json.loads(pg.evaluate("""()=>{
              const sec=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden);
              if(!sec) return JSON.stringify({});
              const small=[...sec.querySelectorAll('button,a,summary,input,select,textarea,[role=button],[tabindex]')].filter(e=>{
                const r=e.getBoundingClientRect(); if(r.width<1||r.height<1) return false;
                const cs=getComputedStyle(e); if(cs.visibility==='hidden'||cs.display==='none') return false;
                if(e.closest('[hidden]')) return false; return true; }).map(e=>{ const r=e.getBoundingClientRect(); return {t:(e.innerText||e.getAttribute('aria-label')||'').replace(/\\s+/g,' ').slice(0,30), w:Math.round(r.width), h:Math.round(r.height), cls:e.className.toString().slice(0,30)}; }).filter(x=>x.h<44||x.w<44);
              const tiny=[...sec.querySelectorAll('*')].filter(e=>{ const r=e.getBoundingClientRect(); if(!r.width||!r.height) return false; const fs=parseFloat(getComputedStyle(e).fontSize); return fs>0 && fs<11 && e.children.length===0 && (e.innerText||'').trim(); }).map(e=>({fs:getComputedStyle(e).fontSize, t:e.innerText.trim().slice(0,20), cls:e.className.toString().slice(0,30)}));
              return JSON.stringify({id:sec.id, small:small.slice(0,20), tiny:tiny.slice(0,10)});
            }"""))
            if d.get('small') or d.get('tiny'):
                print(w, st, 'SMALL', json.dumps(d.get('small',[]),ensure_ascii=False)[:700])
                print(w, st, 'TINY', json.dumps(d.get('tiny',[]),ensure_ascii=False)[:300])
        ctx.close()
    br.close()
