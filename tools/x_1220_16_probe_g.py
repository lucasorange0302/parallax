#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 4 — 키보드로 펼침/전환한 뒤 초점이 어디로 가는가 (공지 카드·더보기·기록관·학습관·용어사전)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    res={}
    # 1) notices
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#notices',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    def ae():
        return pg.evaluate("()=>{const a=document.activeElement; return {tag:a.tagName, cls:(a.className||'').toString().slice(0,30), id:a.id, t:(a.innerText||'').trim().slice(0,16), inCard: !!a.closest('.nt-card')};}")
    # focus first card and Enter
    pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); c.focus(); }")
    res['notice_focus_card']=ae()
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    res['notice_after_enter_card']=ae()
    # expand state
    res['notice_open_state']=pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); return {open:c.classList.contains('is-open'), exp:c.querySelector('.nt-more')?.getAttribute('aria-expanded'), pts:c.querySelectorAll('.nt-pts li').length, controls:c.querySelector('.nt-more')?.getAttribute('aria-controls')};}")
    # now focus the .nt-more button and Enter
    pg.evaluate("()=>{ const b=document.querySelector('#ntList .nt-card .nt-more'); if(b) b.focus(); }")
    res['notice_focus_btn']=ae()
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    res['notice_after_enter_btn']=ae()
    # tab order check: tabindex of card & button
    res['notice_tabidx']=pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {card:c.tabIndex, btn:b?b.tabIndex:null, role:c.getAttribute('role'), btnsInCard:c.querySelectorAll('button,a').length};}")
    ctx.close()

    # 2) records rec-head, learn unit, glossary summary, sites bortle toggle
    for st, sel, key in [('records','.rec-head','Enter'), ('learn','.learn-unit-head','Enter'), ('glossary','.gloss-item summary','Enter'), ('guide','#failurePanel ~ * summary, .explain summary','Enter'), ('sites','#bortleToggle','Enter')]:
        ctx,pg,errs=T.open_page(br,base,'mobile.html','#'+st,viewport=(390,844),mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        f=pg.evaluate("""(sel)=>{ const e=document.querySelector(sel); if(!e) return null; e.scrollIntoView({block:'center'}); e.focus(); return {tag:e.tagName, cls:(e.className||'').toString().slice(0,26), focused:document.activeElement===e}; }""", sel)
        pg.keyboard.press(key); pg.wait_for_timeout(450)
        after=pg.evaluate("()=>{const a=document.activeElement; return {tag:a.tagName, cls:(a.className||'').toString().slice(0,30), t:(a.innerText||'').trim().slice(0,14)};}")
        res[st]={'before':f,'after':after}
        ctx.close()
    br.close(); srv.shutdown()
outp=pathlib.Path('/workspace/screenshots/v3212'); outp.mkdir(parents=True,exist_ok=True)
(outp/'probe_focus.json').write_bytes(json.dumps(res,ensure_ascii=False,indent=1).encode('utf-8','ignore'))
print(json.dumps(res,ensure_ascii=False,indent=1))
