import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for base in ['', 'https://parallax-kr.vercel.app']:
        srv = None
        if not base: srv, base = T.local_server()
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1024,768), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        d = json.loads(pg.evaluate(r"""() => {
          const els = [...document.querySelectorAll('#calendar .event-body strong')];
          return JSON.stringify(els.slice(0, 30).map(e => ({w: Math.round(e.getBoundingClientRect().width), h: Math.round(e.getBoundingClientRect().height), t: e.innerText})));
        }"""))
        print('==', 'LIVE' if base.startswith('http') else 'LOCAL')
        for x in d:
            if any(k in x['t'] for k in ('수성','개기일식','하지','개기월식')): print(x)
        if srv: srv.shutdown()
        ctx.close()
    br.close()
