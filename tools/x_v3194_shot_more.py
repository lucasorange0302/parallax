#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/tmp/v3194/shots'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("() => { const r = document.querySelector('#manual [data-manual-more]'); if (r) r.click(); }")
    pg.wait_for_timeout(700)
    print('menu hidden?', pg.evaluate("() => document.getElementById('moreMenu').hidden"))
    pg.screenshot(path=str(OUT/'more_menu_390.png'))
    # scroll the menu
    pg.evaluate("() => { const m = document.getElementById('moreMenu'); if (m) m.scrollTop = 9999; }")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT/'more_menu_390_b.png'))
    ctx.close(); br.close(); srv.shutdown()
