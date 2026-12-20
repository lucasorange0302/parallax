#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 6 — 검색창 8곳: 입력→결과 수 알림·빈 결과 안내·지우기 버튼·Escape."""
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
CASES = [
    ('catalog', '#searchInput', '#catalogCount', '#panelObjects', 'zzqqxx'),
    ('glossary', '#glossSearch', '#glossCount', '#glossList', 'zzqqxx'),
    ('glossary', '#glossSearch', '#glossCount', '#glossList', '달'),
    ('board', '#bdQ', '#bdCount', '#bdList', 'zzqqxx'),
    ('mysky', '#msSearch', '#msCount', '#msGrid', 'zzqqxx'),
    ('notices', '#ntQuery', '#ntStats', '#ntList', 'zzqqxx'),
    ('learn', '#luSearch', None, '#learnList', 'zzqqxx'),
    ('spacearchive', '#saQ', None, None, 'zzqqxx'),
]
rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    for st, sel, cnt, lst, q in CASES:
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(950 if st in ('spacearchive','notices','board','mysky') else 750)
        info = pg.evaluate("(sel)=>!!document.querySelector(sel) && document.querySelector(sel).getClientRects().length>0", sel)
        if not info:
            rep[st+':'+sel] = {'missing': True}; print('MISS', st, sel, flush=True); continue
        pg.evaluate("(sel)=>{const i=document.querySelector(sel); i.focus(); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true}));}", sel)
        pg.wait_for_timeout(300)
        pg.fill(sel, q); pg.wait_for_timeout(700)
        r = pg.evaluate("""([sel,cnt,lst])=>{ const i=document.querySelector(sel); const c=cnt?document.querySelector(cnt):null; const l=lst?document.querySelector(lst):null; const a=document.activeElement;
            const live = c? {t:(c.innerText||'').trim().slice(0,40), live:c.getAttribute('aria-live'), role:c.getAttribute('role')} : null;
            return JSON.stringify({val:i.value, count:live, list:(l? (l.innerText||'').trim().slice(0,80):null), empty:(l? l.children.length:null), active:a===i, clearBtn: !!document.querySelector(sel+'-clear, .ms-search .mf-x, .search-clear')}); }""", [sel, cnt, lst])
        r = J(r)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        afterEsc = pg.evaluate("(sel)=>({val:document.querySelector(sel).value})", sel)
        rep[st+':'+sel+':'+q] = {'r': r, 'afterEsc': afterEsc}
        print('CASE', st, sel, q, json.dumps(r, ensure_ascii=False)[:300], 'esc', afterEsc, flush=True)
    ctx.close(); br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_empty.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE empty')
