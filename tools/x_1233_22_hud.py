#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
import subprocess
SRV=None
if ARG=='local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

JS = r"""() => {
  const st = document.querySelector('#liveStage'); if (!st) return 'null';
  const box = e => { if (!e) return null; const r = e.getBoundingClientRect(); const sr = st.getBoundingClientRect();
    return {l:Math.round(r.left-sr.left), t:Math.round(r.top-sr.top), r:Math.round(r.right-sr.left), b:Math.round(r.bottom-sr.top), w:Math.round(r.width), h:Math.round(r.height)}; };
  const hud = st.querySelector('.live-hud-top');
  const chips = [...hud.querySelectorAll('.live-chip')].map(c => ({id:c.id, txt:c.textContent.trim().slice(0,14), ...box(c), ml: getComputedStyle(c).marginLeft}));
  const deep = document.querySelector('#liveDeepChip'), art = document.querySelector('#liveArtChip');
  const hudR = box(hud);
  let hit = {};
  try {
    const sc = document.getElementById('liveSensorChip');
    const q = sc.getBoundingClientRect(), sr = st.getBoundingClientRect();
    const cx = q.left + q.width/2, cy = q.top + q.height/2;
    const at = (dx,dy) => { const e=document.elementFromPoint(cx+dx, cy+dy); return e ? (e.id || e.className || e.tagName) : null; };
    hit = {center: sc.scrollIntoView ? (() => { sc.scrollIntoView({block:'center', behavior:'instant'}); const r=sc.getBoundingClientRect(); const cx2=r.left+r.width/2, cy2=r.top+r.height/2; const at2=(dx,dy)=>{const e=document.elementFromPoint(cx2+dx,cy2+dy); return e ? (e.id || (e.closest && (e.closest('.live-deep-chip') ? 'deepchip' : e.closest('#liveSensorChip') ? 'sensor' : (e.className||e.tagName)))) : null;}; return {l:at2(-19,0), r:at2(19,0), t:at2(0,-19), b:at2(0,19), t10:at2(0,-10), b10:at2(0,10), t7:at2(0,-7), b7:at2(0,7)}; })() : null};
  } catch(e) { hit = {err: String(e)}; }
  return JSON.stringify({vw:innerWidth, stage:box(st), hud:hudR, hudGap:getComputedStyle(hud).gap, hudVar: st.style.getPropertyValue('--live-hud-b'),
    chips, deep:box(deep), art:box(art), deepTop:getComputedStyle(deep).top, artTop: getComputedStyle(art).top, hit});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1800)
        # force daychip visible to test three-chip state too
        r = json.loads(pg.evaluate(JS))
        print('== %dx%d' % (w,h), json.dumps(r, ensure_ascii=False))
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
