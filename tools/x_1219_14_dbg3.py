#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1500)
    print(pg.evaluate("""() => {
      const se = document.scrollingElement;
      const out = {se:[se.tagName, se.scrollTop, se.scrollHeight, se.clientHeight], win:[window.scrollY, innerHeight], html:[document.documentElement.scrollTop, document.documentElement.clientHeight], body:[document.body.scrollTop, document.body.scrollHeight]};
      const all = [...document.querySelectorAll('*')].filter(e => { const cs=getComputedStyle(e); return (cs.overflowY==='auto'||cs.overflowY==='scroll') && e.scrollHeight > e.clientHeight + 20; }).slice(0,8).map(e => [e.tagName+'.'+String(e.className).slice(0,24), e.scrollTop, e.scrollHeight, e.clientHeight]);
      out.scrollers = all;
      return JSON.stringify(out);
    }"""))
    ctx.close(); srv.shutdown(); br.close()
