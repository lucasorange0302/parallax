#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(4000)
    print(json.dumps(json.loads(pg.evaluate("() => JSON.stringify({sum: (document.querySelector('#skcSummary, .skc-sum, .panel-note') || {}).innerText || '', wx: (window.SkyWeather && SkyWeather.state ? 'has' : '')})")), ensure_ascii=False)[:600])
    print(pg.evaluate("() => { const e=document.querySelector('#skcSummary'); return e ? e.innerText : document.body.innerText.match(/관측 좋은 날[^\\n]{0,120}/)?.[0] || ''; }"))
    ctx.close(); br.close(); srv.shutdown()
