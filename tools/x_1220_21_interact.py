#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 4 — 탭/메뉴 화살표 이동 · 대화상자 초점 갇힘/복귀 · 소소한 상호작용."""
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
OUT = pathlib.Path('/workspace/screenshots/v3214'); OUT.mkdir(parents=True, exist_ok=True)
J = lambda x: json.loads(x) if isinstance(x, str) else x
rep = {'base': BASE}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ---- tabs arrow nav (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    tabs = {}
    for st, sel in [('catalog', '#tabObjects'), ('learn', '.learn-tabs [role=tab]'), ('calendar', '#hubTab-calendar'), ('board', '#hubTab-board'), ('news', '#hubTab-news'), ('skymap', '[role=tab]')]:
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(900 if st in ('live','skymap') else 750)
        r = pg.evaluate("""(sel)=>{ const els=[...document.querySelectorAll(sel)]; if(!els.length) return JSON.stringify({n:0});
            const list=els[0].closest('[role=tablist]')||els[0].parentElement; const tabs=[...list.querySelectorAll('[role=tab]')];
            const sel0=tabs.find(t=>t.getAttribute('aria-selected')==='true')||tabs[0]; sel0.focus();
            return JSON.stringify({n:tabs.length, ids:tabs.map(t=>t.id||t.innerText.slice(0,10)), focused:document.activeElement.id||document.activeElement.innerText.slice(0,10), roving: tabs.map(t=>t.tabIndex)}); }""", sel)
        r = J(r)
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(420)
        after = pg.evaluate("()=>{const a=document.activeElement; const l=a.closest('[role=tablist]'); return JSON.stringify({tag:a.tagName, id:a.id, t:(a.innerText||'').trim().slice(0,16), hash:location.hash, selected:a.getAttribute('aria-selected')});}")
        tabs[st] = {'info': r, 'afterRight': J(after)}
        print('TABS', st, json.dumps(tabs[st], ensure_ascii=False)[:300], flush=True)
    rep['tabs'] = tabs
    # ---- more menu arrow keys
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    mm = {'open': pg.evaluate("()=>!document.getElementById('moreMenu').hidden && document.getElementById('tabMore').getAttribute('aria-expanded')")}
    mm['activeOnOpen'] = pg.evaluate("()=>{const a=document.activeElement; return a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,20);}")
    # focus first menuitem then ArrowDown
    pg.evaluate("()=>{ const it=document.querySelector('#moreMenu a, #moreMenu button'); if(it) it.focus(); }")
    b = pg.evaluate("()=>document.activeElement.innerText.trim().slice(0,20)")
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(200)
    a1 = pg.evaluate("()=>document.activeElement.innerText.trim().slice(0,20)")
    pg.keyboard.press('End'); pg.wait_for_timeout(200)
    a2 = pg.evaluate("()=>document.activeElement.innerText.trim().slice(0,20)")
    # Tab count inside menu: does Tab escape to background while menu open?
    pg.keyboard.press('Tab'); pg.wait_for_timeout(150)
    a3 = pg.evaluate("()=>{const a=document.activeElement; return a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,16)+' :: '+((a.innerText||'').trim().slice(0,14));}")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    mm.update({'first': b, 'afterDown': a1, 'afterEnd': a2, 'afterTab': a3, 'afterEsc': pg.evaluate("()=>({hidden:document.getElementById('moreMenu').hidden, active:document.activeElement.id||document.activeElement.tagName, expanded:document.getElementById('tabMore').getAttribute('aria-expanded')})")})
    print('MORE', json.dumps(mm, ensure_ascii=False), flush=True)
    rep['moreMenu'] = mm
    ctx.close()

    # ---- dialog: catalog object open, trap, escape, restore (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    dlg = {}
    pg.evaluate("()=>{ const c=document.querySelector('#catalog .obj-card, #catalog .top3-item, #catalog [data-obj]'); if(c){ c.setAttribute('tabindex','0'); c.focus(); } }")
    opener = pg.evaluate("()=>{const a=document.activeElement; return a.tagName+'.'+(a.className||'').toString().slice(0,18)+' :: '+(a.innerText||'').trim().slice(0,16);}")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
    dlg['opened'] = pg.evaluate("()=>{const m=document.getElementById('modal'); if(!m||m.hidden) return null; const a=document.activeElement; const d=m.querySelector('[role=dialog]')||m; const r=d.getBoundingClientRect(); return {shown:!m.hidden, active:a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,18), inside:d.contains(a), title:(m.querySelector('h2')||{}).innerText, role:d.getAttribute('role'), modal:d.getAttribute('aria-modal'), labelledby:d.getAttribute('aria-labelledby'), w:Math.round(r.width), h:Math.round(r.height)};}")
    outTab = 0; seq = []
    for i in range(25):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
        inside = pg.evaluate("()=>{const m=document.getElementById('modal'); return !!m && !m.hidden && m.contains(document.activeElement);}")
        if not inside: outTab += 1
        seq.append(pg.evaluate("()=>{const a=document.activeElement; return (a.innerText||a.getAttribute('aria-label')||a.tagName).trim().slice(0,12);}"))
    dlg['tabs'] = 25; dlg['escaped'] = outTab; dlg['seq'] = seq[:12]
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    dlg['afterEsc'] = pg.evaluate("()=>({hidden:document.getElementById('modal').hidden, active:(document.activeElement.innerText||document.activeElement.tagName).trim().slice(0,18)})")
    dlg['opener'] = opener
    print('DIALOG catalog', json.dumps(dlg, ensure_ascii=False)[:900], flush=True)
    rep['dialogCatalog'] = dlg
    ctx.close()

    # ---- share sheet (390) from more menu
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    sh = {}
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }"); pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    el = pg.evaluate("()=>{ const it=[...document.querySelectorAll('#moreMenu [data-act], #moreMenu a, #moreMenu button')].find(x=>/공유/.test(x.innerText)); if(it){ it.focus(); } return it? it.innerText.trim().slice(0,20):null; }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
    sh['item'] = el
    sh['opened'] = pg.evaluate("""()=>{ const ds=[...document.querySelectorAll('[role=dialog][aria-modal=true]')].filter(d=>d.getClientRects().length && !d.closest('[hidden]')); const d=ds[ds.length-1]; if(!d) return null; const a=document.activeElement; return {cls:(d.className||'').toString().slice(0,24), inside:d.contains(a), active:a.tagName+'#'+a.id+'.'+(a.className||'').toString().slice(0,18), title:(d.querySelector('h2,h3')||{}).innerText||d.getAttribute('aria-label')}; }""")
    esc = 0
    for i in range(12):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
        ins = pg.evaluate("()=>{ const ds=[...document.querySelectorAll('[role=dialog][aria-modal=true]')].filter(d=>d.getClientRects().length && !d.closest('[hidden]')); const d=ds[ds.length-1]; return d? d.contains(document.activeElement): null; }")
        if ins is False: esc += 1
    sh['escaped'] = esc
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    sh['afterEsc'] = pg.evaluate("()=>{ const ds=[...document.querySelectorAll('[role=dialog][aria-modal=true]')].filter(d=>d.getClientRects().length && !d.closest('[hidden]')); const a=document.activeElement; return {dialogs:ds.length, active:a.tagName+'#'+a.id+' :: '+(a.innerText||'').trim().slice(0,14)}; }")
    print('SHARE', json.dumps(sh, ensure_ascii=False)[:700], flush=True)
    rep['share'] = sh
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_interact.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE interact')
