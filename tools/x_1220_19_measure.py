#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.213 before/after 실측 — 건너뛰기 링크 · 화면 제목/알림 · 검색칸 초점 · 입력/검색 44px · 문구 길이 · 레드라이트 테마색."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3213'); OUT.mkdir(parents=True, exist_ok=True)
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
res = {'base': BASE, 'tag': TAG}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # A. skip link · title · announce (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    A = {}
    A['titles'] = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(480 if st not in ('live','skymap','sites','spacearchive','news','board') else 800)
        A['titles'][st] = pg.evaluate("document.title")
    A['announce'] = pg.evaluate("()=>{const e=document.getElementById('viewAnnounce'); return e?{txt:e.textContent, live:e.getAttribute('aria-live'), role:e.getAttribute('role'), w:e.getBoundingClientRect().width, h:e.getBoundingClientRect().height, clip:getComputedStyle(e).clipPath}:null;}")
    A['skip'] = pg.evaluate("()=>{const a=document.querySelector('.skip-link'); return a?{href:a.getAttribute('href'), text:a.innerText}:null;}")
    pg.evaluate("()=>{location.hash='#calendar';}"); pg.wait_for_timeout(600)
    before_view = pg.evaluate("()=>[window.__views.current(), window.__views.tab(), location.hash]")
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    A['skipFromCalendar'] = {'before': before_view, 'after': pg.evaluate("()=>{const a=document.activeElement; return {view:window.__views.current(), tab:window.__views.tab(), hash:location.hash, active:a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,20), outline:getComputedStyle(a).outlineStyle+' '+getComputedStyle(a).outlineWidth, scrollY:Math.round(window.scrollY)};}")}
    # skip from notices too
    pg.evaluate("()=>{location.hash='#notices';}"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(500)
    A['skipFromNotices'] = pg.evaluate("()=>{const a=document.activeElement; return {view:window.__views.current(), tab:window.__views.tab(), hash:location.hash, active:a.tagName+'#'+a.id};}")
    res['A'] = A
    print('A titles', json.dumps({k: A['titles'][k] for k in ('today','calendar','catalog','notices')}, ensure_ascii=False), flush=True)
    print('A announce', json.dumps(A['announce'], ensure_ascii=False), flush=True)
    print('A skip', json.dumps(A['skip'], ensure_ascii=False), 'fromCalendar', json.dumps(A['skipFromCalendar'], ensure_ascii=False), 'fromNotices', json.dumps(A['skipFromNotices'], ensure_ascii=False), flush=True)
    ctx.close()

    # B. search focus (390 + 1280)
    B = {}
    for w,h,mob,path in [(390,844,True,'mobile.html'), (1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        items = {}
        for st, sel, box in [('catalog','#searchInput','.search-box'), ('learn','#glossarySearch','.search-box'), ('glossary','#glossSearch','.search-box'),
                             ('board','#bdQ','.bd-search'), ('mysky','#msSearch','.ms-search'), ('spacearchive','#saQ','.sa-search'),
                             ('notices','#ntQuery','.nt-search'), ('learn','#luSearch','.lu-search')]:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(760 if st not in ('spacearchive','notices','board') else 1000)
            pg.evaluate("()=>{ try{document.activeElement.blur();}catch(e){} }"); pg.wait_for_timeout(60)
            el = pg.evaluate("(sel)=>!!document.querySelector(sel) && !!document.querySelector(sel).getClientRects().length", sel)
            if not el: continue
            pre = J(pg.evaluate("""([sel,box])=>{ const i=document.querySelector(sel); const b=i.closest(box)||i.parentElement; const ics=getComputedStyle(i); const bcs=getComputedStyle(b);
                return JSON.stringify({iout:ics.outlineStyle+' '+ics.outlineWidth, ibc:ics.borderColor, bbc:bcs.borderColor, bsh:bcs.boxShadow, bw:Math.round(b.getBoundingClientRect().width), bh:Math.round(b.getBoundingClientRect().height), ih:Math.round(i.getBoundingClientRect().height)}); }""", [sel, box]))
            pg.evaluate("(sel)=>{ document.querySelector(sel).focus(); }", sel); pg.wait_for_timeout(120)
            post = J(pg.evaluate("""([sel,box])=>{ const i=document.querySelector(sel); const b=i.closest(box)||i.parentElement; const ics=getComputedStyle(i); const bcs=getComputedStyle(b); const a=document.activeElement;
                return JSON.stringify({focus:a===i, fv:i.matches(':focus-visible'), iout:ics.outlineStyle+' '+ics.outlineWidth+' '+ics.outlineColor, ibc:ics.borderColor, bbc:bcs.borderColor, bsh:bcs.boxShadow}); }""", [sel, box]))
            items[sel] = {'pre': pre, 'post': post}
            pg.evaluate("()=>{ try{document.activeElement.blur();}catch(e){} }")
        B[w] = items
        print('B focus', w, json.dumps({k:(v['pre']['iout'], v['pre']['bbc'], v['post']['iout'], v['post']['bbc']) for k,v in items.items()}, ensure_ascii=False), flush=True)
        ctx.close()
    res['B'] = B

    # C. input/select/search heights across 20 screens
    C = {}
    for w,h,mob,path in [(390,844,True,'mobile.html'), (768,1024,False,'desktop.html'), (1024,768,False,'desktop.html'), (1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}; small = {}; ctrl = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','board') else 980)
            d = J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
              const out=[];
              vis.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]), select').forEach(e=>{
                if(e.closest('[hidden]')) return; const r=e.getBoundingClientRect(); if(r.width<4||r.height<4) return; const cs=getComputedStyle(e); if(cs.visibility==='hidden') return;
                out.push({k:(e.id||e.tagName+'.'+(e.className||'').toString().slice(0,16)), h:Math.round(r.height*10)/10, inSearch: !!(e.closest('.search-box')||e.closest('.ms-search')||e.closest('.bd-search')||e.closest('.nt-search')||e.closest('.sa-search'))});
              });
              vis.querySelectorAll('.search-box, .ms-search, .bd-search, .nt-search, .sa-search, .link-btn').forEach(b=>{
                if(b.closest('[hidden]')) return; const r=b.getBoundingClientRect(); if(r.width<4||r.height<4) return;
                if(b.classList.contains('link-btn') && !b.id) return;
                out.push({k:'.'+(b.className||'').toString().trim().split(/\s+/).join('.')+(b.id?'#'+b.id:''), h:Math.round(r.height*10)/10, box:true});
              });
              return JSON.stringify(out); }"""))
            for it in d:
                k = it['k']
                agg.setdefault(k, {'h': it['h'], 'st': set(), 'inSearch': it.get('inSearch'), 'box': it.get('box')})['st'].add(st)
        for k, v in agg.items():
            if v['h'] < 43.5: small[k] = {'h': v['h'], 'st': sorted(v['st'])[:4], 'inSearch': v.get('inSearch'), 'box': v.get('box')}
        C[w] = {'kinds': len(agg), 'below44': small, 'nBelow': len(small)}
        print('C heights %d — kinds %d · below44 %d %s' % (w, len(agg), len(small), json.dumps(small, ensure_ascii=False)[:600]), flush=True)
        ctx.close()
    res['C'] = C

    # D. copy lengths (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    D = {}
    def grab(st, needle):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(800 if st not in ('spacearchive','notices','sites') else 1050)
        return pg.evaluate("""(n)=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return null;
            const els=[...vis.querySelectorAll('p, .mn-lic-lead')].filter(e=>!e.closest('[hidden]') && (e.innerText||'').replace(/\\s+/g,' ').includes(n));
            return els.length? els[0].innerText.replace(/\\s+/g,' ').trim() : null; }""", needle)
    for k, st, needle in [
        ('g-twilight','guide','오늘 일몰과'), ('g-moon','guide','달은 가장 밝고'), ('g-planet','guide','행성은 원반'),
        ('g-wrap','guide','오리온'), ('g-red','guide','어둠에 눈'), ('g-mat','guide','돗자리'), ('g-log','guide','관측 로그'), ('g-stack','guide','같은 구도를'),
        ('m-lic-lead','manual','패럴랙스는 비상업적 학습')]:
        D[k] = grab(st, needle)
    res['D'] = D
    print('D copy', json.dumps({k:(len(v) if v else None) for k,v in D.items()}, ensure_ascii=False), 'TOTAL', sum(len(v) for v in D.values() if v), flush=True)
    ctx.close()

    # E. redlight theme-color (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    tc0 = pg.evaluate("()=>{const m=document.querySelector('meta[name=theme-color]'); return m?m.content:null;}")
    pg.evaluate("()=>{ const b=document.getElementById('btnRed'); if(b) b.click(); }"); pg.wait_for_timeout(350)
    tc1 = pg.evaluate("()=>{const m=document.querySelector('meta[name=theme-color]'); return m?m.content:null;}")
    sel = pg.evaluate("()=>{ const cs=getComputedStyle(document.documentElement, '::selection'); return cs.backgroundColor; }")
    res['E'] = {'themeNormal': tc0, 'themeRed': tc1, 'red': pg.evaluate("()=>document.body.classList.contains('red')"), 'selection': sel}
    print('E red', json.dumps(res['E'], ensure_ascii=False), flush=True)
    ctx.close()
    br.close()
    if SRV: SRV.shutdown()

(OUT / ('measure_%s.json' % TAG)).write_bytes(json.dumps(res, ensure_ascii=False, indent=1).encode('utf-8', 'ignore'))
print('DONE', TAG)
