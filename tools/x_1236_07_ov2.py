#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정밀 겹침 — 텍스트 노드 Range 줄상자끼리 실제로 겹치는지 + 부모 정보."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3236')
SCAN = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  if (!vis.length) return '[]';
  const root = vis[0];
  const leaves = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (el.closest('[hidden]') || el.closest('details:not([open])')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const rg = document.createRange(); rg.selectNodeContents(node);
    const rects = [...rg.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    if (!rects.length) continue;
    if (el.closest('.sr-only, .visually-hidden')) continue;
    leaves.push({el, node, t, rects, cs});
  }
  const out = [];
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j];
    if (a.el === b.el) continue;
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    let hit = null;
    for (const ra of a.rects) for (const rb of b.rects) {
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 2 && oy > 2 && ox * oy > 0.25 * Math.min(ra.width * ra.height, rb.width * rb.height)) { hit = {ox: Math.round(ox), oy: Math.round(oy), ra: [Math.round(ra.left), Math.round(ra.top), Math.round(ra.right), Math.round(ra.bottom)], rb: [Math.round(rb.left), Math.round(rb.top), Math.round(rb.right), Math.round(rb.bottom)]}; break; }
      if (hit) break;
    }
    if (hit) out.push({a: a.t.slice(0, 18), b: b.t.slice(0, 18), ...hit,
      ac: String(a.el.className || a.el.tagName).slice(0, 28), bc: String(b.el.className || b.el.tagName).slice(0, 28),
      ap: String(a.el.parentElement ? a.el.parentElement.className : '').slice(0, 24), bp: String(b.el.parentElement ? b.el.parentElement.className : '').slice(0, 24)});
  }
  return JSON.stringify(out.slice(0, 40));
}"""
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
res = {}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 1000)
            r=json.loads(pg.evaluate(SCAN))
            if r:
                res['%d:%s'%(w,st)]=r
                print(w, st, len(r), json.dumps(r[:5], ensure_ascii=False)[:800], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('overlap2_%s.json'%TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== overlap2', TAG, sum(len(v) for v in res.values()), 'in', len(res))
