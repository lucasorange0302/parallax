#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
J = r"""() => {
  const ch = document.querySelector('#cloudChart');
  const head = ch.querySelector('.cc-score-head');
  const cols = ch.querySelector('.cc-cols');
  const sc = ch.querySelector('.cc-scores');
  const all = document.getElementById('ccAllNight');
  const rr = e => { const r = e.getBoundingClientRect(); return [Math.round(r.left*10)/10, Math.round(r.top*10)/10, Math.round(r.width*10)/10, Math.round(r.height*10)/10]; };
  const out = {head: rr(head), cols: rr(cols), scores: rr(sc), headH: Math.round(head.getBoundingClientRect().height*10)/10};
  if (all) {
    out.all = rr(all);
    const r = all.getBoundingClientRect();
    const cx = r.left + r.width/2, cy = r.top + r.height/2;
    out.hits = {};
    for (const [k, dx, dy] of [['l',-19,0],['r',19,0],['t',0,-19],['b',0,19],['t2',0,-21],['b2',0,21]]) {
      const e = document.elementFromPoint(cx+dx, cy+dy);
      out.hits[k] = e ? (e.tagName + '.' + String(e.className||'').slice(0,24)) : null;
    }
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
        pg.wait_for_timeout(1200)
        print(w, pg.evaluate(J), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
