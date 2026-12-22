#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
JS = r"""() => {
  const out = {};
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  // unnamed interactive in lab
  const un = [];
  for (const el of document.querySelectorAll('button, a[href], input, select, [role="button"], [tabindex]')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const name = (el.getAttribute('aria-label') || el.getAttribute('title') || el.getAttribute('placeholder') || (el.innerText || '').trim() || el.value || '').trim();
    if (!name) un.push({html: el.outerHTML.slice(0, 300), rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]});
  }
  out.unnamed = un;
  // live chips
  out.chips = [...document.querySelectorAll('#live .live-chip, #live .live-deep-chip, #live .live-art-chip, #live .live-daychip')].filter(e => { const r=e.getBoundingClientRect(); return r.width && r.height; }).map(e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e, '::after');
    return {id: e.id, cls: e.className, t: (e.innerText||'').trim().slice(0,14), w: Math.round(r.width), h: Math.round(r.height), afterH: cs.height, afterW: cs.width, afterContent: cs.content};
  });
  // clipped text (scrollWidth > clientWidth) with overflow hidden
  const clipped = [];
  for (const el of vis[0].querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (!(cs.overflowX === 'hidden' || cs.overflowX === 'clip' || cs.textOverflow === 'ellipsis')) continue;
    if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0) {
      const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      if (hasText || el.matches('button, a, th, td, span, p, label')) clipped.push({cls: String(el.className||el.tagName).slice(0,30), t:(el.innerText||'').trim().slice(0,24), sw: el.scrollWidth, cw: el.clientWidth});
    }
  }
  out.clipped = clipped.slice(0, 20);
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#lab', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in ['lab','live','records','today','plan']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st in ('live','lab','records') else 650)
            r = json.loads(pg.evaluate(JS))
            print('==', w, st)
            if r['unnamed']: print('  unnamed:', json.dumps(r['unnamed'], ensure_ascii=False)[:500])
            if st == 'live': print('  chips:', json.dumps(r['chips'], ensure_ascii=False)[:900])
            if r['clipped']: print('  clipped:', json.dumps(r['clipped'], ensure_ascii=False)[:600])
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
