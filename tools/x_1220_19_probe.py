#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 실서버 구조·접근성·디자인 실측 (19시 회차 후보 찾기)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)

    # 1) landmarks / skip link / nav aria-current
    print('== landmark 390', flush=True)
    print(pg.evaluate("""() => JSON.stringify({
      lang: document.documentElement.lang,
      main: document.querySelectorAll('main').length,
      header: document.querySelectorAll('header').length,
      nav: [...document.querySelectorAll('nav')].map(n => [n.id || n.className.slice(0,20), n.getAttribute('aria-label')]),
      skip: [...document.querySelectorAll('a')].filter(a => (a.innerText||'').includes('건너뛰기')).map(a => a.outerHTML.slice(0,120)),
      current: [...document.querySelectorAll('#tabBar [aria-current], #tabBar .is-active, #mainNav a, .nav-link')].slice(0,8).map(a => [a.tagName, (a.innerText||'').trim().slice(0,10), a.getAttribute('aria-current'), a.className.slice(0,30)]),
      h1: [...document.querySelectorAll('h1')].map(h => [h.innerText.trim().slice(0,20), h.getBoundingClientRect().height]),
      sectionLabel: [...document.querySelectorAll('section[data-view]')].slice(0,4).map(s => [s.id, s.getAttribute('aria-labelledby'), s.getAttribute('aria-label'), !!s.querySelector('h2')]),
    })""", ), flush=True)

    # 2) per-screen heading outline + images alt + buttons without name
    STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
    out = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
        out[st] = J(pg.evaluate("""() => {
          const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden); if(!vis) return '{}';
          const heads = [...vis.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => !h.closest('[hidden]') && h.getClientRects().length).map(h => h.tagName + ':' + (h.innerText||'').replace(/\\s+/g,' ').trim().slice(0,30));
          const imgs = [...vis.querySelectorAll('img')].filter(i => !i.closest('[hidden]') && i.getClientRects().length).map(i => ({src:(i.getAttribute('src')||'').slice(-30), alt:i.getAttribute('alt'), has: i.hasAttribute('alt'), dalt:i.getAttribute('alt')===''}));
          const noAlt = imgs.filter(i => !i.has);
          const emptyAltDeco = imgs.filter(i => i.has && i.dalt).length;
          const noName = [...vis.querySelectorAll('button, a[href], [role=button]')].filter(e => !e.closest('[hidden]') && e.getClientRects().length && !(e.innerText||'').trim() && !e.getAttribute('aria-label') && !e.getAttribute('title') && !e.querySelector('img[alt]')).map(e => [e.tagName, e.id || (e.className||'').toString().slice(0,24)]);
          const unlabeled = [...vis.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea')].filter(e => !e.closest('[hidden]') && e.getClientRects().length && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby') && !e.labels?.length && !e.getAttribute('placeholder')).map(e => [e.tagName, e.id || (e.className||'').toString().slice(0,24), e.type]);
          const ariaCur = [...document.querySelectorAll('#tabBar .tab-item, #mainNav a')].filter(e => (e.getAttribute('aria-current')||'')!=='' || e.classList.contains('is-active') || e.classList.contains('active')).map(e => [(e.innerText||'').trim().slice(0,8), e.getAttribute('aria-current'), e.classList.contains('active')||e.classList.contains('is-active')]);
          return JSON.stringify({heads: heads.slice(0,10), imgs: imgs.length, noAlt: noAlt.slice(0,3), deco: emptyAltDeco, noName: noName.slice(0,3), unlabeled: unlabeled.slice(0,3)});
        }"""))
    for st, v in out.items():
        if v.get('noAlt') or v.get('noName') or v.get('unlabeled'):
            print('ISSUE', st, json.dumps({k:v[k] for k in ('noAlt','noName','unlabeled')}, ensure_ascii=False), flush=True)
    print('== heads today', json.dumps(out['today'].get('heads'), ensure_ascii=False), flush=True)
    print('== heads records', json.dumps(out['records'].get('heads'), ensure_ascii=False), flush=True)
    print('== imgs today', out['today'].get('imgs'), 'noAlt', out['today'].get('noAlt'), 'deco', out['today'].get('deco'), flush=True)
    print('== aria-current', pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#tabBar .tab-item, #mainNav a')].slice(0,10).map(e => [(e.innerText||'').trim().slice(0,8), e.getAttribute('aria-current'), e.className.slice(0,26)]))"""), flush=True)

    # 3) view change: focus / announcement
    pg.evaluate("()=>{ document.querySelectorAll('#mainNav a, #tabBar .tab-item')[0].focus(); }")
    print('== views.js route hooks', flush=True)
    print(pg.evaluate("""()=>JSON.stringify({ hasViews: !!window.__views, focusAfterNav: null })"""), flush=True)
    pg.evaluate("()=>{ location.hash='#calendar'; }"); pg.wait_for_timeout(500)
    print('== after hash change activeElement', pg.evaluate("()=>{const a=document.activeElement; return a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,20);}"), flush=True)
    print('== aria-live regions', pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('[aria-live]')].map(e => [e.id || (e.className||'').toString().slice(0,20), e.getAttribute('aria-live'), e.getAttribute('role')]))"""), flush=True)

    # 4) search inputs geometry desktop
    ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for st, sel in [('catalog', '#catSearch, #catalog input[placeholder*="검색"], #catalog input[type=search]'), ('glossary', '#glossary input[type=search], #glossary input[placeholder*="검색"]'), ('mysky', '#mysky input[placeholder*="검색"], #photoSearch')]:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(800)
        print('== search', st, pg.evaluate("""(sel) => JSON.stringify([...document.querySelectorAll(sel)].slice(0,3).map(e => {
            const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); const p = e.parentElement; const pr = p.getBoundingClientRect(); const pcs = getComputedStyle(p);
            return {id:e.id, cls:(e.className||'').toString().slice(0,24), w:Math.round(r.width), h:Math.round(r.height), fs:cs.fontSize, pad:cs.padding, border:cs.borderWidth, pcls:(p.className||'').toString().slice(0,24), ph:Math.round(pr.height), ppad:pcs.padding};
        }))""", sel), flush=True)
    # 5) link-btn & inline-link geometry, and guide/plan details
    for st, sel in [('today', '.link-btn'), ('guide', '.inline-link'), ('plan', '#btnPrintPlan')]:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(800)
        print('== smallbtn', st, pg.evaluate("""(sel) => JSON.stringify([...document.querySelectorAll(sel)].slice(0,3).map(e => { const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return {tag:e.tagName, t:(e.innerText||'').slice(0,16), w:Math.round(r.width), h:Math.round(r.height), fs:cs.fontSize, pad:cs.padding, disp:cs.display}; }))""", sel), flush=True)
    # 6) dialog / aria-modal / focus trap info in open modals
    ctx.close()
    br.close()
print('DONE probe')
