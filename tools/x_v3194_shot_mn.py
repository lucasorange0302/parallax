#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(sys.argv[1]); OUT.parent.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if not BASE: srv, base = T.local_server()
    else: base = BASE
    for mob, w, h, path in [(True, 390, 844, 'mobile.html'), (False, 1280, 800, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#manual', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        el = pg.query_selector('.mn-cats')
        el.scroll_into_view_if_needed()
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('mn_cats_%d.png' % w)))
        ctx.close()
    br.close()
    if srv: srv.shutdown()
