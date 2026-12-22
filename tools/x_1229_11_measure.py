#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'm'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3229')
R = lambda a, b: dict(a=[round(x,1) for x in a], b=[round(x,1) for x in b], w=round(b[0]-a[0],1), h=round(b[1]-a[1],1))
JS_PLAN = r"""() => {
 const out = {};
 const panel = document.querySelector('#plan .panel') || document.querySelector('section[data-view="plan"] .panel');
 const pr = panel ? panel.getBoundingClientRect() : null;
 out.panel = pr ? [pr.left, pr.top, pr.right, pr.bottom] : null;
 out.panelPad = panel ? getComputedStyle(panel).padding : null;
 out.form = [...document.querySelectorAll('.log-form')].map(e => { const r = e.getBoundingClientRect(); return {l:r.left,r:r.right,w:r.width,sw:e.scrollWidth,cw:e.clientWidth}; });
 out.scales = [...document.querySelectorAll('.log-form .lf-scale')].map(s => {
   const sr = s.getBoundingClientRect();
   const ticks = [...s.querySelectorAll('.lf-tick')].map(t => { const r=t.getBoundingClientRect(); const rg=document.createRange(); rg.selectNodeContents(t); const tr=rg.getBoundingClientRect(); return {v:t.textContent, l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,h:r.height, tl:tr.left,tr:tr.right,tt:tr.top,tb:tr.bottom}; });
   const rc = s.getBoundingClientRect();
   return {l:sr.left,r:sr.right,w:sr.width, ticks, outL: Math.round(sr.left - ticks[0].l), outR: Math.round(ticks[ticks.length-1].r - sr.right)};
 });
 // tick overlaps within same scale and across
 out.tickOverlaps = [];
 const all = [...document.querySelectorAll('.log-form .lf-tick')].map(t=>{const r=t.getBoundingClientRect(); return {el:t,v:t.textContent,r};});
 for (let i=0;i<all.length;i++) for (let j=i+1;j<all.length;j++){ const a=all[i].r,b=all[j].r; const ox=Math.min(a.right,b.right)-Math.max(a.left,b.left); const oy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top); if(ox>0&&oy>0) out.tickOverlaps.push({a:all[i].v,b:all[j].v,ox:Math.round(ox),oy:Math.round(oy),same:all[i].el.parentElement===all[j].el.parentElement}); }
 // clipping ancestors for first/last ticks
 const first = document.querySelector('.log-form .lf-tick'); out.anc = [];
 let n = first.parentElement; while(n && n!==document.body){ const cs=getComputedStyle(n); const r=n.getBoundingClientRect(); out.anc.push({cls:String(n.className).slice(0,30), l:Math.round(r.left), r:Math.round(r.right), ox:cs.overflowX, oy:cs.overflowY}); n=n.parentElement; }
 out.planHash = location.hash;
 return out;
}"""
JS_TODAY = r"""() => {
 const out = {};
 const sc = [...document.querySelectorAll('.cc-sc')];
 out.scN = sc.length;
 out.scTag = sc.length ? sc[0].tagName + '|' + sc[0].className + '|' + (sc[0].getAttribute('aria-label')||'') + '|' + sc[0].onclick : '';
 out.sc = sc.map(b => { const r=b.getBoundingClientRect(); return {t:b.textContent.trim(), l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,h:r.height, dis:b.disabled}; });
 if (sc.length) { const cont = sc[0].parentElement; const cr=cont.getBoundingClientRect(); out.scCont = {cls:String(cont.className).slice(0,40), l:cr.left,r:cr.right,w:cr.width,sw:cont.scrollWidth,cw:cont.clientWidth, display:getComputedStyle(cont).display, gap:getComputedStyle(cont).gap, cols:getComputedStyle(cont).gridTemplateColumns}; out.scAllHeads = sc[0].closest('details')?.open; }
 // TH overflow in today
 out.th = [...document.querySelectorAll('#today th')].filter(t=>t.scrollWidth>t.clientWidth+1).map(t=>{const r=t.getBoundingClientRect(); return {t:t.textContent, sw:t.scrollWidth, cw:t.clientWidth, w:r.width, l:r.left, r:r.right};});
 // live sensor chip
 const chip = document.querySelector('.live-chip-sensor'); out.chip = chip ? {tag:chip.tagName, cls:chip.className, r: (()=>{const r=chip.getBoundingClientRect(); return [r.width,r.height]})()} : null;
 return out;
}"""
JS_RECORDS = r"""() => {
 const out = {svgs: []};
 for (const s of document.querySelectorAll('section[data-view="records"] svg')) {
   const r = s.getBoundingClientRect(); const p = s.parentElement; const pr = p.getBoundingClientRect();
   const cs = getComputedStyle(s);
   if (s.scrollWidth > s.clientWidth + 2 || r.width > pr.width + 2 || r.right > pr.right + 2) {
     out.svgs.push({cls: s.getAttribute('class'), w:Math.round(r.width), h:Math.round(r.height), sw:s.scrollWidth, cw:s.clientWidth, l:Math.round(r.left), r:Math.round(r.right), pl:Math.round(pr.left), pr:Math.round(pr.right), pcls:String(p.className).slice(0,30), pov:getComputedStyle(p).overflow, viewBox:s.getAttribute('viewBox')});
   }
 }
 return out;
}"""
JS_LAB = r"""() => {
 const out = [];
 for (const el of document.querySelectorAll('section[data-view="lab"] a, section[data-view="lab"] button, section[data-view="lab"] summary')) {
   const r = el.getBoundingClientRect(); if (!r.width||!r.height) continue;
   if (r.width >= 44 && r.height >= 44) { const cx=r.left+r.width/2, cy=r.top+r.height/2; if (cy<0||cy>innerHeight) continue; const e=document.elementFromPoint(cx,cy); if (e!==el && !el.contains(e)) out.push({tag:el.tagName, cls:String(el.className).slice(0,30), t:el.textContent.trim().slice(0,20), w:Math.round(r.width), h:Math.round(r.height), hit: e ? e.tagName+'.'+String(e.className).slice(0,20) : null, href:el.getAttribute('href')}); }
 }
 return out;
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res = {}
    for w,h,mob,fn,js,st in [(390,844,True,'mobile.html',JS_PLAN,'plan'),(768,1024,False,'desktop.html',JS_PLAN,'plan'),(1280,800,False,'desktop.html',JS_PLAN,'plan'),(1024,768,False,'desktop.html',JS_PLAN,'plan'),(1180,800,False,'desktop.html',JS_PLAN,'plan'),(1366,800,False,'desktop.html',JS_PLAN,'plan'),
                              (390,844,True,'mobile.html',JS_TODAY,'today'),(768,1024,False,'desktop.html',JS_TODAY,'today'),(1280,800,False,'desktop.html',JS_TODAY,'today'),
                              (768,1024,False,'desktop.html',JS_RECORDS,'records'),(390,844,True,'mobile.html',JS_RECORDS,'records'),
                              (390,844,True,'mobile.html',JS_LAB,'lab')]:
        ctx, pg, errs = T.open_page(br, BASE, fn, '#'+st, viewport=(w,h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1800)
        if st == 'plan':
            pg.evaluate("()=>{ const b=document.querySelector('#tabPlan, [data-tab=\"plan\"]'); if(b) b.click(); }")
            pg.wait_for_timeout(300)
        key = f'{w}:{st}'
        v0 = pg.evaluate(js); res[key] = json.loads(v0) if isinstance(v0,str) else v0
        if st == 'plan' or st=='records' or st=='today':
            pg.screenshot(path=str(OUT / f'meas_{TAG}_{w}_{st}.png'))
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / f'measure_{TAG}.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for k,v in res.items():
    print('=====', k)
    print(json.dumps(v, ensure_ascii=False)[:2500])
