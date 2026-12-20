#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#lab',viewport=(390,844),mobile=True)
    pg.wait_for_timeout(1500)
    for st in ['lab','records','catalog','spacearchive','today','guide']:
        pg.evaluate("(s)=>{location.hash='#'+s}", st); pg.wait_for_timeout(900)
        print(st, pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('summary, .cp-collapse, .src-link, .cc-sc, .tm-chip, .sens-btn, .mini-btn')].filter(e=>{const r=e.getBoundingClientRect(); return r.width>0&&r.height>0&&r.height<30&&!e.closest('[hidden]');}).slice(0,12).map(e=>({tag:e.tagName, cls:e.className, id:e.id, par:e.parentElement.className, h:Math.round(e.getBoundingClientRect().height*10)/10, w:Math.round(e.getBoundingClientRect().width*10)/10, t:(e.innerText||'').slice(0,24)})))"""))
    srv.shutdown(); br.close()
