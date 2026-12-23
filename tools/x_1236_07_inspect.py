#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3236'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # lab unnamed anchor
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#lab', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1800)
        r = pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#lab a')].map(a=>{const r=a.getBoundingClientRect(); const cs=getComputedStyle(a); return {html:a.outerHTML.slice(0,220), w:Math.round(r.width), h:Math.round(r.height), t:Math.round(r.top), l:Math.round(r.left), disp:cs.display, vis:cs.visibility, op:cs.opacity, name:(a.getAttribute('aria-label')||a.innerText||a.title||'').slice(0,40)};}))""")
        print('LAB', w, r[:1500])
        ctx.close()
    # live 390 screenshot
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=str(OUT/'before_live_390.png'))
    # measure gradient clip in live
    r = pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#live .section-head .grad')].map(e=>{const r=e.getBoundingClientRect(); return {html:e.outerHTML.slice(0,200), r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)], sw:e.scrollWidth, cw:e.clientWidth};}))""")
    print('LIVE GRAD', r)
    ctx.close()
    br.close()
