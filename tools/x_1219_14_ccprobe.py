#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
WX_FIX = open('/dev/null').read()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        try:
            pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
        except Exception as e: print(w, 'no chart', str(e)[:80])
        d = json.loads(pg.evaluate("""() => {
          const g = document.querySelector('.cc-scores'); if (!g) return JSON.stringify(null);
          const gr = g.getBoundingClientRect(); const cs = getComputedStyle(g);
          const cols = [...g.children].slice(0,3).map(e => { const r=e.getBoundingClientRect(); return {w:+r.width.toFixed(2), h:+r.height.toFixed(2)}; });
          const cg = document.querySelector('.cc-cols'); const cgr = cg ? cg.getBoundingClientRect() : null;
          let p = g.parentElement, pw = [];
          for (let i=0;i<6 && p;i++){ const s=getComputedStyle(p); pw.push([p.className.slice(0,26), Math.round(p.getBoundingClientRect().width), s.paddingLeft, s.paddingRight]); p=p.parentElement; }
          return JSON.stringify({g: {w:+gr.width.toFixed(2), gap: cs.gap, cols}, cg: cgr ? +cgr.width.toFixed(2) : null, parents: pw, doc: document.documentElement.clientWidth});
        }"""))
        print(w, json.dumps(d, ensure_ascii=False))
        ctx.close()
    srv.shutdown(); br.close()
