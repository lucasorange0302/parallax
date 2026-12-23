#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
M = r"""() => {
  const ch = document.querySelector('#cloudChart');
  const out = {chartTop: Math.round(ch.getBoundingClientRect().top*10)/10};
  out.kids = [...ch.children].map(k => ({cls: String(k.className||k.tagName), h: Math.round(k.getBoundingClientRect().height*10)/10,
    mt: getComputedStyle(k).marginTop, mb: getComputedStyle(k).marginBottom}));
  const panel = document.querySelector('#cloudPanel');
  out.panelTop = Math.round(panel.getBoundingClientRect().top*10)/10;
  const prev = panel.previousElementSibling;
  out.prev = prev ? {cls: String(prev.className), h: Math.round(prev.getBoundingClientRect().height*10)/10} : null;
  const sec = document.querySelector('section[data-view="today"]');
  out.heroH = Math.round((document.querySelector('.summary-card')||{getBoundingClientRect:()=>({height:0})}).getBoundingClientRect().height*10)/10;
  out.panelH = Math.round(panel.getBoundingClientRect().height*10)/10;
  out.ddayH = Math.round((document.querySelector('.dday-panel')||{getBoundingClientRect:()=>({height:0})}).getBoundingClientRect().height*10)/10;
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    print('INIT', pg.evaluate(M))
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    print('PICKED', pg.evaluate(M))
    ctx.close(); br.close(); SRV.shutdown()
