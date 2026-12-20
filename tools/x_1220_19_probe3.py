#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 후보3 — 초점 표시 · 건너뛰기 링크 · 문서 제목 · 화면 전환 모션 · 숫자 정렬 · line-height · lab a."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    print('== title per view', flush=True)
    for st in ['today', 'calendar', 'catalog', 'guide', 'notices', 'live']:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(450)
        print('  ', st, repr(pg.evaluate("document.title")), flush=True)

    print('== skip link', flush=True)
    pg.evaluate("()=>{location.hash='#calendar';}"); pg.wait_for_timeout(500)
    sk = pg.evaluate("""()=>{ const a=document.querySelector('.skip-link'); if(!a) return null; const r=a.getBoundingClientRect(); const cs=getComputedStyle(a);
       return {href:a.getAttribute('href'), text:a.innerText, top:Math.round(r.top), h:Math.round(r.height), pos:cs.position, left:Math.round(r.left)}; }""")
    print('  ', json.dumps(sk, ensure_ascii=False), flush=True)
    pg.evaluate("()=>location.hash='#calendar'"); pg.wait_for_timeout(300)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(500)
    print('   after skip link from calendar ->', pg.evaluate("()=>JSON.stringify({hash:location.hash, view:window.__views.current(), tab:window.__views.tab(), active:document.activeElement.tagName+'#'+document.activeElement.id})"), flush=True)

    # main element
    print('== main', pg.evaluate("()=>{const m=document.querySelector('main'); return m? JSON.stringify({id:m.id, cls:m.className, tab:m.tabIndex}):'none'}"), flush=True)

    print('== view animation', flush=True)
    pg.evaluate("()=>{location.hash='#today';}"); pg.wait_for_timeout(400)
    pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(60)
    print('  section anim', pg.evaluate("()=>{const s=document.querySelector('section[data-view]:not([hidden])'); const cs=getComputedStyle(s); return cs.animationName+' '+cs.animationDuration; }"), flush=True)
    pg.evaluate("()=>{location.hash='#guide';}"); pg.wait_for_timeout(300)
    print('  panel anim', pg.evaluate("()=>{const s=document.querySelector('.hub-panel.is-active'); const cs=getComputedStyle(s); return cs.animationName+' '+cs.animationDuration; }"), flush=True)

    print('== line-height / body typography', pg.evaluate("""()=>{ const p=document.querySelector('#guide p:not([hidden])') || document.querySelector('p'); const cs=getComputedStyle(p); const b=getComputedStyle(document.body); return JSON.stringify({pLH:cs.lineHeight, pFS:cs.fontSize, bodyFS:b.fontSize, bodyLH:b.lineHeight, ff:b.fontFamily.slice(0,50)}); }"""), flush=True)

    print('== lab <a>', pg.evaluate("""()=>{ const a=document.querySelector('#lab a[href="#science"]'); if(!a) return 'none'; const chain=[]; let n=a; while(n && n!==document.body){ const cs=getComputedStyle(n); chain.push([n.tagName, (n.className||'').toString().slice(0,20), cs.display, cs.visibility, n.hidden]); if(n.classList.contains('result')||n.classList.contains('sim')) break; n=n.parentElement; } return JSON.stringify({html:a.outerHTML.slice(0,200), parent:a.parentElement.outerHTML.slice(0,200), chain}); }"""), flush=True)

    # tabular nums on numeric cells
    pg.evaluate("()=>{location.hash='#today';}"); pg.wait_for_timeout(800)
    print('== numeric cells', pg.evaluate("""()=>{ const q=(sel)=>[...document.querySelectorAll(sel)].filter(e=>!e.closest('[hidden]')&&e.getClientRects().length).slice(0,2).map(e=>{const cs=getComputedStyle(e); return [sel, cs.fontVariantNumeric, (e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24)];});
      return JSON.stringify([...q('.planet-table td'), ...q('.hour-table td, table td'), ...q('.skc-day'), ...q('.hero-score, .score-num, [id*=Score]')]); }"""), flush=True)

    # focus-visible probe: Tab through first N stops of some screens
    ctx.close()
    for w,h,mob,path in [(390,844,True,'mobile.html'), (1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ['today', 'guide', 'calendar', 'catalog']:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(750)
            pg.evaluate("()=>{ try{ document.activeElement.blur(); }catch(e){} }")
            bad = []; n = 0
            for _ in range(28):
                pg.keyboard.press('Tab'); pg.wait_for_timeout(25); n += 1
                r = J(pg.evaluate("""()=>{ const a=document.activeElement; if(!a||a===document.body) return JSON.stringify({none:true});
                   const cs=getComputedStyle(a); const r=a.getBoundingClientRect();
                   const outline = cs.outlineStyle!=='none' && parseFloat(cs.outlineWidth)>0;
                   const shadow = cs.boxShadow && cs.boxShadow!=='none';
                   const bgchg = cs.backgroundColor && cs.backgroundColor!=='rgba(0, 0, 0, 0)';
                   return JSON.stringify({tag:a.tagName, id:a.id, cls:(a.className||'').toString().slice(0,24), t:(a.innerText||a.getAttribute('aria-label')||a.getAttribute('placeholder')||'').replace(/\\s+/g,' ').trim().slice(0,16), outline, ow:cs.outlineWidth, os:cs.outlineStyle, shadow, fv: a.matches(':focus-visible'), vis:!!(r.width&&r.height)}); }"""))
                if r.get('none') or not r.get('vis'): break
                if not (r['outline'] or r['shadow']):
                    bad.append({'k': r['tag']+'#'+r['id']+'.'+r['cls'], 't': r['t'], 'fv': r['fv'], 'os': r['os'], 'ow': r['ow']})
            print('FOCUS %d %s — stops %d · no-indicator %d' % (w, st, n, len(bad)), json.dumps(bad[:6], ensure_ascii=False), flush=True)
        ctx.close()
    br.close()
print('DONE probe3')
