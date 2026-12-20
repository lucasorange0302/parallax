#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#guide', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1500)
        print(w, pg.evaluate("""() => {
          const e = document.querySelector('.step .inline-link'); const r0=e.getBoundingClientRect(); window.scrollBy(0, r0.top - 300);
          const r2 = e.getBoundingClientRect(); const r = r2; const af = getComputedStyle(e,'::after');
          const hit = [];
          const cx = r.left + r.width/2;
          for (const dy of [-5,-3,-1,0,1,10,20,24,26,28]) {
            const el = document.elementFromPoint(cx, r.top+dy);
            hit.push([dy, el ? (el.tagName + '.' + String(el.className||'').slice(0,18)) : null]);
          }
          return JSON.stringify({rect:[Math.round(r.top),Math.round(r.height)], after:[af.height, af.top, af.transform, af.pointerEvents, af.zIndex], hit});
        }"""))
        ctx.close()
    srv.shutdown(); br.close()
