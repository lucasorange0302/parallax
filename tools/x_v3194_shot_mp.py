#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/tmp/v3194/shots'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT/'mp_0.png'))
    pg.evaluate("() => { document.querySelectorAll('#mypage .panel')[1].scrollIntoView({block:'start'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT/'mp_1.png'))
    pg.evaluate("() => { document.querySelectorAll('#mypage .panel')[2].scrollIntoView({block:'start'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT/'mp_2.png'))
    ctx.close(); br.close(); srv.shutdown()
