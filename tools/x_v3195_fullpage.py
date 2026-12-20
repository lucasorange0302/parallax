#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3195/_explore'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    # hide fixed bottom tab and cookies for fullpage clarity? keep as-is
    for st in ['today','calendar','sites','learn','manual','mypage']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(900)
        h = pg.evaluate("() => document.documentElement.scrollHeight")
        print(st, 'height', h)
        pg.screenshot(path=str(OUT / ('full_390_%s.png' % st)), full_page=True)
    ctx.close(); br.close(); srv.shutdown()
