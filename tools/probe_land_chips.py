import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
Q = r"""()=>{
 const out=[];
 document.querySelectorAll('.live-stage *').forEach(e=>{
   const r=e.getBoundingClientRect();
   if(r.width<4||r.height<4) return;
   if(r.top>90) return;
   if(r.right<innerWidth-260) return;
   const t=(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,20);
   out.push([(e.id||e.className||e.tagName).toString().slice(0,28), Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height), t]);
 });
 return out.slice(0,25);
}"""
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h) in [(844, 390), (932, 430)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(w, h), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        print(w, h)
        for row in pg.evaluate(Q):
            print('   ', row)
        ctx.close()
    br.close()
