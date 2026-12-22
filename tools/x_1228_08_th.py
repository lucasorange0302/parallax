#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const out = [];
  for (const th of document.querySelectorAll('section[data-view] th')) {
    if (th.scrollWidth > th.clientWidth + 1 && th.clientWidth > 0) {
      const cs = getComputedStyle(th); const r = th.getBoundingClientRect();
      out.push({t: (th.innerText||'').trim().slice(0,30), html: th.outerHTML.slice(0,240), sw: th.scrollWidth, cw: th.clientWidth, o: cs.overflow, ws: cs.whiteSpace, w: Math.round(r.width), pad: cs.padding, fs: cs.fontSize});
    }
  }
  return JSON.stringify(out.slice(0,8));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(768,1024),(1280,800)]:
        ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'desktop.html', '#today', viewport=(w,h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        print(w, pg.evaluate(JS))
        ctx.close()
    br.close()
