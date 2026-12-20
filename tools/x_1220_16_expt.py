#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실험 — 한글 keep-all 이 줄바꿈·넘침·외톨이 줄에 미치는 영향."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

MIDWORD = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const sel='p, li, dd, h1, h2, h3, h4, .section-sub, .panel-foot, .note, .muted, .panel-note, .nt-pts li';
  let split=0, words=0; const ex=[];
  const seg = new Intl.Segmenter('ko', {granularity:'word'});
  vis.querySelectorAll(sel).forEach(el=>{
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('button')) return;
    if (el.querySelector('p,h1,h2,h3,h4,div,ul,ol,table')) return;
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); let node;
    while((node=walker.nextNode())){
      const s=node.nodeValue||''; if(!s.trim()) continue;
      for(const sg of seg.segment(s)){
        if(!sg.isWordLike) continue; if(!/[가-힣]/.test(sg.segment)) continue;
        words++;
        const rg=document.createRange(); rg.setStart(node, sg.index); rg.setEnd(node, sg.index+sg.segment.length);
        const rects=[...rg.getClientRects()].filter(r=>r.width>1&&r.height>1);
        if(rects.length>1){ const ys=rects.map(r=>Math.round(r.top)); if(Math.max(...ys)-Math.min(...ys)>4){ split++; if(ex.length<6) ex.push(sg.segment); } }
      }
    }
  });
  return JSON.stringify({split, words, ex});
}"""

ORPHAN = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{"flags":0,"blocks":0}';
  let flags=0, blocks=0;
  const sel='p, h1, h2, h3, h4, li, .section-sub, .panel-foot, .note, .muted';
  vis.querySelectorAll(sel).forEach(el=>{
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('button')) return;
    if (el.querySelector('p,h1,h2,h3,h4,div,ul,ol,table')) return;
    const txt=(el.innerText||'').replace(/\s+/g,' ').trim(); if(txt.length<18) return;
    const r=el.getBoundingClientRect(); if(r.width<40||r.height<10) return;
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); const words=[]; let node;
    while((node=walker.nextNode())){ const s=node.nodeValue||''; if(!s.trim()) continue; const re=/\S+/g; let m;
      while((m=re.exec(s))){ const rg=document.createRange(); rg.setStart(node,m.index); rg.setEnd(node,m.index+m[0].length);
        const rr=rg.getBoundingClientRect(); if(rr.width<1||rr.height<1) continue; words.push({t:m[0],x:rr.left,y:rr.top,r:rr.right}); } }
    if(words.length<3) return;
    const lines=[]; words.forEach(w=>{ let l=lines.find(l=>Math.abs(l.y-w.y)<3); if(!l){ l={y:w.y,words:[]}; lines.push(l);} l.words.push(w); });
    if(lines.length<2) return; blocks++;
    lines.forEach(l=>{ l.x=Math.min(...l.words.map(w=>w.x)); l.r=Math.max(...l.words.map(w=>w.r)); });
    const last=lines[lines.length-1]; const ratio=(last.r-last.x)/Math.max(...lines.map(l=>l.r-l.x));
    if(last.words.length===1 || ratio<0.22) flags++;
  });
  return JSON.stringify({flags, blocks});
}"""

# overflow candidates: elements whose scrollWidth > clientWidth while overflow visible
CLIP = r"""() => {
  const de=document.documentElement; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  const out={over: Math.max(0, de.scrollWidth-de.clientWidth), wide: []};
  if(!vis) return JSON.stringify(out);
  vis.querySelectorAll('*').forEach(el=>{
    if(el.closest('[hidden]')||el.closest('svg')) return;
    const cs=getComputedStyle(el); if(cs.overflowX!=='visible') return;
    const r=el.getBoundingClientRect(); if(r.width<20) return;
    if(el.scrollWidth > el.clientWidth + 2 && el.clientWidth>10){
      const p=el.parentElement; const pcs=p?getComputedStyle(p):null;
      if(p && (pcs.overflowX==='hidden'||pcs.overflowX==='clip')) return;
      if(el.children.length===0) out.wide.push({cls:(el.className||el.tagName).toString().slice(0,30), sw:el.scrollWidth, cw:el.clientWidth, t:(el.innerText||'').slice(0,24)});
    }
  });
  return JSON.stringify(out);
}"""

INJ = "p, li, dd, h1, h2, h3, h4, .section-sub, .panel-foot, .note, .muted, .panel-note, .nt-pts li, .uc-note, .explain p, .rec-qa p { word-break: keep-all; overflow-wrap: anywhere; }"
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv, base=T.local_server()
    for w,h,mob,path in [(390,844,True,'mobile.html'),(360,800,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx,pg,errs=T.open_page(br,base,path,'#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        for mode in ('before','after'):
            if mode=='after': pg.add_style_tag(content=INJ)
            fl=bl=split=words=0; over=0; wide=[]; ex=[]; sw={}
            for st in STATES:
                pg.evaluate("(s)=>{location.hash='#'+s;}",st); pg.wait_for_timeout(620 if st not in ('live','skymap','sites','spacearchive','news') else 1000)
                o=json.loads(pg.evaluate(ORPHAN)); fl+=o['flags']; bl+=o['blocks']
                m=json.loads(pg.evaluate(MIDWORD)); split+=m['split']; words+=m['words']; ex+=m['ex'][:1]
                c=json.loads(pg.evaluate(CLIP)); over=max(over,c['over'])
                if c['wide']: wide.append((st,c['wide'][:3]))
                sw[st]=(o['flags'],o['blocks'],m['split'])
            res[(w,mode)]={'orph':(fl,bl,round(100*fl/max(1,bl),1)),'split':split,'words':words,'over':over,'wide':wide[:6],'ex':ex[:6],'sw':sw}
            print(w,mode,'orphan',fl,'/',bl,'(%.1f%%)'%(100*fl/max(1,bl)),'midword',split,'/',words,'over',over,'wide',json.dumps(wide[:4],ensure_ascii=False)[:300],flush=True)
        ctx.close()
    br.close(); srv.shutdown()
