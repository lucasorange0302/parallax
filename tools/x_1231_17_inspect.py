#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 조사 — before 스캔에서 걸린 항목의 실제 DOM·스타일 확인."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

JS_TMPLAY = r"""() => {
  const b = document.querySelector('.tm-play'); if (!b) return 'none';
  const cs = getComputedStyle(b); const r = b.getBoundingClientRect();
  const pcs = getComputedStyle(b.parentElement);
  return JSON.stringify({cls:b.className, tag:b.tagName, html:b.outerHTML.slice(0,300), rect:[r.x,r.y,r.width,r.height],
    color:cs.color, bg:cs.backgroundColor, bgi:cs.backgroundImage, opacity:cs.opacity, fs:cs.fontSize,
    parent:{cls:b.parentElement.className, bg:pcs.backgroundColor, bgi:pcs.backgroundImage}});
}"""

JS_BROKEN = r"""() => [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src'))
  .map(i => ({src: i.getAttribute('src'), cls: i.className, id: i.id, parent: i.parentElement.className}))"""

JS_TODAY = r"""() => {
  const out = {};
  const sc = document.querySelector('.cc-sc'); 
  if (sc) { const r=sc.getBoundingClientRect(); const cs=getComputedStyle(sc);
    out.ccsc = {html: sc.outerHTML.slice(0,900), rect:[r.x,r.y,r.width,r.height], overflow:cs.overflowX,
      parent: sc.parentElement.className, parentRect: (()=>{const q=sc.parentElement.getBoundingClientRect(); return [q.x,q.y,q.width,q.height]})()};
    out.buttons = [...sc.querySelectorAll('button')].map(b=>{const q=b.getBoundingClientRect(); return {t:b.innerText, w:q.width,h:q.height, cls:b.className}}).slice(0,12);
  }
  const chip = document.querySelector('.live-chip-sensor');
  if (chip) { const p=chip.closest('button, a, [role=button]');
    out.chip = {html: chip.outerHTML.slice(0,300), parent: p ? {tag:p.tagName, cls:p.className, html:p.outerHTML.slice(0,300)} : null}; }
  return JSON.stringify(out);
}"""

JS_LAB_A = r"""() => {
  const links = [...document.querySelectorAll('#lab a')].filter(a=>{const r=a.getBoundingClientRect(); return r.width>=44 && !(a.innerText||'').trim();});
  return links.map(a=>{const r=a.getBoundingClientRect(); return {html:a.outerHTML.slice(0,400), rect:[r.x,r.y,r.width,r.height], name:a.getAttribute('aria-label'), title:a.getAttribute('title'),
    hit: (()=>{const cx=r.left+r.width/2, cy=r.top+r.height/2; const e=document.elementFromPoint(cx,cy); return e ? e.tagName+'.'+e.className : null;})()};});
}"""

JS_TH = r"""() => {
  const out=[];
  document.querySelectorAll('th').forEach(th=>{
    if (th.scrollWidth > th.clientWidth + 1) {
      const cs=getComputedStyle(th);
      out.push({t:th.innerText.trim(), sw:th.scrollWidth, cw:th.clientWidth, html:th.outerHTML.slice(0,240), ws:cs.whiteSpace, pad:cs.padding, fs:cs.fontSize, oy:cs.overflowY});
    }
  });
  return out.slice(0,10);
}"""

JS_LIVE = r"""() => {
  const f = document.querySelector('.live-field'); if(!f) return 'none';
  const inp = f.querySelector('input[type=range]'); const lab = f;
  const r=lab.getBoundingClientRect(), ir=inp.getBoundingClientRect();
  const cs=getComputedStyle(lab), ics=getComputedStyle(inp);
  return JSON.stringify({html:f.outerHTML.slice(0,500), lab:[r.x,r.y,r.width,r.height,cs.padding,cs.margin,cs.height], inp:[ir.x,ir.y,ir.width,ir.height,ics.height,ics.padding,ics.margin],
    parent: f.parentElement.className, grid: getComputedStyle(f.parentElement).gridTemplateColumns});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390 mobile: today, live, skymap, lab
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== 390 today broken imgs', pg.evaluate(JS_BROKEN))
    print('== 390 today', json.loads(pg.evaluate(JS_TODAY)))
    pg.evaluate("()=>{location.hash='#live'}"); pg.wait_for_timeout(900)
    print('== 390 live', pg.evaluate(JS_LIVE))
    pg.evaluate("()=>{location.hash='#skymap'}"); pg.wait_for_timeout(1200)
    print('== 390 skymap tmplay', pg.evaluate(JS_TMPLAY))
    pg.evaluate("()=>{location.hash='#lab'}"); pg.wait_for_timeout(900)
    print('== 390 lab unnamed a', pg.evaluate(JS_LAB_A))
    print('== 390 broken imgs on lab', pg.evaluate(JS_BROKEN))
    ctx.close()

    # 1280 desktop
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== 1280 skymap tmplay')
    pg.evaluate("()=>{location.hash='#skymap'}"); pg.wait_for_timeout(1200)
    print(pg.evaluate(JS_TMPLAY))
    pg.evaluate("()=>{location.hash='#live'}"); pg.wait_for_timeout(1000)
    print('== 1280 live', pg.evaluate(JS_LIVE))
    pg.evaluate("()=>{location.hash='#today'}"); pg.wait_for_timeout(900)
    print('== 1280 today TH', pg.evaluate(JS_TH))
    print('== 1280 broken', pg.evaluate(JS_BROKEN))
    pg.evaluate("()=>{location.hash='#spacearchive'}"); pg.wait_for_timeout(1100)
    print('== 1280 spacearchive broken', pg.evaluate(JS_BROKEN))
    ctx.close()

    # 768 tablet
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== 768 today TH', pg.evaluate(JS_TH))
    pg.evaluate("()=>{location.hash='#live'}"); pg.wait_for_timeout(1000)
    print('== 768 live', pg.evaluate(JS_LIVE))
    pg.evaluate("()=>{location.hash='#today'}"); pg.wait_for_timeout(900)
    ctx.close()
    br.close()
