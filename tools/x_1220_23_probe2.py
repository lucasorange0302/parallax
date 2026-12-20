#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    tabs = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(650)
        tabs[st] = J(pg.evaluate("""()=>JSON.stringify({tit:document.title, cur:[...document.querySelectorAll('#tabBar .tab-item')].map(a=>[a.innerText.trim().slice(0,6), a.getAttribute('aria-current')]), hub:[...document.querySelectorAll('.hub-tab.is-active, .hub-tab[aria-selected=true], .hub-tab[aria-current=true]')].map(a=>a.innerText.trim().replace(/\\s+/g,' ').slice(0,14)) })"""))
    print('TABS', json.dumps(tabs, ensure_ascii=False))
    for st in ('today','learn','live'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(1200 if st=='live' else 700)
        m = J(pg.evaluate("""()=>{const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const r=[];
          vis.querySelectorAll('[aria-pressed]').forEach(b=>{const r2=b.getBoundingClientRect(); if(r2.width<4||b.closest('[hidden]')) return;
            const on=b.getAttribute('aria-pressed')==='true'; const cls=(b.className||'').toString();
            const has=/is-on|is-active|active/.test(cls); if(on!==has) r.push({tag:b.tagName, cls:cls.slice(0,30), t:(b.innerText||'').trim().slice(0,18), pressed:on});});
          return JSON.stringify(r);}"""))
        print('MISMATCH', st, json.dumps(m, ensure_ascii=False)[:600])
    # live details
    pg.evaluate("()=>{location.hash='#live';}"); pg.wait_for_timeout(1400)
    print('SENS', json.dumps(J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>({t:b.innerText, cls:b.className, pressed:b.getAttribute('aria-pressed'), grp:b.parentElement.getAttribute('role'), lbl:b.parentElement.getAttribute('aria-label')})))""")), ensure_ascii=False))
    print('LB', json.dumps(J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>({t:b.innerText.trim().slice(0,14), cls:b.className, pressed:b.getAttribute('aria-pressed'), title:(b.title||'').slice(0,20)})))""")), ensure_ascii=False)[:900])
    ctx.close(); br.close()
