#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3235'); OUT.mkdir(exist_ok=True)
JS = r"""() => {
  const st = document.querySelector('#liveStage'); if (!st) return 'null';
  const sr = st.getBoundingClientRect();
  const box = e => { if (!e) return null; const r = e.getBoundingClientRect(); return {l:Math.round(r.left-sr.left), t:Math.round(r.top-sr.top), r:Math.round(r.right-sr.left), b:Math.round(r.bottom-sr.top), w:Math.round(r.width), h:Math.round(r.height)}; };
  const sc = document.getElementById('liveSensorChip');
  sc.scrollIntoView({block:'center', behavior:'instant'});
  const r = sc.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const at = (dx,dy) => { const e=document.elementFromPoint(cx+dx, cy+dy); if(!e) return null; if(e===sc||sc.contains(e)) return 'sensor'; const d=e.closest && e.closest('.live-deep-chip'); if(d) return d.id; return e.id || String(e.className||e.tagName).slice(0,20); };
  const hit = {l:at(-19,0), r:at(19,0), t:at(0,-19), b:at(0,19), bl:at(-19,19), br:at(19,19)};
  const deep = document.getElementById('liveDeepChip'), art = document.getElementById('liveArtChip');
  const dr = deep.getBoundingClientRect(); const dcx=dr.left+dr.width/2, dcy=dr.top+dr.height/2;
  const dhit = (dx,dy)=>{ const e=document.elementFromPoint(dcx+dx,dcy+dy); return e ? (e===deep||deep.contains(e)?'deep':(e.closest&&e.closest('#liveSensorChip')?'sensor':(e.id||String(e.className||e.tagName).slice(0,16)))) : null; };
  const zoom = document.querySelector('.live-zoom');
  return JSON.stringify({vw:innerWidth, vh:innerHeight, stage:box(st), hudB: st.style.getPropertyValue('--live-hud-b'),
    sensor:box(sc), deep:box(deep), art:box(art), deepTop:getComputedStyle(deep).top, zoom:box(zoom),
    sensorHit:hit, deepHit:{t:dhit(0,-19), b:dhit(0,19), l:dhit(-19,0), r:dhit(19,0)},
    compTop: (()=>{const c=document.getElementById('liveCompHint'); return c?getComputedStyle(c).top:null;})(),
    guideTop: (()=>{const c=document.getElementById('liveGuideBar'); return c?getComputedStyle(c).top:null;})()});
}"""
XJS = r"""() => {
  const st = document.querySelector('#liveStage'); const sr = st.getBoundingClientRect();
  const box = e => { if(!e) return null; const r=e.getBoundingClientRect(); return {l:Math.round(r.left-sr.left), t:Math.round(r.top-sr.top), r:Math.round(r.right-sr.left), b:Math.round(r.bottom-sr.top), w:Math.round(r.width), h:Math.round(r.height)}; };
  const gh = document.getElementById('liveGuide'); gh.hidden = false;
  const bar = document.getElementById('liveGuideBar'); const gx = document.getElementById('liveGuideX');
  const gxr = gx.getBoundingClientRect(); const gcx=gxr.left+gxr.width/2, gcy=gxr.top+gxr.height/2;
  const ghit=(dx,dy)=>{ const e=document.elementFromPoint(gcx+dx,gcy+dy); return !!e && (e===gx||gx.contains(e)); };
  const ch = document.getElementById('liveCompHint'); ch.hidden=false; ch.classList.add('is-in');
  const lx = document.getElementById('liveCompHintX'); const lxr=lx.getBoundingClientRect(); const lcx=lxr.left+lxr.width/2, lcy=lxr.top+lxr.height/2;
  const lhit=(dx,dy)=>{ const e=document.elementFromPoint(lcx+dx,lcy+dy); return !!e && (e===lx||lx.contains(e)); };
  return JSON.stringify({guideBar:box(bar), gx:box(gx), gxHit:{l:ghit(-19,0),r:ghit(19,0),t:ghit(0,-19),b:ghit(0,19)},
    comp:box(ch), lx:box(lx), lxHit:{l:lhit(-19,0),r:lhit(19,0),t:lhit(0,-19),b:lhit(0,19)}});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res = {}
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1800)
        res['%dx%d'%(w,h)] = json.loads(pg.evaluate(JS))
        if w==390:
            # controls open
            pg.evaluate("()=>{ const b=document.getElementById('liveTrackBtnQ')||document.getElementById('liveToolsBtn'); const c=document.getElementById('liveControls'); if(c) c.classList.add('is-open'); const p=document.querySelector('#live .live-panel'); if(p) p.classList.add('is-controls-open'); window.scrollTo(0,0); }")
            pg.wait_for_timeout(500)
            res['390_ctrlopen'] = json.loads(pg.evaluate(JS))
            pg.evaluate("()=>{ const p=document.querySelector('#live .live-panel'); if(p) p.classList.remove('is-controls-open'); }")
        if w in (390,1280):
            pg.reload(); pg.wait_for_timeout(1500)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
            pg.wait_for_timeout(600)
            res['%dx%d_x'%(w,h)] = json.loads(pg.evaluate(XJS))
        ctx.close()
    (OUT/('hud2_%s.json'%TAG)).write_text(json.dumps(res,ensure_ascii=False,indent=1))
    for k,v in res.items(): print('==',k, json.dumps(v,ensure_ascii=False))
    br.close()
    if SRV: SRV.shutdown()
