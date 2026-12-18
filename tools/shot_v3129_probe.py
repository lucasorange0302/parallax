#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.129 탐색용 — 주요 화면 스크린샷 (로컬)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3129-probe')
OUT.mkdir(parents=True, exist_ok=True)
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
    for (w, h, path, mob, tag) in [(390, 844, 'mobile.html', True, 'p390'), (1280, 800, 'desktop.html', False, 'd1280')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        for view in ('today', 'live', 'catalog', 'plan'):
            pg.evaluate("v => { location.hash = '#' + v; }", view)
            pg.wait_for_timeout(2500)
            pg.evaluate("""() => {
              ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); });
              const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none';
            }""")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s-%s.png' % (tag, view))))
        ctx.close()
    br.close()
srv.shutdown()
print('done')
