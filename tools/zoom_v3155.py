#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.155 확대 스크린샷 — 요소나 영역을 2배로"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATE = sys.argv[2] if len(sys.argv) > 2 else 'today'
SEL = sys.argv[3] if len(sys.argv) > 3 else '.hero'
W = int(sys.argv[4]) if len(sys.argv) > 4 else 390
OUT = pathlib.Path('/workspace/screenshots/v3155_inspect')
OUT.mkdir(parents=True, exist_ok=True)

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx = br.new_context(viewport={'width': W, 'height': 844}, is_mobile=mob, has_touch=mob,
                             locale='ko-KR', timezone_id='Asia/Seoul', device_scale_factor=2,
                             service_workers='block')
        ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
        pg = ctx.new_page()
        pg.goto(base + '/mobile.html#' + STATE, wait_until='load')
        try:
            pg.wait_for_load_state('networkidle', timeout=12000)
        except Exception:
            pass
        pg.wait_for_timeout(1500)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        el = pg.query_selector(SEL)
        if not el:
            print('no element', SEL)
            print(pg.evaluate("document.body.innerText.slice(0,600)"))
        else:
            el.screenshot(path=str(OUT / ('zoom_%s_%d.png' % (STATE, W))))
            print('ok', OUT / ('zoom_%s_%d.png' % (STATE, W)))
        br.close()
finally:
    if srv:
        srv.shutdown()
