import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

Q = r"""() => {
  const g = LiveSky.labelGuard();
  const pick = (arr, x0, y0, x1, y1) => arr.filter(o => o.x >= x0 && o.x <= x1 && o.y >= y0 && o.y <= y1);
  return {
    stars_near: pick(g.stars, 100, 90, 400, 220),
    dso_near: pick(g.dso, 100, 90, 400, 220),
    box_near: g.boxes.filter(b => b.x >= 100 && b.x <= 400 && b.y >= 90 && b.y <= 220),
    con: (LiveSky.conLabels ? LiveSky.conLabels() : []).filter(o => o.x >= 100 && o.x <= 400 && o.y >= 90 && o.y <= 240)
  };
}"""
BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(932, 430), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2500)
    print(json.dumps(pg.evaluate(Q), ensure_ascii=False, indent=1))
    ctx.close()
    br.close()
