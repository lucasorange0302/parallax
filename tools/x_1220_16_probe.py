#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 사전 탐색 — 머리글·랜드마크·이름 없는 조작·이미지 alt·작은 손끝·가로 스크롤·문구."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  const out={view: vis?vis.id:null, heads:[], dupIds:[], noAlt:[], noName:[], noLabel:[], small:{}, hscroll:[], copy:[], exp:[]};
  if(!vis) return JSON.stringify(out);
  const inVis = el => !el.closest('[hidden]') && el.getClientRects().length;
  // headings
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h=>{ if(inVis(h)) out.heads.push(h.tagName+':'+(h.innerText||'').replace(/\s+/g,' ').trim().slice(0,30)); });
  // duplicate ids in document
  const ids={}; document.querySelectorAll('[id]').forEach(e=>{ ids[e.id]=(ids[e.id]||0)+1; });
  out.dupIds=Object.entries(ids).filter(([k,v])=>v>1).map(x=>x[0]).slice(0,10);
  // images
  document.querySelectorAll('img').forEach(im=>{ if(!inVis(im)) return; const r=im.getBoundingClientRect(); if(r.width<4||r.height<4) return;
    if(!im.hasAttribute('alt') && im.getAttribute('aria-hidden')!=='true') out.noAlt.push((im.getAttribute('src')||'').slice(-40)); });
  // interactive no accessible name
  vis.querySelectorAll('button,a[href],[role=button],summary,input[type=button],select,textarea').forEach(el=>{
    if(!inVis(el)) return;
    const name=(el.getAttribute('aria-label')||el.innerText||el.getAttribute('title')||'').replace(/\s+/g,' ').trim();
    if(!name) out.noName.push({tag:el.tagName, cls:(el.className||'').toString().slice(0,30), id:el.id, type:el.type||''});
  });
  // inputs labels
  vis.querySelectorAll('input,select,textarea').forEach(el=>{
    if(!inVis(el)) return; const tp=(el.type||'').toLowerCase(); if(['hidden','checkbox','radio','submit','button'].includes(tp) && tp!=='checkbox') { if(tp==='hidden'||tp==='radio') return; }
    const ok = el.getAttribute('aria-label')||el.getAttribute('aria-labelledby')||el.getAttribute('title')||(el.closest('label'))||(el.id&&document.querySelector('label[for="'+el.id+'"]'));
    const ph = el.getAttribute('placeholder');
    if(!ok && !ph) out.noLabel.push({tag:el.tagName,id:el.id,type:tp,cls:(el.className||'').toString().slice(0,24)});
  });
  // small interactive by class
  vis.querySelectorAll('button,a[href],[role=button],summary,input,select,textarea').forEach(el=>{
    if(!inVis(el)) return; const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.display==='none') return;
    if(r.height<43.5 || r.width<43.5){
      const key=el.tagName.toLowerCase()+'.'+((el.className||'').toString().split(/\s+/).filter(Boolean).slice(0,2).join('.')||'')+(el.id?'#'+el.id:'');
      const o=out.small[key]||(out.small[key]={n:0,minH:999,minW:999,maxH:0,w:Math.round(r.width),h:Math.round(r.height),ex:(el.innerText||el.getAttribute('aria-label')||'').trim().slice(0,16)});
      o.n++; o.minH=Math.min(o.minH,Math.round(r.height*10)/10); o.minW=Math.min(o.minW,Math.round(r.width*10)/10); o.maxH=Math.max(o.maxH,Math.round(r.height*10)/10);
    }
  });
  // horizontal scrollers without tabindex
  vis.querySelectorAll('*').forEach(el=>{
    if(!inVis(el)) return; const cs=getComputedStyle(el);
    if((cs.overflowX==='auto'||cs.overflowX==='scroll') && el.scrollWidth>el.clientWidth+4 && el.tabIndex<0)
      out.hscroll.push({cls:(el.className||'').toString().slice(0,36), sw:el.scrollWidth, cw:el.clientWidth});
  });
  // copy blocks
  const sels=['.section-sub','.panel-foot','.note','.section-head p','.lead','.warn','.panel-note'];
  const seen=new Set();
  vis.querySelectorAll(sels.join(',')).forEach(el=>{ if(!inVis(el)) return; const t=(el.innerText||'').replace(/\s+/g,' ').trim(); if(t.length<12||seen.has(t)) return; seen.add(t);
    out.copy.push({cls:(el.className||'').toString().slice(0,26), len:t.length, t:t.slice(0,110)}); });
  // aria-expanded candidates: buttons with text 더보기/자세히/펼치기/접기 etc
  vis.querySelectorAll('button,summary').forEach(el=>{ if(!inVis(el)) return; const t=(el.innerText||'').trim().slice(0,20);
    if(/자세히|더보기|펼치|접기|열기|닫기/.test(t)) out.exp.push({t, cls:(el.className||'').toString().slice(0,28), exp:el.getAttribute('aria-expanded'), ctrl:el.getAttribute('aria-controls')}); });
  return JSON.stringify(out);
}"""

res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,path in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        srv, base = T.local_server()
        ctx,pg,errs=T.open_page(br,base,path,'#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        d={}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            d[st]=json.loads(pg.evaluate(JS))
        res[w]=d
        ctx.close(); srv.shutdown()
    br.close()
outp=pathlib.Path('/workspace/screenshots/v3212');
outp.mkdir(parents=True,exist_ok=True)
(outp/'probe_before.json').write_bytes(json.dumps(res,ensure_ascii=False,indent=1).encode('utf-8','ignore'))
for w in res:
    print('=====',w)
    allsmall={}; allcopy=[]; noName=[]; noLabel=[]; noAlt=[]; hscroll=[]; heads={}; exp=[]; dup=set()
    for st,v in res[w].items():
        heads[st]=v['heads']
        for k in v['small']:
            a=allsmall.setdefault(k,{'n':0,'screens':set(),'minH':999,'minW':999,'ex':v['small'][k]['ex'],'w':v['small'][k]['w'],'h':v['small'][k]['h']})
            a['n']+=v['small'][k]['n']; a['screens'].add(st); a['minH']=min(a['minH'],v['small'][k]['minH']); a['minW']=min(a['minW'],v['small'][k]['minW'])
        for c in v['copy']: allcopy.append((st,c['len'],c['cls'],c['t']))
        noName+= [(st,x) for x in v['noName']]; noLabel+=[(st,x) for x in v['noLabel']]; noAlt+=[(st,x) for x in v['noAlt']]; hscroll+=[(st,x) for x in v['hscroll']]
        exp+=[(st,x) for x in v['exp']]; dup|=set(v['dupIds'])
    print('HEADINGS non-single-h1:')
    for st,h in heads.items():
        n=sum(1 for x in h if x.startswith('H1'))
        if n!=1 or len(h)>8: print(' ',st,n,len(h),h[:8])
    print('DUP IDS', dup)
    print('NO ALT', noAlt[:20])
    print('NO NAME', json.dumps(noName[:30],ensure_ascii=False))
    print('NO LABEL', json.dumps(noLabel[:30],ensure_ascii=False))
    print('HSCROLL no tabindex', json.dumps(hscroll[:25],ensure_ascii=False))
    print('SMALL interactive (<44):')
    for k,v in sorted(allsmall.items(), key=lambda kv:-kv[1]['n']):
        print('  %-42s n=%-3d h=%s..%s w=%s..%s screens=%s ex=%s' % (k, v['n'], v['minH'], v['minH'] if False else '', v['minW'], '', ','.join(sorted(v['screens']))[:60], v['ex']))
    print('COPY blocks:', len(allcopy))
    for st,ln,cls,t in sorted(allcopy,key=lambda x:-x[1])[:45]:
        print('  [%s] %3d %-18s %s' % (st,ln,cls,t[:100]))
    print('EXP', json.dumps(exp[:30],ensure_ascii=False))
