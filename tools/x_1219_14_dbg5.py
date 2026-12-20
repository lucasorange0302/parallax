#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(2200)
    print(pg.evaluate("() => { const e=document.querySelector('[data-rec=\"ton618\"]'); return JSON.stringify({n: !!e, len: e? e.innerText.length:0, has6km: e? e.innerText.indexOf('6km'):-1, txt: e? e.innerText.slice(0,500):''}); }"))
    print(pg.evaluate("() => document.body.innerText.indexOf('6km')"))
    ctx.close(); srv.shutdown(); br.close()
