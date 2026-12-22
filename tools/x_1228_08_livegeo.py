#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
SRV = None
if ARG == 'local':
    import test_v38 as _T; SRV, ARG = _T.local_server()
JS = r"""() => {
  const q = s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return {l:Math.round(r.left), t:Math.round(r.top), r:Math.round(r.right), b:Math.round(r.bottom), w:Math.round(r.width), h:Math.round(r.height), disp: cs.display, vis: cs.visibility}; };
  const stage = document.querySelector('.live-stage'); const sr = stage ? stage.getBoundingClientRect() : null;
  const deep = q('#liveDeepChip'), art = q('#liveArtChip'), zoom = q('.live-zoom'), quick = q('.live-quick'), center = q('#liveCenterCard'), tools = q('#liveToolsBtn');
  const first = document.querySelector('.live-zoom .live-zbtn'); const fr = first ? first.getBoundingClientRect() : null;
  const inter = (a,b) => a && b ? !(a.r <= b.l || b.r <= a.l || a.b <= b.t || b.b <= a.t) : false;
  return JSON.stringify({vw: innerWidth, vh: innerHeight, layout: document.documentElement.getAttribute('data-layout'),
    stage: sr ? {t: Math.round(sr.top), b: Math.round(sr.bottom), h: Math.round(sr.height)} : null,
    deep, art, zoom, firstBtn: fr ? {t: Math.round(fr.top), b: Math.round(fr.bottom)} : null,
    clashDeepZoom: inter(deep, zoom), clashArtZoom: inter(art, zoom), clashDeepFirst: fr ? inter(deep, {l: fr.left, t: fr.top, r: fr.right, b: fr.bottom}) : null});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(1024,768),(1024,700),(1024,800),(1024,900),(1280,720),(1280,800),(1366,768),(1152,800),(1280,600),(768,1024),(768,700)]:
        ctx, pg, errs = T.open_page(br, ARG, 'desktop.html', '#live', viewport=(w,h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        print(w, h, pg.evaluate(JS), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
