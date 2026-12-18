#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 탐색 3 — 초록이 남은 10장 그림을 레드라이트로 렌더해 사진으로"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3177_dev')
OUT.mkdir(parents=True, exist_ok=True)
FIGS = ['cmb-recomb', 'ladder', 'gravlens', 'onion-shell', 'pulsar-kilonova',
        'lens-geometry', 'kardashev', 'galaxy-merge', 'hubble-fork', 'nebula-cycle']
PREFIX = sys.argv[2] if len(sys.argv) > 2 else 'g'


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(1500)
        pg.keyboard.press('r')
        pg.wait_for_timeout(400)
        for k in FIGS:
            pg.evaluate("""(k) => {
              let h = document.getElementById('shotFig');
              if (!h) { h = document.createElement('div'); h.id = 'shotFig';
                h.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:9999;background:#080000;padding:6px'; document.body.appendChild(h); }
              h.innerHTML = window.LearnFigs.html(k);
            }""", k)
            pg.wait_for_timeout(350)
            pg.screenshot(path=str(OUT / ('%s_%s.png' % (PREFIX, k))))
            print(k, 'ok')
        pg.evaluate("() => { const h = document.getElementById('shotFig'); if (h) h.remove(); }")
        print('errs', errs[:3])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
