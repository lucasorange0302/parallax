import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3152-before')
srv, base = T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch(e){}")
        pg.wait_for_timeout(3500)
        pg.screenshot(path=str(OUT/'p390_today_clean.png'))
        pg.evaluate("window.scrollTo(0, 700)"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT/'p390_today_2.png'))
        pg.evaluate("window.scrollTo(0, 1500)"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT/'p390_today_3.png'))
        ctx.close(); br.close()
finally:
    srv.shutdown()
print('ok')
