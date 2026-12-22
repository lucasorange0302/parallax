#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in ['spacearchive','notices','lab','manual','mypage']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1000)
        r = pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>({src:i.getAttribute('src').slice(0,100), cls:i.className, id:i.id, hidden: !!i.closest('[hidden]'), w:i.getBoundingClientRect().width, h:i.getBoundingClientRect().height})))")
        print(st, r)
    # live section head
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1200)
    r = pg.evaluate("""()=>{ const h=document.querySelector('#live .section-head'); if(!h) return 'null';
      const cs=getComputedStyle(h); const g=h.querySelector('.grad'); const gr=g.getBoundingClientRect(); const hr=h.getBoundingClientRect();
      const rng=document.createRange(); rng.selectNodeContents(g); const rects=[...rng.getClientRects()].map(r=>({l:Math.round(r.left),r:Math.round(r.right),t:Math.round(r.top),b:Math.round(r.bottom)}));
      return JSON.stringify({h:{l:Math.round(hr.left),r:Math.round(hr.right),t:Math.round(hr.top),b:Math.round(hr.bottom)}, ov:cs.overflow, ovx:cs.overflowX, ovy:cs.overflowY, g:{l:Math.round(gr.left),r:Math.round(gr.right),w:Math.round(gr.width)}, rects, h2:h.querySelector('h2').innerText, gcs:{display:getComputedStyle(g).display, clip:getComputedStyle(g).webkitBackgroundClip, bg:getComputedStyle(g).backgroundImage.slice(0,120)}}); }""")
    print('LIVE HEAD', r)
    # tm-play
    pg.evaluate("()=>{ location.hash='#skymap'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    r = pg.evaluate("""()=>{ const e=document.querySelector('.tm-play'); if(!e) return 'null'; const cs=getComputedStyle(e);
      const r=e.getBoundingClientRect();
      return JSON.stringify({t:e.innerText, w:Math.round(r.width), h:Math.round(r.height), color:cs.color, bg:cs.backgroundColor, bgi:cs.backgroundImage.slice(0,140), cls:e.className}); }""")
    print('TM-PLAY', r)
    # lab anchor
    pg.evaluate("()=>{ location.hash='#lab'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    r = pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
      return JSON.stringify([...vis.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect(); return {html:a.outerHTML.slice(0,200), w:Math.round(r.width), h:Math.round(r.height), name:(a.innerText||'').trim().slice(0,30), aria:a.getAttribute('aria-label'), title:a.title};}).filter(x=>x.w<10||!x.name&&!x.aria&&!x.title)); }""")
    print('LAB A', r)
    ctx.close()
    # 1280 live range inputs
    ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#live',viewport=(1280,800),mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1600)
    r = pg.evaluate("""()=>{ const out=[]; for(const id of ['liveAz','liveAlt','liveFov']){ const e=document.getElementById(id); if(!e) continue; const cs=getComputedStyle(e); const r=e.getBoundingClientRect(); out.push({id, w:Math.round(r.width), h:Math.round(r.height), hgt:cs.height, pad:cs.padding, mar:cs.margin, acc:cs.accentColor, app:cs.appearance, parent:e.parentElement.className}); } return JSON.stringify(out); }""")
    print('LIVE RANGE 1280', r)
    pg.evaluate("()=>{ location.hash='#plan'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1000)
    r = pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; return JSON.stringify([...vis.querySelectorAll('input[type=range]')].map(e=>{const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return {id:e.id, cls:e.className, w:Math.round(r.width), h:Math.round(r.height), hgt:cs.height, mar:cs.margin};})); }""")
    print('PLAN RANGE 1280', r)
    ctx.close()
    br.close()
