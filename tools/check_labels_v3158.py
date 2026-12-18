import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

Q = r"""()=>{
  const g = LiveSky.labelGuard();
  const b = g.boxes, out = [];
  for (let i=0;i<b.length;i++) for (let j=i+1;j<b.length;j++) {
    const ix = Math.min(b[i].x+b[i].w, b[j].x+b[j].w) - Math.max(b[i].x, b[j].x);
    const iy = Math.min(b[i].y+b[i].h, b[j].y+b[j].h) - Math.max(b[i].y, b[j].y);
    if (ix > 1 && iy > 1) out.push([i,j,ix,iy]);
  }
  return {n:b.length, overlaps:out.slice(0,10), guardTop:g.top, skippedTop:g.skippedTop, skippedBottom:g.skippedBottom,
          stars:g.stars.length, dso:g.dso.length};
}"""
BASE = (sys.argv[1] if len(sys.argv) > 1 else '')
DEVS = [(390, 844, 'mobile.html', True), (844, 390, 'mobile.html', True), (932, 430, 'mobile.html', True),
        (740, 360, 'mobile.html', True), (1280, 800, 'desktop.html', False)]
srv, base = (None, BASE) if BASE else T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, page, mob) in DEVS:
        ctx, pg, errs = T.open_page(br, base, page, '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        print(w, h, json.dumps(pg.evaluate(Q), ensure_ascii=False))
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
