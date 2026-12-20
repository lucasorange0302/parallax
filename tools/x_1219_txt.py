import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280,800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1200)
    card = pg.locator('#today .summary-card').first
    print(json.dumps(card.inner_text(), ensure_ascii=False))
    br.close()
srv.shutdown()
