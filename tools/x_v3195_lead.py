import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const el = document.querySelector('#manual .mn-row-lead .mn-row-go');
  const cs = getComputedStyle(el);
  let n = el, chain = [];
  while (n && n !== document.documentElement) { const c = getComputedStyle(n).backgroundColor; chain.push((n.className||n.tagName).toString().slice(0,24)+':'+c); n = n.parentElement; }
  return JSON.stringify({color: cs.color, chain: chain.slice(0,6)});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for red in (False, True):
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ''
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390,844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        print('red' if red else 'normal', pg.evaluate(JS))
        ctx.close()
    br.close(); srv.shutdown()
