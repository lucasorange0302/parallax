#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.170 탐색 4 — 오늘 밤 화면 구조 · 전천 지도 · 라이브 하늘 캡처."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3170_explore')


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2600)
        heads = pg.evaluate("""() => [...document.querySelectorAll('#today h2, #today h3, #today .panel-head h2')]
            .map(h => (h.textContent||'').replace(/\\s+/g,' ').trim()).slice(0, 40)""")
        print('TODAY HEADS', json.dumps(heads, ensure_ascii=False))
        txt = pg.evaluate("() => document.querySelector('#today').innerText")
        print('TODAY LEN', len(txt))
        print(txt[:3000])
        pg.screenshot(path=str(OUT / 'm390_today_full.png'), full_page=True)
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2600)
        pg.screenshot(path=str(OUT / 'd1280_today.png'))
        ctx.close()
        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
