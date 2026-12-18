import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3129-probe')
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(3000)
    pg.evaluate("""() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); }); const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none'; }""")
    pg.wait_for_timeout(500)
    box = pg.evaluate("() => { const s = document.getElementById('live'); const r = s.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), Math.round(r.top + window.scrollY)]; }")
    print('live section', box)
    pg.evaluate("() => window.scrollTo(0, document.getElementById('live').offsetTop)")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / 'd1280-live-full.png'), full_page=False)
    pg.evaluate("() => window.scrollBy(0, 700)")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / 'd1280-live-full2.png'), full_page=False)
    ctx.close(); br.close()
srv.shutdown(); print('done')
