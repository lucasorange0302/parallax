import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print(pg.evaluate("() => ({has: document.querySelector('#records').innerText.includes('가장 무겁다'), html: [...document.querySelectorAll('#records [class]')].map(e=>e.className).filter(c=>/rec/.test(c)).slice(0,25)})"))
    ctx.close(); br.close(); srv.shutdown()
