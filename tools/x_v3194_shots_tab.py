#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/tmp/v3194/shots'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w, h, path in [(768, 1024, 'desktop.html'), (1024, 768, 'desktop.html')]:
        for st in ['today', 'manual', 'calendar']:
            ctx, pg, errs = T.open_page(br, base, path, '#' + st, viewport=(w, h), mobile=False)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1300)
            pg.screenshot(path=str(OUT / ('tab_%d_%s.png' % (w, st))))
            ctx.close()
    br.close(); srv.shutdown()
