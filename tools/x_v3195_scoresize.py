import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const g = document.querySelector('.cc-scores'); const r = g.getBoundingClientRect();
  const c = g.querySelector('.cc-sc').getBoundingClientRect();
  const cs = getComputedStyle(g);
  const panel = g.closest('.cloud-chart, #cloudChart, .cc-card, #cloudPanel');
  return JSON.stringify({gw: r.width, cw: c.width, ch: c.height, gap: cs.gap, colw: cs.gridTemplateColumns, panel: panel ? panel.className : null, panelW: panel ? panel.getBoundingClientRect().width : null});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w in (360, 390, 768, 1280):
        mob = w < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,820), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        print(w, pg.evaluate(JS))
        ctx.close()
    br.close(); srv.shutdown()
