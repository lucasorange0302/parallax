import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const b = document.querySelector('#skymap .tm-chip.tm-dir');
  const r = b.getBoundingClientRect();
  const dock = b.closest('.tm-quick, .tm-controls, .tm-nav, .tm-dock, .time-dock, .tm-panel') || b.parentElement;
  const dr = dock.getBoundingClientRect();
  return JSON.stringify({w: Math.round(r.width*10)/10, h: Math.round(r.height), dock: dock.className, dockW: Math.round(dr.width), over: Math.max(0, dock.scrollWidth - dock.clientWidth), docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth), txt: b.innerText.trim()});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#skymap', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        print(w, pg.evaluate(JS))
        ctx.close()
    br.close(); srv.shutdown()
