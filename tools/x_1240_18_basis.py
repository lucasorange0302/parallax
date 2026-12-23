#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
J = r"""() => {
  const b = document.getElementById('heroScoreBasis');
  const sc = b.closest('.sum-score') || b.parentElement;
  const r = b.getBoundingClientRect(), sr = sc.getBoundingClientRect();
  const its = [...b.querySelectorAll('.sb-it')].map(x => ({t: x.innerText, w: Math.round(x.getBoundingClientRect().width*10)/10, h: Math.round(x.getBoundingClientRect().height*10)/10}));
  const cs = getComputedStyle(b);
  return JSON.stringify({bw: Math.round(r.width*10)/10, bh: Math.round(r.height*10)/10, sw: b.scrollWidth, cw: b.clientWidth,
    colW: Math.round(sr.width*10)/10, its, fs: cs.fontSize, gap: cs.gap, maxW: cs.maxWidth, ls: cs.letterSpacing});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        print(w, pg.evaluate(J), flush=True)
        ctx.close()
    br.close(); SRV.shutdown()
