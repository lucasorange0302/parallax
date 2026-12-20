#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 문구 길이 + 라이브 하늘 제목 실측(before/after)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3212'); OUT.mkdir(parents=True, exist_ok=True)

COPY_JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={};
  if(!vis) return JSON.stringify(out);
  const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('planet-foot','p.panel-foot','출 = 뜨는 시각'); pick('hourly-foot','p.panel-foot','정시 기준 · 고도 20°'); pick('best-note','span.panel-note','오늘부터 30일');
  pick('guide-twilight','p.panel-foot','해 진 뒤 완전히 어두워지기까지'); pick('guide-decl','p.panel-foot','남중 최고 고도');
  pick('calendar-dday','p.panel-foot','카드를 누르면 그날 밤 하늘로'); pick('fresh-note','p.fresh-note','일정 최종 확인일');
  pick('catalog-sub','p.section-sub','13만 5천 종'); pick('skymap-sub','p.section-sub','머리 위 하늘 전체를'); pick('mysky-sub','p.section-sub','내가 직접 찍은 사진');
  pick('lab-sub','p.section-sub','별 점상 노출'); pick('mypage-sub','p.section-sub','⭐ 즐겨찾기'); pick('news-sub','p.section-sub','천문학 발견'); pick('board-sub','p.section-sub','관측 후기'); pick('sites-sub','p.section-sub','34곳의 Bortle');
  return JSON.stringify(out);
}"""
HEAD_JS = r"""() => {
  const sec=document.querySelector('#live'); const hs=[...sec.querySelectorAll('h1,h2,h3')];
  const sh=sec.querySelector('.section-head'); const shb=sh?sh.getBoundingClientRect():null;
  const panel=sec.querySelector('.live-panel');
  const inTree=hs.filter(h=>h.getClientRects().length>0 && h.offsetParent!==null).map(h=>h.tagName+':'+h.innerText.replace(/\s+/g,' ').trim().slice(0,26));
  return JSON.stringify({n:hs.length, inTree: inTree.length, inTreeHeads: inTree, shDisplay: sh?getComputedStyle(sh).display:null, shRects: sh?sh.getClientRects().length:0, shW: shb?Math.round(shb.width):null, shH: shb?Math.round(shb.height):null, panelTop: panel?Math.round(panel.getBoundingClientRect().top):null, over: Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth)});
}"""

res={'base':BASE,'tag':TAG}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    copy={}
    for st in ('today','guide','calendar','catalog','skymap','mysky','lab','mypage','news','board','sites'):
        pg.evaluate("(s)=>{location.hash='#'+s;}",st); pg.wait_for_timeout(680 if st not in ('live','skymap','sites','spacearchive','news') else 1100)
        for k,v in json.loads(pg.evaluate(COPY_JS)).items():
            if k not in copy and v: copy[k]=v
    res['copy']={k:len(v) for k,v in copy.items()}
    res['copy_total']=sum(res['copy'].values())
    print('COPY', json.dumps(res['copy'],ensure_ascii=False), 'TOTAL', res['copy_total'], flush=True)
    ctx.close()
    hd={}
    for w,h,mob,path in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx,pg,errs=T.open_page(br,BASE,path,'#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1800)
        hd[w]=json.loads(pg.evaluate(HEAD_JS))
        print('HEAD',w,json.dumps(hd[w],ensure_ascii=False),flush=True)
        ctx.close()
    res['livehead']=hd
    br.close()
    if SRV: SRV.shutdown()
(OUT/('copy_%s.json'%TAG)).write_bytes(json.dumps(res,ensure_ascii=False,indent=1).encode('utf-8','ignore'))
print('DONE',TAG)
