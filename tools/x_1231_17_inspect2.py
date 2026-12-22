#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 조사 2 — cc-sc 점수 눈금·표 머리·라이브 슬라이더."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3231')

SCORE = r"""() => {
  const out = [];
  document.querySelectorAll('button.cc-sc, .cc-sc').forEach(el => {
    const r = el.getBoundingClientRect(); if (!r.width) return;
    const cs = getComputedStyle(el); const p = el.parentElement;
    const pr = p.getBoundingClientRect();
    out.push({tag: el.tagName, cls: el.className, t: (el.innerText||'').trim(), w: Math.round(r.width), h: Math.round(r.height),
      x: Math.round(r.x), y: Math.round(r.y), pr: [Math.round(pr.width), Math.round(pr.height)], pcls: p.className,
      mw: cs.minWidth, pad: cs.padding, fs: cs.fontSize, title: el.getAttribute('title'), aria: el.getAttribute('aria-label')});
  });
  return JSON.stringify(out);
}"""

CARD = r"""() => {
  const el = document.querySelector('button.cc-sc') || document.querySelector('.cc-scores');
  if (!el) return 'none';
  let n = el; for (let i=0;i<5 && n.parentElement;i++) n = n.parentElement;
  return JSON.stringify({outer: n.outerHTML.slice(0, 2500)});
}"""

THCLIP = r"""() => {
  const th = [...document.querySelectorAll('th')].find(t => t.innerText.trim()==='출');
  if (!th) return 'none';
  const out = [];
  let n = th;
  while (n && n !== document.body) {
    const cs = getComputedStyle(n); const r = n.getBoundingClientRect();
    out.push({tag:n.tagName, cls:String(n.className).slice(0,40), ox:cs.overflowX, oy:cs.overflowY, sw:n.scrollWidth, cw:n.clientWidth, w:Math.round(r.width), x:Math.round(r.x)});
    n = n.parentElement;
  }
  return JSON.stringify(out.slice(0,8));
}"""

SLIDER = r"""() => {
  const out = [];
  document.querySelectorAll('.live-sliders input[type=range]').forEach(i => {
    const r = i.getBoundingClientRect(); if (!r.width) return;
    out.push({id:i.id, w:Math.round(r.width), h:Math.round(r.height), x:Math.round(r.x), y:Math.round(r.y)});
  });
  const box = document.querySelector('.live-sliders');
  const bcs = box ? getComputedStyle(box) : null;
  return JSON.stringify({sliders: out, box: box ? {cls:box.className, display:bcs.display, gtc:bcs.gridTemplateColumns, html: box.outerHTML.slice(0,600)} : null});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390 today score card
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== 390 scores', pg.evaluate(SCORE)[:3000])
    el = pg.query_selector('button.cc-sc')
    if el:
        el.scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / 'before_scores_390.png'))
    ctx.close()

    # 768 today table header
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== 768 TH ancestry', pg.evaluate(THCLIP))
    th = pg.query_selector('th')
    if th:
        th.scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / 'before_table_768.png'))
    ctx.close()

    # 768 live — find when sliders show up
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print('== 768 live sliders', pg.evaluate(SLIDER))
    # maybe open the live control panel
    for sel in ['#liveCtrlBtn', '#btnLiveCtrl', '[data-live-ctrl]', '#livePanelBtn', '.live-ctrl-toggle']:
        print(sel, pg.evaluate("(s)=>!!document.querySelector(s)", sel))
    print('== 768 live buttons', pg.evaluate("()=>[...document.querySelectorAll('#view-live button, section#live button, [data-view=live] button')].slice(0,25).map(b=>[b.id, b.className.slice(0,30), (b.innerText||'').trim().slice(0,16)])"))
    ctx.close()

    # 1280 live
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print('== 1280 live sliders', pg.evaluate(SLIDER))
    pg.evaluate("()=>{const e=document.querySelector('.live-sliders'); if(e) e.scrollIntoView({block:'center'});}")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'before_live_1280.png'))
    ctx.close()
    br.close()
