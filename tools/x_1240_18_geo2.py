#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
J = r"""() => {
  const all = document.getElementById('ccAllNight');
  if (!all) return 'null';
  all.scrollIntoView({block:'center', behavior:'instant'});
  const r = all.getBoundingClientRect();
  const cx = r.left + r.width/2, cy = r.top + r.height/2;
  const out = {rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]};
  out.hits = {};
  for (const [k, dx, dy] of [['l',-19,0],['r',19,0],['t',0,-19],['b',0,19],['b0',0,0]]) {
    const e = document.elementFromPoint(cx+dx, cy+dy);
    out.hits[k] = e ? (e.tagName + '.' + String(e.className||'').slice(0,26) + (e.getAttribute('data-abs')?'['+e.getAttribute('data-abs')+']':'')) : null;
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(360,800,True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
        pg.wait_for_timeout(1200)
        print(w, pg.evaluate(J), flush=True)
        ctx.close()
    br.close(); SRV.shutdown()
