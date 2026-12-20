import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = ''
OUT = pathlib.Path('/workspace/tmp/s2119')
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE or T.local_server()[1], 'desktop.html', '#today', viewport=(1280,800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    for name, sel in [('gauge', '#today .summary-card'), ('hero', '#today .hero')]:
        try:
            pg.locator(sel).first.screenshot(path=str(OUT / ('clip_%s.png' % name)))
        except Exception as e:
            print(name, e)
    print('ok')
    br.close()
