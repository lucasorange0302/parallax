import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
Q = r"""()=>{
 const q=s=>{const e=document.querySelector(s);if(!e)return null;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();
   return {x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),b:Math.round(r.bottom),r:Math.round(r.right),pos:cs.position,ov:cs.overflow};};
 const chips=[...document.querySelectorAll('.live-hud > *')].slice(0,8).map(e=>{const r=e.getBoundingClientRect();
   return [ (e.className||'').slice(0,18), Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)].join(':');});
 return {vw:innerWidth,vh:innerHeight,
   hud:q('.live-hud'), zoom:q('.live-zoom'), quick:q('.live-quick'), card:q('#liveCenterCard'),
   chips:chips, tab:q('#tabBar'), doc:document.documentElement.scrollHeight};
}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h) in [(390, 844), (844, 390), (932, 430), (1024, 600), (1180, 820), (1280, 800)]:
        mob = w < 700
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        print(w, h, page, json.dumps(pg.evaluate(Q), ensure_ascii=False))
        ctx.close()
    br.close()
