#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1500)
    print(pg.evaluate("""() => {
      const e = document.querySelector('.step .inline-link'); const r = e.getBoundingClientRect();
      const af = getComputedStyle(e, '::after');
      const out = {rect:[r.left,r.top,r.width,r.height], after:{content:af.content, pos:af.position, h:af.height, w:af.width, top:af.top, transform:af.transform, display:af.display, pointer:af.pointerEvents, z:af.zIndex}, hits:[]};
      const cx = r.left + r.width/2;
      for (const dy of [-8,-4,-2,-1,0,1,2,10,20,23,25]) {
        const el = document.elementFromPoint(cx, r.top + dy);
        out.hits.push([dy, el ? (el.tagName + (el.id?('#'+el.id):'') + '.' + String(el.className||'').slice(0,20)) : null]);
      }
      // ancestors overflow
      out.anc = []; let n = e.parentElement;
      while (n && n !== document.body) { const cs = getComputedStyle(n); if (cs.overflow !== 'visible' || cs.overflowX !== 'visible' || cs.overflowY !== 'visible') out.anc.push([n.tagName+'.'+String(n.className).slice(0,20), cs.overflow, cs.overflowX, cs.overflowY]); n = n.parentElement; }
      return JSON.stringify(out);
    }"""))
    ctx.close(); srv.shutdown(); br.close()
