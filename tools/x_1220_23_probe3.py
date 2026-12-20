#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""전환·호버·눌림 마감 탐침 + 터치 크기(라벨 포함) + 요약 카드 live region 변이."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
TR = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary, input[type=checkbox], select').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const td = cs.transitionDuration.split(',').map(x=>parseFloat(x)||0);
    if (!td.some(x=>x>0)) out.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,28), t:(e.innerText||e.id||'').trim().slice(0,14), h:Math.round(r.height), w:Math.round(r.width)});
  });
  return JSON.stringify(out);
}"""
LAB = r"""() => {
  const out = [];
  document.querySelectorAll('label').forEach(l => {
    if (l.closest('[hidden]')) return; const r = l.getBoundingClientRect(); if (r.width<4||r.height<4) return;
    const inp = l.querySelector('input[type=checkbox], input[type=radio]'); if (!inp) return;
    out.push({cls:(l.className||'').toString().slice(0,24), t:(l.innerText||'').trim().slice(0,20), w:Math.round(r.width), h:Math.round(r.height)});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,path in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        agg = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
            for x in J(pg.evaluate(TR)):
                k=(x['tag'],x['cls'],x['t']); agg.setdefault(k,{**x,'st':st})
        print('NOTRANS', w, len(agg), json.dumps(list(agg.values())[:40], ensure_ascii=False), flush=True)
        labs={}
        for st in ('catalog','calendar','sites','plan'):
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(700)
            for x in J(pg.evaluate(LAB)):
                if x['h']<44: labs.setdefault(x['t'],{**x,'st':st})
        print('SMALLLABEL', w, len(labs), json.dumps(list(labs.values())[:20], ensure_ascii=False), flush=True)
        ctx.close()
    # aria-live mutation test on 390 today (65s)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("""()=>{ window.__muts=0; window.__mutsDate=0; const hs=document.getElementById('heroSummary'); const sd=document.getElementById('summaryDate');
      new MutationObserver(ms=>{ window.__muts+=ms.length; }).observe(hs,{subtree:true,childList:true,characterData:true,attributes:true});
      new MutationObserver(ms=>{ window.__mutsDate+=ms.length; }).observe(sd,{subtree:true,childList:true,characterData:true});
    }""")
    pg.wait_for_timeout(65000)
    print('MUT65', J(pg.evaluate("""()=>JSON.stringify({muts:window.__muts, date:window.__mutsDate, live:document.getElementById('heroSummary').getAttribute('aria-live'), dateTxt:document.getElementById('summaryDate').textContent, basisLive:document.getElementById('heroScoreBasis').getAttribute('aria-live'), basisTxt:document.getElementById('heroScoreBasis').textContent.slice(0,50)})""")))
    # timelapse play 4s on live? use tm on skymap? let's click "이번 주말" then count
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#quickActions .qa-btn')].find(x=>x.innerText.includes('이번 주말')); if(b) b.click(); }""")
    pg.wait_for_timeout(1200)
    print('AFTERCLICK', J(pg.evaluate("""()=>JSON.stringify({muts:window.__muts, date:window.__mutsDate, dateTxt:document.getElementById('summaryDate').textContent})""")))
    ctx.close(); br.close()
