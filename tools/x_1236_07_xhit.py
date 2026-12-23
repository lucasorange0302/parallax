#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'after'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3236'); OUT.mkdir(exist_ok=True)
J1 = r"""() => {
  const st=document.querySelector('#liveStage'); const sr=st.getBoundingClientRect();
  const box=e=>{const r=e.getBoundingClientRect(); return {l:Math.round(r.left-sr.left),t:Math.round(r.top-sr.top),r:Math.round(r.right-sr.left),b:Math.round(r.bottom-sr.top),w:Math.round(r.width),h:Math.round(r.height)};};
  const gh=document.getElementById('liveGuide'); gh.hidden=false;
  const gx=document.getElementById('liveGuideX'); const r=gx.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const hit=(dx,dy)=>{const e=document.elementFromPoint(cx+dx,cy+dy); return !!e && (e===gx||gx.contains(e));};
  return JSON.stringify({bar:box(document.getElementById('liveGuideBar')), btn:box(gx), hit:{l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)}, after:getComputedStyle(gx,'::after').width+'x'+getComputedStyle(gx,'::after').height});
}"""
J2 = r"""() => {
  const st=document.querySelector('#liveStage'); const sr=st.getBoundingClientRect();
  const box=e=>{const r=e.getBoundingClientRect(); return {l:Math.round(r.left-sr.left),t:Math.round(r.top-sr.top),r:Math.round(r.right-sr.left),b:Math.round(r.bottom-sr.top),w:Math.round(r.width),h:Math.round(r.height)};};
  const ch=document.getElementById('liveCompHint'); ch.hidden=false; ch.classList.add('is-in');
  const lx=document.getElementById('liveCompHintX'); const r=lx.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const hit=(dx,dy)=>{const e=document.elementFromPoint(cx+dx,cy+dy); return !!e && (e===lx||lx.contains(e));};
  return JSON.stringify({banner:box(ch), btn:box(lx), hit:{l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)}, after:getComputedStyle(lx,'::after').width+'x'+getComputedStyle(lx,'::after').height});
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    out={}
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1700)
        out['%d_guide'%w]=json.loads(pg.evaluate(J1)); print(w,'guide',out['%d_guide'%w])
        ctx.close()
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1700)
        out['%d_comp'%w]=json.loads(pg.evaluate(J2)); print(w,'comp',out['%d_comp'%w])
        ctx.close()
    (OUT/('xhit_%s.json'%TAG)).write_text(json.dumps(out,ensure_ascii=False,indent=1))
    br.close()
    if SRV: SRV.shutdown()
