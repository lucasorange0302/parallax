#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
OUT='/workspace/screenshots/evening1209'
pathlib.Path(OUT).mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=UA, service_workers='block', device_scale_factor=1)
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');}catch(e){}")
    pg = ctx.new_page()
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.on('console', lambda m: errs.append(m.text[:200]) if m.type=='error' and 'Failed to load resource' not in m.text and 'net::ERR' not in m.text else None)
    pg.goto(BASE+'/mobile.html#today', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{['bwSplash','bwWelcome'].forEach(id=>{const e=document.getElementById(id);if(e)e.remove()});document.querySelectorAll('.bww-back').forEach(e=>e.remove());const n=document.getElementById('navNudge');if(n)n.remove();const c=document.getElementById('cookieFloat');if(c)c.style.display='none';}")
    pg.wait_for_timeout(800)
    print('TODAY:\n', pg.inner_text('#today')[:1800])
    pg.screenshot(path=OUT+'/today-390.png', full_page=False)
    # share card
    for sel in ['#todayShare','[data-share]','#btnShare']:
        try:
            if pg.query_selector(sel): pg.click(sel); break
        except Exception: pass
    pg.wait_for_timeout(900)
    print('\nSHARE modal text:\n', pg.inner_text('body')[-1200:])
    pg.screenshot(path=OUT+'/share-390.png')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    pg.goto(BASE+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{['bwSplash','bwWelcome'].forEach(id=>{const e=document.getElementById(id);if(e)e.remove()});document.querySelectorAll('.bww-back').forEach(e=>e.remove());const c=document.getElementById('cookieFloat');if(c)c.style.display='none';}")
    pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT+'/live-390.png')
    print('\nLIVE text:\n', pg.inner_text('#live')[:900])
    print('\nerrors', errs[:5])
    br.close()
