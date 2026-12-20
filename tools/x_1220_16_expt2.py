#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실험 2 — 남은 주 버튼·탭 44px 주입 시 넘침/레이아웃 영향."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
INJ = """
.mini-btn, .lq-btn, .tier-tab, .cat-tab, .lab-tab, .rec-chip, .nt-chip, .rec-lucky, .rec-btn, .qa-btn { min-height: 44px; }
.mini-btn.skc-step, .mini-btn#btnNow, .tm-play { min-width: 44px; }
"""
MEAS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const de=document.documentElement;
  const sels=['.mini-btn','.lq-btn','.tier-tab','.cat-tab','.lab-tab','.rec-chip','.nt-chip','.rec-lucky','.rec-btn','.qa-btn','.tm-play'];
  const out={over: Math.max(0, de.scrollWidth-de.clientWidth), agg:{}, clip:[]};
  for(const sel of sels){
    const els=[...vis.querySelectorAll(sel)].filter(e=>{ if(e.closest('[hidden]')) return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; });
    if(!els.length) continue;
    const hs=els.map(e=>Math.round(e.getBoundingClientRect().height*10)/10), ws=els.map(e=>Math.round(e.getBoundingClientRect().width*10)/10);
    out.agg[sel]={n:els.length, below44H:hs.filter(x=>x<43.5).length, minH:Math.min(...hs), below44W:ws.filter(x=>x<43.5).length, minW:Math.min(...ws)};
    els.forEach(e=>{ const r=e.getBoundingClientRect(); if(e.scrollWidth>e.clientWidth+1){ const cs=getComputedStyle(e); if(cs.overflowX==='hidden'||cs.overflowX==='clip'||cs.textOverflow==='ellipsis') out.clip.push({cls:(e.className||'').toString().slice(0,26), sw:e.scrollWidth, cw:e.clientWidth, t:(e.innerText||'').slice(0,20)}); } });
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv, base=T.local_server()
    for w,h,mob,path in [(390,844,True,'mobile.html'),(360,800,True,'mobile.html'),(768,1024,False,'desktop.html'),(1280,800,False,'desktop.html')]:
        ctx,pg,errs=T.open_page(br,base,path,'#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        pg.add_style_tag(content=INJ)
        over=0; agg={}; clip=[]; probs=[]
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}",st); pg.wait_for_timeout(620 if st not in ('live','skymap','sites','spacearchive','news') else 1000)
            d=json.loads(pg.evaluate(MEAS)); over=max(over,d['over'])
            if d['over']: probs.append((st,'over',d['over']))
            if d['clip']: probs.append((st,'clip',d['clip'][:2]))
            for k,v in d['agg'].items():
                a=agg.setdefault(k,{'n':0,'below44H':0,'below44W':0,'minH':999,'minW':999})
                a['n']+=v['n']; a['below44H']+=v['below44H']; a['below44W']+=v['below44W']; a['minH']=min(a['minH'],v['minH']); a['minW']=min(a['minW'],v['minW'])
        tot=sum(a['n'] for a in agg.values()); bh=sum(a['below44H'] for a in agg.values()); bw=sum(a['below44W'] for a in agg.values())
        print(w,'total',tot,'below44H',bh,'below44W',bw,'over',over,'problems',json.dumps(probs[:4],ensure_ascii=False)[:400],flush=True)
        for k,a in agg.items(): print('   ',k,a,flush=True)
        ctx.close()
    br.close(); srv.shutdown()
