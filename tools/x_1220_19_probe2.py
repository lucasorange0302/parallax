#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 후보2 — 작은 조작 전수 · 검색칸 높이 · 모달 role · 폼 라벨 · 홈 제목."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

SMALL = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  vis.querySelectorAll('button, a[href], [role=button], summary, input:not([type=hidden]), select, textarea, [tabindex="0"]').forEach(e=>{
    if(e.closest('[hidden]')||e.closest('svg')) return;
    const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) return;
    if(e.closest('.search-box') && e.tagName==='INPUT') return; // container measured instead
    if(e.matches('input[type=checkbox],input[type=radio]')) return;
    if(r.height < 24 || r.width < 24) out.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,28), id:e.id, w:Math.round(r.width), h:Math.round(r.height), t:(e.innerText||e.getAttribute('aria-label')||e.getAttribute('placeholder')||'').replace(/\s+/g,' ').trim().slice(0,18), inP: !!e.closest('p,li,span,label')});
  });
  // containers of search
  vis.querySelectorAll('.search-box').forEach(e=>{ if(e.closest('[hidden]')) return; const r=e.getBoundingClientRect(); if(r.width<2) return; out.push({tag:'DIV', cls:'search-box('+e.className+')', w:Math.round(r.width), h:Math.round(r.height), t:'search-box'}); });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,path in [(390,844,True,'mobile.html'), (768,1024,False,'desktop.html'), (1024,768,False,'desktop.html'), (1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','board') else 1000)
            for i in J(pg.evaluate(SMALL)):
                k = (i['tag'], i.get('cls','')[:22], i.get('t',''))
                if k not in agg: agg[k] = {**i, 'st': [st]}
                elif st not in agg[k]['st']: agg[k]['st'].append(st)
        print('== SMALL %d' % w, flush=True)
        for v in sorted(agg.values(), key=lambda x: (x['h'], x['w'])):
            if v.get('cls','').startswith('search-box'): print('  SEARCH', v['cls'], v['w'], 'x', v['h'], v['st'], flush=True); continue
            print('  %s .%s %dx%d "%s" [%s]%s' % (v['tag'], v.get('cls',''), v['w'], v['h'], v.get('t',''), ','.join(v['st'][:3]), ' inline' if v.get('inP') else ''), flush=True)
        ctx.close()

    # lab <a> without name
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('== lab nameless a', pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#lab a')].filter(e => !(e.innerText||'').trim() && !e.getAttribute('aria-label')).map(e => e.outerHTML.slice(0,260)))"""), flush=True)
    ctx.close()

    # modal/dialog roles: auth, gallery, board write, feedback, licenses, manual, quiz, records detail, sky info
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('== role dialog elements', pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('[role=dialog], dialog, [aria-modal]')].map(e => [e.id || (e.className||'').toString().slice(0,24), e.getAttribute('role'), e.getAttribute('aria-modal'), e.getAttribute('aria-labelledby'), e.getAttribute('aria-label'), e.hidden]))"""), flush=True)
    # auth open
    pg.evaluate("()=>{ try{ Auth.open('login'); }catch(e){ window.__e=String(e); } }"); pg.wait_for_timeout(600)
    print('== auth modal', pg.evaluate("""()=>JSON.stringify({err:window.__e||null, vis: [...document.querySelectorAll('.modal, [id*=auth], [id*=au]')].filter(e=>e.getBoundingClientRect().height>10 && !e.hidden).slice(0,4).map(e=>[e.id, e.getAttribute('role'), e.getAttribute('aria-modal'), e.getAttribute('aria-labelledby')])})"""), flush=True)
    print('== auth form labels', pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#auForm input, #auEmail, #auPass, #auNick')].slice(0,6).map(e=>[e.id, e.type, !!e.labels?.length, e.getAttribute('aria-label'), e.getAttribute('aria-describedby'), e.getAttribute('autocomplete')]))"""), flush=True)
    ctx.close()
    br.close()
print('DONE probe2')
