import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3182'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, _ = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390,844), mobile=True)
    pg.wait_for_timeout(1200)
    b = pg.locator('#notices .nt-more').first
    box = b.bounding_box()
    print('nt-more box', box)
    pg.mouse.move(box['x']+box['width']/2, box['y']+box['height']/2)
    pg.mouse.down(); pg.wait_for_timeout(180)
    print('active transform', pg.evaluate("() => { const e = document.querySelector('#notices .nt-more'); return getComputedStyle(e).transform; }"))
    pg.screenshot(path=str(OUT/'after_notices390_press.png'))
    pg.mouse.up()
    pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(900)
    c = pg.locator('#catalog .aim-btn').first; cb = c.bounding_box()
    pg.mouse.move(cb['x']+cb['width']/2, cb['y']+cb['height']/2); pg.mouse.down(); pg.wait_for_timeout(180)
    print('aim active transform', pg.evaluate("() => { const e = document.querySelector('#catalog .aim-btn'); return getComputedStyle(e).transform; }"))
    pg.mouse.up()
    br.close()
srv.shutdown()
