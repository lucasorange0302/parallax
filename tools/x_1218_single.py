import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else ''
srv, base = (None, BASE) if BASE else T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, '패럴랙스지도.html', '#learn', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(900)
        d = json.loads(pg.evaluate("""() => {
          const el = document.querySelector('.learn-tabs');
          const ks = [...el.children].map(k => Math.round(k.getBoundingClientRect().width));
          const la = document.querySelector('.lab-tabs');
          return JSON.stringify({learn: ks, rows: new Set([...el.children].map(k => Math.round(k.getBoundingClientRect().top))).size,
            lab: la ? [...la.children].map(k => Math.round(k.getBoundingClientRect().width)) : null,
            over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
        }"""))
        print(w, d, 'errs', errs[:2])
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
