#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
SMALL_JS=r"""()=>{
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  vis.querySelectorAll('button,a[href],[role=button],summary,select,input[type=checkbox],input[type=range]').forEach(el=>{
    if(el.closest('[hidden]')) return;
    if(el.matches('a.src-link')||el.matches('a.inline-link')) return;
    if(el.tagName==='A' && !(el.className||'').toString().trim()) return;
    const cls=(el.className||'').toString();
    if(el.closest('svg')||el.tagName==='g') return;
    if(/term|inline-link|cc-sc|lf-tick|skc-day/.test(cls)) return;
    const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden') return;
    let op=1,n=el; while(n&&n!==document.body){op*=+getComputedStyle(n).opacity||1;n=n.parentElement;} if(op<0.05) return;
    if(r.height>=43.5 && r.width>=43.5) return;
    out.push({cls:cls.slice(0,34), id:el.id||'', w:Math.round(r.width), h:Math.round(r.height), t:(el.innerText||el.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim().slice(0,18)});
  });
  return JSON.stringify(out);
}"""
CAT_JS=r"""()=>{ const t=document.querySelector('.cat-tabs,.cat2-tabs,#catTabs'); if(!t) return 'null';
  const ks=[...t.querySelectorAll('button,[role=tab],a')].slice(0,6).map(e=>{ const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    return {t:e.innerText.replace(/\s+/g,' ').slice(0,26), w:Math.round(r.width), h:Math.round(r.height), x:Math.round(r.x), y:Math.round(r.y), fs:cs.fontSize, cls:e.className.slice(0,40)}; });
  const r=t.getBoundingClientRect(); return JSON.stringify({cls:t.className, w:Math.round(r.width), cols:getComputedStyle(t).gridTemplateColumns, items:ks}); }"""
HEAD_JS=r"""()=>{ const sec=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!sec) return '{}';
  const h=sec.querySelector('.section-head, .hero, h1'); if(!h) return '{}';
  const hh=sec.querySelector('h1,h2'); const sub=sec.querySelector('.section-sub,.hero-sub');
  const r=hh?hh.getBoundingClientRect():null;
  return JSON.stringify({h:hh?hh.innerText.replace(/\s+/g,' ').slice(0,40):'', fs:hh?getComputedStyle(hh).fontSize:'', hw:r?Math.round(r.width):0, hh:r?Math.round(r.height):0,
    sub:sub?sub.innerText.replace(/\s+/g,' ').slice(0,70):'', subw:sub?Math.round(sub.getBoundingClientRect().width):0, subh:sub?Math.round(sub.getBoundingClientRect().height):0}); }"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        bag={}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live','sites','news','spacearchive') else 1000)
            if st=='live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(400)
            for x in json.loads(pg.evaluate(SMALL_JS)):
                k=(x['cls'],x['t'][:8])
                if k not in bag: bag[k]=dict(x,st=st)
            if st=='live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(200)
            if st=='catalog':
                print(w,'CAT',pg.evaluate(CAT_JS))
            hd=pg.evaluate(HEAD_JS)
            if hd!='{}': print(w,st,'HEAD',hd[:260])
        print(w,'SMALL TOTAL',len(bag))
        for k,v in list(bag.items())[:80]: print('  ',w,v['st'],v['w'],'x',v['h'],v['cls'],'|',v['t'])
        ctx.close()
    br.close()
