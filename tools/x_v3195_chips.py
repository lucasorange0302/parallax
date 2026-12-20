import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const out = [];
  document.querySelectorAll('#catalog .chip-row, #catalog .chip-row *').forEach(e => {
    if (!e.matches('.chip-row')) return;
  });
  const rows = [...document.querySelectorAll('#catalog .chip-row')].map(r => ({
    cls: r.className, sw: r.scrollWidth, cw: r.clientWidth, ov: getComputedStyle(r).overflowX,
    n: r.querySelectorAll('.chip').length, h: Math.round(r.getBoundingClientRect().height),
    mask: getComputedStyle(r).maskImage + '|' + getComputedStyle(r).webkitMaskImage
  }));
  return JSON.stringify(rows);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print(pg.evaluate(JS))
    ctx.close(); br.close(); srv.shutdown()
