import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v3153 as V
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = V.T.local_server()
    ctx, pg, errs = V.open_fx(br, base, wait=5000)
    print('status', pg.evaluate("() => (document.getElementById('newsStatus')||{}).textContent"))
    print('cards', pg.evaluate("() => document.querySelectorAll('#news .news-card').length"))
    print('acts', pg.evaluate("() => document.querySelector('#newsApp') ? document.querySelector('#newsApp').innerHTML.slice(0,200) : 'no app'"))
    print('errs', errs[:4])
    br.close(); srv.shutdown()
