#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#catalog', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1500)
        def probe(sel_box, sel_inp):
            return json.loads(pg.evaluate("""([b,i]) => {
              const box=document.querySelector(b), inp=document.querySelector(i); if(!box||!inp) return 'null';
              const br=box.getBoundingClientRect(), ir=inp.getBoundingClientRect();
              const cx=(br.left+br.right)/2; const yTop=br.top+4;
              const at=document.elementFromPoint(cx, yTop);
              inp.blur();
              const ev=document.elementFromPoint(cx, yTop); const focusBefore=document.activeElement===inp;
              if(ev) ev.dispatchEvent(new MouseEvent('click',{bubbles:true}));
              return JSON.stringify({box:[Math.round(br.width),Math.round(br.height)], inp:[Math.round(ir.width),Math.round(ir.height)], hitTop: at? (at.id||at.className||at.tagName):null, focusedAfterSynthetic: document.activeElement===inp});
            }""", [sel_box, sel_inp]))
        print(w, 'catalog', probe('.search-box', '#searchInput'))
        # real click at top of search box via playwright mouse
        bb = json.loads(pg.evaluate("() => { const r=document.querySelector('.search-box').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+4}); }"))
        pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
        print(w, ' after real click top of search-box focused?', pg.evaluate("() => document.activeElement && document.activeElement.id"))
        pg.evaluate("location.hash='#glossary'"); pg.wait_for_timeout(600)
        print(w, 'glossary', probe('.search-box.search-sm', '#glossSearch'))
        pg.evaluate("location.hash='#mysky'"); pg.wait_for_timeout(800)
        print(w, 'mysky', probe('.ms-search', '#msSearch'))
        ctx.close()
    srv.shutdown(); br.close()
