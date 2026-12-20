#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 후보4 — 데스크톱 입력 높이 · 날짜/시각 초점 · 빈 상태 · 화면별 제목 후보."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # 1) 1280 input/select heights across screens
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    agg = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(620 if st not in ('live','skymap','sites','spacearchive','news','board') else 1000)
        for i in J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
           const out=[]; vis.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]), select').forEach(e=>{
             if(e.closest('[hidden]')) return; const r=e.getBoundingClientRect(); if(r.width<4||r.height<4) return; const cs=getComputedStyle(e); if(cs.visibility==='hidden') return;
             if(e.closest('.search-box')||e.closest('.ms-search')) return;
             out.push([e.tagName, e.id||(e.className||'').toString().slice(0,18), Math.round(r.height), Math.round(r.width), e.type||'']);
           }); return JSON.stringify(out); }""")):
            k = (i[0], i[1]); agg.setdefault(k, {'h': i[2], 'w': i[3], 'type': i[4], 'st': set()})['st'].add(st)
    print('== 1280 inputs <44', flush=True)
    for k, v in sorted(agg.items(), key=lambda x: x[1]['h']):
        if v['h'] < 44: print('  ', k, v['h'], 'x', v['w'], v['type'], sorted(v['st'])[:4], flush=True)
    print('  total input kinds', len(agg), flush=True)
    # ms-search container height
    pg.evaluate("()=>{location.hash='#mysky';}"); pg.wait_for_timeout(800)
    print('== mysky search', pg.evaluate("""()=>{ const l=document.querySelector('.ms-search'); const i=document.getElementById('msSearch'); if(!l) return null; const lr=l.getBoundingClientRect(); const ir=i.getBoundingClientRect(); const lcs=getComputedStyle(l); return JSON.stringify({label:[Math.round(lr.width),Math.round(lr.height),lcs.padding,lcs.borderWidth], input:[Math.round(ir.width),Math.round(ir.height)]}); }"""), flush=True)
    # date input keyboard focus
    pg.evaluate("()=>{location.hash='#today';}"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=document.getElementById('btnGeo')||document.querySelector('#today button'); }")
    pg.evaluate("()=>{ document.getElementById('dateInput').focus(); }")
    print('== date focus', pg.evaluate("""()=>{ const i=document.getElementById('dateInput'); const cs=getComputedStyle(i); return JSON.stringify({fv:i.matches(':focus-visible'), focus:i.matches(':focus'), os:cs.outlineStyle, ow:cs.outlineWidth, bc:cs.borderColor, sh:cs.boxShadow}); }"""), flush=True)
    pg.evaluate("()=>{ document.getElementById('timeInput').focus(); }")
    print('== time focus', pg.evaluate("""()=>{ const i=document.getElementById('timeInput'); const cs=getComputedStyle(i); return JSON.stringify({fv:i.matches(':focus-visible'), focus:i.matches(':focus'), os:cs.outlineStyle, ow:cs.outlineWidth, bc:cs.borderColor, sh:cs.boxShadow}); }"""), flush=True)
    # Tab keyboard to dateInput — simulate from previous focus
    pg.evaluate("()=>{ document.getElementById('regionSelect')?.focus(); }")
    ctx.close()

    # 2) empty states
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.fill('#searchInput', 'ㅇㅇㅇㅇ없는천체'); pg.wait_for_timeout(400)
    print('== catalog empty', pg.evaluate("()=>{const e=document.querySelector('#catalogList, #catalogGrid, .obj-grid, #catalogBody'); return JSON.stringify({txt: (document.querySelector('#catalog .empty, #catalog .no-result, #catalogBody')?.innerText||'').replace(/\\s+/g,' ').slice(0,160)});}"), flush=True)
    # screenshot
    pg.screenshot(path='/workspace/screenshots/v3213/probe_catalog_empty_390.png')
    pg.evaluate("()=>{location.hash='#glossary';}"); pg.wait_for_timeout(800)
    pg.fill('#glossSearch', 'ㅇㅇㅇㅇ없는용어'); pg.wait_for_timeout(400)
    print('== glossary empty', pg.evaluate("()=>(document.querySelector('#glossary .empty, #glossList, #glossary')?.innerText||'').replace(/\\s+/g,' ').slice(0,200)"), flush=True)
    pg.screenshot(path='/workspace/screenshots/v3213/probe_glossary_empty_390.png')
    pg.evaluate("()=>{location.hash='#mysky';}"); pg.wait_for_timeout(800)
    pg.fill('#msSearch', 'ㅇㅇㅇㅇ없는사진'); pg.wait_for_timeout(400)
    print('== mysky empty', pg.evaluate("()=>(document.querySelector('#msGrid')?.innerText||'').replace(/\\s+/g,' ').slice(0,200)"), flush=True)
    pg.screenshot(path='/workspace/screenshots/v3213/probe_mysky_empty_390.png')
    pg.evaluate("()=>{location.hash='#board';}"); pg.wait_for_timeout(900)
    print('== board search input', pg.evaluate("""()=>{ const i=document.querySelector('#bdSearch') || document.querySelector('#board input[type=search]'); if(!i) return null; const r=i.getBoundingClientRect(); const p=i.parentElement; const pr=p.getBoundingClientRect(); return JSON.stringify({id:i.id, w:Math.round(r.width), h:Math.round(r.height), pcls:(p.className||'').slice(0,20), ph:Math.round(pr.height)}); }"""), flush=True)
    ctx.close()

    # 3) candidate title labels per state: active hub tab text + section head
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(500 if st not in ('live','skymap','sites','spacearchive','news','board') else 800)
        print('LABEL', st, pg.evaluate("""()=>{ const v=window.__views.current(), t=window.__views.tab(); const sec=document.querySelector('section[data-view="'+v+'"]');
           const panel=sec.querySelector('[data-panel="'+t+'"]') || sec; const h=panel.querySelector('.section-head h2, .hero-head h1, h2');
           const tab=sec.querySelector('.hub-tab.is-active');
           return JSON.stringify({view:v, tab:t, h: h?(h.innerText||'').replace(/\\s+/g,' ').trim().slice(0,40):null, tabText: tab?tab.innerText.replace(/\\s+/g,' ').trim():null, nav: (document.querySelector('.main-nav .nav-link.is-active')?.innerText||'').trim()}); }"""), flush=True)
    ctx.close()
    br.close()
print('DONE probe4')
