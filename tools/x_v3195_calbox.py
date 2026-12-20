import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const out = {};
  const pick = (sel) => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return {l: Math.round(r.left), r: Math.round(r.right), w: Math.round(r.width), sw: e.scrollWidth, cw: e.clientWidth}; };
  out.grid = pick('.cal-grid') || pick('#calGrid') || pick('[class*=cal]');
  out.panel = pick('#calendar .panel') || pick('#calendar section');
  out.sels = [...document.querySelectorAll('#calendar *')].filter(e => /cal/.test(e.className||'')).slice(0,12).map(e => (e.className||'').toString() + ' ' + Math.round(e.getBoundingClientRect().right) + '/' + e.scrollWidth + '/' + e.clientWidth);
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1280,800), mobile=False)
    pg.wait_for_timeout(1500)
    print(pg.evaluate(JS))
    ctx.close(); br.close(); srv.shutdown()
