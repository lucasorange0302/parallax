#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
J = r"""() => {
  const sc = document.querySelector('.summary-card');
  const out = {};
  const walk = (el, path) => { const r = el.getBoundingClientRect();
    out[path] = {cls: String(el.className||el.tagName).slice(0,24), h: Math.round(r.height*10)/10, t: (el.innerText||'').replace(/\s+/g,' ').slice(0,20)};
    [...el.children].forEach((c,i) => walk(c, path + '/' + i)); };
  walk(sc, '0');
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = json.loads(pg.evaluate(J))
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    b = json.loads(pg.evaluate(J))
    for k in a:
        if k in b and abs(a[k]['h']-b[k]['h']) > 0.3:
            print('DIFF', k, a[k]['cls'], 'INIT', a[k]['h'], 'PICKED', b[k]['h'], '|', a[k]['t'], '=>', b[k]['t'])
        elif k not in b: print('GONE', k, a[k]['cls'], a[k]['h'], a[k]['t'])
    for k in b:
        if k not in a: print('NEW', k, b[k]['cls'], b[k]['h'], b[k]['t'])
    ctx.close(); br.close(); SRV.shutdown()
