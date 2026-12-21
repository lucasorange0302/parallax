#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 사전 탐색 3 — 기하·여백 이상(겹침·넘침·잘림) 측정."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

GEO = r"""() => {
  const q = s => document.querySelector(s);
  const r = el => { if (!el) return null; const b = el.getBoundingClientRect(); return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height), b: Math.round(b.bottom), r: Math.round(b.right)}; };
  const cs = (el, p) => el ? getComputedStyle(el)[p] : null;
  const out = {vh: innerHeight, vw: innerWidth, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth};
  out.header = r(q('.site-header')); out.headerPos = cs(q('.site-header'),'position'); out.headerH = cs(q('.site-header'),'height');
  out.rail = r(q('.app-side')); out.railTop = cs(q('.app-side'),'top'); out.railH = cs(q('.app-side'),'height');
  out.main = r(q('main')); out.mainPadBottom = cs(q('main'),'paddingBottom'); out.mainPadTop = cs(q('main'),'paddingTop');
  out.tabbar = r(q('#tabBar')); out.tabbarH = cs(q('#tabBar'),'height');
  out.bodyPadBottom = cs(document.body,'paddingBottom');
  out.scrollPad = cs(document.documentElement,'scrollPaddingTop');
  out.toTop = r(q('#toTop'));
  out.footer = r(q('footer'));
  out.liveStage = r(q('#liveStage')); out.livePanel = r(q('.live-panel'));
  out.focusOutline = '';
  const h2 = q('section[data-view]:not([hidden]) .section-head h2');
  out.sectionHead = r(q('section[data-view]:not([hidden]) .section-head'));
  out.h2 = r(h2);
  return JSON.stringify(out);
}"""

DEV = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in DEV:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        g = json.loads(pg.evaluate(GEO))
        print('=== %dx%d' % (w, h), json.dumps(g, ensure_ascii=False))
        pg.evaluate("window.scrollTo(0, 600)"); pg.wait_for_timeout(350)
        g2 = json.loads(pg.evaluate(GEO))
        print('   scrolled: header', g2['header'], 'rail', g2['rail'], 'tabbar', g2['tabbar'])
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
