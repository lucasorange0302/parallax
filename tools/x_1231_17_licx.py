import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        if mob: pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
        else: pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
        pg.wait_for_timeout(600)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
        pg.wait_for_timeout(900)
        r = pg.evaluate("""() => {
          const x = document.querySelector('#licOverlay .lic-x').getBoundingClientRect();
          const t = document.querySelector('#licOverlay .lic-title'); const tr = t.getBoundingClientRect();
          const range = document.createRange(); range.selectNodeContents(t);
          const rects = [...range.getClientRects()].map(r => [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]);
          const toc = [...document.querySelectorAll('#licOverlay .lic-toc > button')].map(b => { const q=b.getBoundingClientRect(); return [Math.round(q.width), Math.round(q.height)]; });
          const card = document.querySelector('#licOverlay .lic-card');
          return JSON.stringify({x:[Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)], title:[Math.round(tr.left),Math.round(tr.top),Math.round(tr.right),Math.round(tr.bottom)],
            runs: rects, toc, cardPad: getComputedStyle(card).padding, cardW:[card.clientWidth, card.scrollWidth]});
        }""")
        print(w, h, r)
        if w == 390:
            pg.screenshot(path='/workspace/screenshots/v3231/before_license_top_390.png')
        ctx.close()
    br.close()
