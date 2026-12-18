import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3144 import open_page
OUT = pathlib.Path('/workspace/screenshots/v3144')
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("() => { const b=document.getElementById('firstVisit'); if (b) b.hidden = true; }")
    pg.evaluate("() => document.getElementById('krMapPanel').scrollIntoView({block:'start'})")
    pg.evaluate("() => window.scrollBy(0, -70)")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'd1280_map_nights.png'))
    pg.evaluate("() => KrMap.select('r:36')")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'd1280_map_card.png'))
    print('over', pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - innerWidth)"), errs[:3])
    br.close()
srv.shutdown()
