#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS=r"""()=>{ const out=[]; const sel='.cat-tabs,.hub-tabs-in,.learn-tabs,.lab-tabs,.tier-tabs,.more-core,.quick-actions,.main-nav,.site-regions,.chip-row';
  document.querySelectorAll(sel).forEach(el=>{ const r=el.getBoundingClientRect(); if(r.width<1||r.height<1) return; if(el.closest('[hidden]')) return;
    if(el.scrollWidth>el.clientWidth+1){ out.push({cls:el.className.slice(0,40), id:el.id, sw:el.scrollWidth, cw:el.clientWidth, ox:getComputedStyle(el).overflowX, w:Math.round(r.width), vis: !!el.offsetParent}); } });
  return JSON.stringify(out); }"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        seen={}
        for st in ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(500)
            for x in json.loads(pg.evaluate(JS)):
                k=(x['cls'],x['id'],x['sw'],x['cw'])
                if k not in seen: seen[k]=dict(x,st=st)
        print('==',w)
        for k,v in seen.items(): print('  ',v['st'],v['sw'],'/',v['cw'],v['ox'],v['cls'],v['id'])
        if w in (768,1024):
            pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
            print('  CAT-TABS', pg.evaluate("""()=>{const t=document.querySelector('.cat-tabs'); const r=t.getBoundingClientRect(); return JSON.stringify({w:Math.round(r.width), x:Math.round(r.x), sw:t.scrollWidth, cw:t.clientWidth, ox:getComputedStyle(t).overflowX, fw:getComputedStyle(t).flexWrap, items:[...t.children].map(e=>{const b=e.getBoundingClientRect(); return {t:e.innerText.replace(/\\s+/g,' ').slice(0,20), x:Math.round(b.x), w:Math.round(b.width), fs:getComputedStyle(e).fontSize, pad:getComputedStyle(e).padding, ws:getComputedStyle(e).whiteSpace};})}); }"""))
        ctx.close()
    br.close()
