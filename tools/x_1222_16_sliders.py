#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT=pathlib.Path('/workspace/screenshots/v3222')
JS=r"""()=>{ return JSON.stringify([...document.querySelectorAll('input[type=range]')].map(r=>{ const b=r.getBoundingClientRect(); const cs=getComputedStyle(r); const vis=!!(b.width&&b.height)&&!r.closest('[hidden]')&&cs.visibility!=='hidden'; return {id:r.id||r.className, w:Math.round(b.width), h:Math.round(b.height), vis, mt:cs.marginTop, mb:cs.marginBottom, y:Math.round(b.y)}; }).filter(x=>x.vis)); }"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,'https://parallax-kr.vercel.app','mobile.html' if mob else 'desktop.html','#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        print(w,'live visible ranges', pg.evaluate(JS))
        # open controls
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
        pg.evaluate("()=>{ const r=document.querySelector('#liveAz'); if(r) r.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        print(w,'live after tools', pg.evaluate(JS))
        pg.screenshot(path=str(OUT/f'before_live_controls_{w}.png'))
        ctx.close()
    br.close()
