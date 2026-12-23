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
M = r"""() => {
  const ch = document.querySelector('#cloudChart');
  const sc = ch.querySelector('.cc-scores');
  const head = ch.querySelector('.cc-score-head');
  const all = document.getElementById('ccAllNight');
  const r = sc.getBoundingClientRect(), hr = head.getBoundingClientRect();
  const first = ch.querySelector('.cc-sc[data-abs]');
  const fr = first ? first.getBoundingClientRect() : null;
  return JSON.stringify({scoresTop: Math.round(r.top*10)/10, scoresH: Math.round(r.height*10)/10,
    headH: Math.round(hr.height*10)/10, firstTop: fr?Math.round(fr.top*10)/10:null,
    all: all ? {w: Math.round(all.getBoundingClientRect().width), h: Math.round(all.getBoundingClientRect().height)} : null,
    scrollY: Math.round(window.scrollY), docH: document.documentElement.scrollHeight});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        pg.evaluate("()=>{ document.querySelector('#cloudChart').scrollIntoView({block:'center', behavior:'instant'}); }")
        pg.wait_for_timeout(300)
        print(w, 'INIT', pg.evaluate(M), flush=True)
        pg.evaluate("""()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }""")
        pg.wait_for_timeout(1200)
        print(w, 'PICKED', pg.evaluate(M), flush=True)
        pg.evaluate("""()=>{ const b=document.getElementById('ccAllNight'); if(b) b.click(); }""")
        pg.wait_for_timeout(1200)
        print(w, 'RESET', pg.evaluate(M), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
