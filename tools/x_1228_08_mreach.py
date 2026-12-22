import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    r = pg.evaluate("""() => { const out=[];
      for (const b of document.querySelectorAll('.live-zoom .live-zbtn')) { const r=b.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2; const e=document.elementFromPoint(cx,cy);
        out.push({id:b.id||b.getAttribute('aria-label'), rect:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)], at: e? (e.id||e.className||e.tagName)+'' : null, atCls: e? String(e.className):null}); }
      const q=document.querySelector('.live-quick').getBoundingClientRect(); const z=document.querySelector('.live-zoom').getBoundingClientRect();
      return JSON.stringify({btns: out, quick:[Math.round(q.left),Math.round(q.top),Math.round(q.right),Math.round(q.bottom)], zoom:[Math.round(z.left),Math.round(z.top),Math.round(z.right),Math.round(z.bottom)]}); }""")
    print(r)
    ctx.close(); br.close(); SRV.shutdown()
