#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
J = r"""() => {
  const sc = document.querySelector('.summary-card');
  if (!sc) return 'null';
  const out = {h: Math.round(sc.getBoundingClientRect().height*10)/10, kids: []};
  for (const k of sc.querySelectorAll('*')) {
    if (k.children.length) continue;
    const t = (k.innerText||'').trim(); if (!t) continue;
    out.kids.push({cls: String(k.className||k.tagName).slice(0,30), t: t.slice(0,70), h: Math.round(k.getBoundingClientRect().height*10)/10});
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = json.loads(pg.evaluate(J)); b1 = {x['cls']+'|'+x['t']: x['h'] for x in a['kids']}
    print('INIT h', a['h'])
    for x in a['kids']: print('  ', x['h'], x['cls'], '|', x['t'])
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    b = json.loads(pg.evaluate(J)); b2 = {x['cls']+'|'+x['t']: x['h'] for x in b['kids']}
    print('PICKED h', b['h'])
    for x in b['kids']: print('  ', x['h'], x['cls'], '|', x['t'])
    ctx.close(); br.close(); SRV.shutdown()
