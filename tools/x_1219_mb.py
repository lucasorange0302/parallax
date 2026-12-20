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
    print(json.dumps(pg.evaluate("""() => [...document.querySelectorAll('#today .mini-btn, #today .link-btn, #today .src-link')].filter(e=>e.offsetParent).map(e => { const r = e.getBoundingClientRect(); return {c: e.className, h: Math.round(r.height), w: Math.round(r.width), t: (e.textContent||'').trim().slice(0,18), p: (e.parentElement.className||'').slice(0,24)}; })"""), ensure_ascii=False))
    br.close()
srv.shutdown()
