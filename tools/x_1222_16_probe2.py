#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#catalog',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }")
        pg.wait_for_timeout(800)
        cd=json.loads(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,4).map(c=>{ const m=c.querySelector('.obj-meta'); const r=m.getBoundingClientRect();
          return {n:(c.querySelector('.obj-name')||{}).innerText, h:Math.round(c.getBoundingClientRect().height), mh:Math.round(r.height), meta:(m.innerText||'').replace(/\\s+/g,' '), cols:getComputedStyle(document.getElementById('catalogGrid')).gridTemplateColumns}; }))"""))
        print(w, 'cards', json.dumps(cd[0],ensure_ascii=False)[:300], [x.get('h') for x in cd])
        pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
        pg.wait_for_timeout(900)
        md=json.loads(pg.evaluate("""()=>{ const mb=document.getElementById('modalBody'); const ms=mb.querySelector('.md-stats');
          const stats=[...mb.querySelectorAll('.md-stat')].map(e=>{ const v=e.querySelector('strong'); const cs=getComputedStyle(v); return {h:Math.round(e.getBoundingClientRect().height*10)/10, w:Math.round(e.getBoundingClientRect().width), lines:Math.round(v.getBoundingClientRect().height/parseFloat(cs.lineHeight))}; });
          return JSON.stringify({cls:ms.className, cols:getComputedStyle(ms).gridTemplateColumns, hs:stats.map(s=>s.h), ws:stats.map(s=>s.w), lines:stats.map(s=>s.lines), over:Math.max(0,document.documentElement.scrollWidth-innerWidth)}); }"""))
        print(w, 'modal', md['cls'], 'cols', md['cols'], 'hs', md['hs'], 'lines', md['lines'], 'over', md['over'])
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        ctx.close()
    br.close()
