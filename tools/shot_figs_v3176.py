#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 그림 스크린샷 — spectral · onion-shell · seasons"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'screenshots/v3176probe')
TAG = sys.argv[3] if len(sys.argv) > 3 else 'fig'
OUT.mkdir(parents=True, exist_ok=True)
KEYS = ['spectral', 'onion-shell', 'seasons']


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1200)
            pg.keyboard.press('r')
            pg.wait_for_timeout(400)
            for k in KEYS:
                ok = pg.evaluate("""(k) => { if (!window.LearnFigs.has(k)) return false;
                    let host = document.getElementById('shotFig');
                    if (!host) { host = document.createElement('div'); host.id = 'shotFig';
                      host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:9999;background:#080000;padding:6px'; document.body.appendChild(host); }
                    host.innerHTML = window.LearnFigs.html(k); return true; }""", k)
                if not ok:
                    print('skip', k)
                    continue
                pg.wait_for_timeout(350)
                pg.screenshot(path=str(OUT / ('%s_%s.png' % (TAG, k))))
            pg.evaluate("() => { const h = document.getElementById('shotFig'); if (h) h.remove(); }")
            print('errs', errs[:3])
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
