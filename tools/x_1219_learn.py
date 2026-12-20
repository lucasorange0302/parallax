import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390,844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1000)
    print(pg.locator('#learn .wrap').first.inner_text()[:2000])
    print('--- hub tabs')
    print(json.dumps(pg.evaluate("() => [...document.querySelectorAll('.hub-tabs .hub-tab')].map(k => { const r = k.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.width), (k.textContent||'').replace(/\\s+/g,' ').trim().slice(0,20)] })"), ensure_ascii=False))
    br.close()
srv.shutdown()
