import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
Q = r"""()=>{
 const q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();
   return {x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),b:Math.round(r.bottom),r:Math.round(r.right)};};
 const kids=[...document.querySelectorAll('.live-zoom > *, .live-top > *, .live-chips > *')].map(e=>{const r=e.getBoundingClientRect();
   return [(e.id||e.className||e.tagName).slice(0,24),Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)].join(':');});
 return {vw:innerWidth,vh:innerHeight,zoom:q('.live-zoom'),quick:q('.live-quick'),top:q('.live-top'),chips:q('.live-chips'),
   card:q('#liveCenterCard'),tab:q('#tabBar'),kids:kids,ms:getComputedStyle(document.body).getPropertyValue('--sat-top')};
}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h) in [(390, 844), (844, 390), (932, 430), (667, 375), (740, 360)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(w, h), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        print(w, h, json.dumps(pg.evaluate(Q), ensure_ascii=False))
        pg.screenshot(path='/workspace/screenshots/v3158probe/mob_%dx%d_live.png' % (w, h))
        ctx.close()
    br.close()
