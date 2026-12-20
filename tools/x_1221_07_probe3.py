#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 실서버 사전 탐색 3 — ARIA 참조 무결성 · 제목 단계 · 중복 id · 랜드마크."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const out={badref:[], dupid:[], tabsNoRole:[], tablistNoTab:[], selNoRole:[], h:[], ariaHiddenFocus:[], noNameCtl:[], usersel:[]};
  const ALL=[...vis.querySelectorAll('*')];
  ALL.forEach(el=>{
    ['aria-labelledby','aria-describedby','aria-controls','aria-owns','aria-activedescendant'].forEach(a=>{
      const v=el.getAttribute(a); if(!v) return;
      v.split(/\s+/).forEach(id=>{ if(id && !document.getElementById(id)) out.badref.push({attr:a, id, tag:el.tagName, cls:(el.className||'').toString().slice(0,26)}); });
    });
  });
  const ids={}; ALL.forEach(el=>{ if(el.id) ids[el.id]=(ids[el.id]||0)+1; });
  Object.keys(ids).forEach(k=>{ if(ids[k]>1) out.dupid.push(k); });
  const tablists=[...vis.querySelectorAll('[role=tablist]')];
  tablists.forEach(tl=>{
    const tabs=[...tl.querySelectorAll('[role=tab]')];
    if(!tabs.length) out.tablistNoTab.push((tl.className||'').toString().slice(0,30));
    const sel=tabs.filter(t=>t.getAttribute('aria-selected')==='true');
    if(tabs.length && sel.length!==1) out.tabsNoRole.push({cls:(tl.className||'').toString().slice(0,26), n:tabs.length, sel:sel.length});
    tabs.forEach(t=>{ if(!t.hasAttribute('tabindex')) out.tabsNoRole.push({tab:(t.className||'').toString().slice(0,26), noTabindex:true}); });
  });
  vis.querySelectorAll('[aria-selected]').forEach(el=>{ if(el.getAttribute('role')!=='tab') out.selNoRole.push({tag:el.tagName, cls:(el.className||'').toString().slice(0,26)}); });
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(x=>{ if(!x.closest('[hidden]')) out.h.push(x.tagName); });
  vis.querySelectorAll('[aria-hidden="true"] button, [aria-hidden="true"] a[href], [aria-hidden="true"] input').forEach(el=>out.ariaHiddenFocus.push((el.className||'').toString().slice(0,24)));
  vis.querySelectorAll('button, a[href], [role=button]').forEach(el=>{
    const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const nm=(el.getAttribute('aria-label')||el.innerText||el.getAttribute('title')||'').replace(/\s+/g,' ').trim();
    if(!nm) out.noNameCtl.push({tag:el.tagName, cls:(el.className||'').toString().slice(0,26), html:el.outerHTML.slice(0,90)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    bag = {'badref': {}, 'dupid': {}, 'tabsNoRole': {}, 'tablistNoTab': {}, 'selNoRole': {}, 'ariaHiddenFocus': {}, 'noNameCtl': {}}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        d = json.loads(pg.evaluate(JS))
        for k in bag:
            for x in d[k]:
                kk = json.dumps(x, ensure_ascii=False, sort_keys=True) if not isinstance(x, str) else x
                if kk not in bag[k]: bag[k][kk] = [st]
                elif st not in bag[k][kk]: bag[k][kk].append(st)
        print(st, 'headings:', ' '.join(d['h'])[:120])
    for k, v in bag.items():
        print('==', k, len(v))
        for kk, st in list(v.items())[:18]: print('   ', st[:3], kk[:170])
    ctx.close()
    br.close()
