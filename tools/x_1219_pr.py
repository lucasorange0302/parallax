import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, _ = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1000)
    print(pg.evaluate("""() => { const e = document.getElementById('btnPrintPlan'); const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
      return JSON.stringify({h: Math.round(r.height), mh: cs.minHeight, pt: cs.paddingTop, pb: cs.paddingBottom, fs: cs.fontSize,
        mm: matchMedia('(max-width: 768px)').matches, coarse: matchMedia('(pointer: coarse)').matches, layout: document.documentElement.dataset.layout}); }"""))
    br.close()
srv.shutdown()
