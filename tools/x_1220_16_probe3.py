#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 탐색 3 — 20화면 전환 없는 조작(1280·390) · 표 숫자 정렬 · 펼침/토글 aria."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

TRANS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out={n:0, no:[]};
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea').forEach(el=>{
    if(el.closest('[hidden]')) return; const r=el.getBoundingClientRect(); if(r.width<6||r.height<6) return;
    const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.display==='none') return;
    out.n++;
    const d=cs.transitionDuration.split(',').map(x=>parseFloat(x));
    if(d.every(x=>!x || x<=0.002)) out.no.push({tag:el.tagName, cls:(el.className||'').toString().slice(0,34), id:el.id, t:(el.innerText||el.getAttribute('aria-label')||el.getAttribute('placeholder')||'').replace(/\s+/g,' ').trim().slice(0,16)});
  });
  return JSON.stringify(out);
}"""

NUM = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[]; const seen={};
  vis.querySelectorAll('table, .best-nights, .dday-rail, .stat-grid, .score-num, .big-num, .planet-table, .site-facts, .cal-stats').forEach(el=>{
    if(el.closest('[hidden]') || !el.getClientRects().length) return;
    const cs=getComputedStyle(el); if(cs.fontVariantNumeric.indexOf('tabular')>=0) return;
    // numbers present?
    const t=(el.innerText||''); if(!/\d/.test(t)) return;
    const key=(el.tagName+'.'+(el.className||'').toString().split(/\s+/).slice(0,2).join('.')).slice(0,40);
    if(seen[key]) return; seen[key]=1;
    out.push({k:key, fvn:cs.fontVariantNumeric, t:t.replace(/\s+/g,' ').slice(0,40)});
  });
  return JSON.stringify(out);
}"""

STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv, base=T.local_server()
    for w,h,mob,path in [(1280,800,False,'desktop.html'),(390,844,True,'mobile.html')]:
        ctx,pg,errs=T.open_page(br,base,path,'#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        d={}; num={}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}",st); pg.wait_for_timeout(620 if st not in ('live','skymap','sites','spacearchive','news') else 1000)
            d[st]=json.loads(pg.evaluate(TRANS))
            num[st]=json.loads(pg.evaluate(NUM))
        res[w]={'trans':d,'num':num}
        ctx.close()
    br.close(); srv.shutdown()
outp=pathlib.Path('/workspace/screenshots/v3212'); outp.mkdir(parents=True,exist_ok=True)
(outp/'probe3_before.json').write_bytes(json.dumps(res,ensure_ascii=False,indent=1).encode('utf-8','ignore'))
for w in res:
    print('=====',w)
    tot=0; no=0
    for st,v in res[w]['trans'].items():
        tot+=v['n']; no+=len(v['no'])
        if v['no']:
            agg={}
            for x in v['no']:
                k=x['tag']+'.'+x['cls'].split(' ')[0]
                a=agg.setdefault(k,{'n':0,'ex':x['t'],'id':x['id']}); a['n']+=1
            print(' ',st,'no-trans',len(v['no']),'/',v['n'],json.dumps(agg,ensure_ascii=False))
    print(' TOTAL',no,'/',tot)
    for st,v in res[w]['num'].items():
        if v: print(' NUM',st,json.dumps(v,ensure_ascii=False)[:400])
