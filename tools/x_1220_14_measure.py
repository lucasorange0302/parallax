#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.211 before/after 실측 — 본문 외톨이 줄 · 주 조작 손끝 높이 · 용어 툴팁 키보드/위치 · 안내 문구 길이."""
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
OUT = pathlib.Path('/workspace/screenshots/v3211'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
res = {'base': BASE, 'tag': TAG}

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

TARGETS_JS = r"""() => {
  const sels=['.nt-more','.site-link','.nc-tr','.aim-btn','.explain summary','.principle summary','.rec-qa summary','.gloss-item summary'];
  const out={};
  for(const sel of sels){
    const els=[...document.querySelectorAll(sel)].filter(e=>{ if(e.closest('[hidden]')) return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; });
    if(!els.length) continue;
    const hs=els.map(e=>Math.round(e.getBoundingClientRect().height*10)/10), ws=els.map(e=>Math.round(e.getBoundingClientRect().width*10)/10);
    out[sel]={n:els.length, below44H:hs.filter(x=>x<43.5).length, minH:Math.min(...hs), maxH:Math.max(...hs), below44W:ws.filter(x=>x<43.5).length, minW:Math.min(...ws), maxW:Math.max(...ws)};
  }
  return JSON.stringify(out);
}"""

TERM_INFO = r"""() => {
  const out=[];
  document.querySelectorAll('.term[data-tip]').forEach(el=>{
    const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    if(el.closest('[hidden]')) return;
    out.push({t:(el.innerText||'').trim().slice(0,22), tab:el.tabIndex, role:el.getAttribute('role'), exp:el.getAttribute('aria-expanded'), ctrl:el.getAttribute('aria-controls')});
  });
  return JSON.stringify(out);
}"""

COPY = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const pick=(sel,k)=>{ const els=[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length && !e.closest('[hidden]'));
    for(const e of els){ const t=(e.innerText||'').replace(/\s+/g,' ').trim(); if(!k || t.includes(k)) return t; } return null; };
  return JSON.stringify({
    'live-sub': pick('#live .section-sub','지금 이 자리 하늘을') || pick('.section-sub','지금 이 자리 하늘을'),
    'skymap-foot': pick('#skymapView .panel-foot','동쪽이 왼쪽인 것은') || pick('#skymapView .panel-foot','하늘을 올려다보는'),
    'records-sub': pick('#records .section-sub','숫자만으로는'),
    'notices-sub': pick('#notices .section-sub','2026년 11월 26일'),
    'spacearchive-sub': pick('#spacearchive .section-sub','제임스 웹'),
    'glossary-sub': pick('#glossary .section-sub','천문학 용어 89개'),
    'manual-tip': pick('#manual .mn-find-tip','비슷한 화면끼리'),
    'site-warn': pick('#sites .site-warn-note','정보 최종 확인일')
  });
}"""

def grab_copy(pg):
    out={}
    for st in ('live','skymap','records','notices','spacearchive','glossary','manual','sites'):
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(1100 if st in ('live','spacearchive','sites') else 780)
        d=json.loads(pg.evaluate(COPY)); out[st]=d
    merged={}
    for d in out.values():
        for k,v in d.items():
            if v is not None: merged[k]=v
    return merged

with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    # 1) orphans + copy at 390, 360, 1280
    for w,h,mob in [(390,844,True),(360,800,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        fl=bl=0; ov=0; per={}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(680 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            d=json.loads(pg.evaluate(ORPHAN)); fl+=d['flags']; bl+=d['blocks']
            if d['flags']: per[st]=d['flags']
            ov=max(ov,pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)"))
        res['orphan_%d'%w]={'flags':fl,'blocks':bl,'pct':round(100*fl/max(1,bl),1),'per':per,'over':ov,'errs':errs[:2]}
        print('ORPHAN %d: %d/%d (%.1f%%) over=%d' % (w,fl,bl,100*fl/max(1,bl),ov), flush=True)
        if w==390:
            res['copy_390']=grab_copy(pg)
            c=res['copy_390']; print('COPY', {k:len(v) if v else None for k,v in c.items()}, 'TOTAL', sum(len(v) for v in c.values() if v), flush=True)
        ctx.close()

    # 2) target sizes across screens
    for w,h,mob in [(390,844,True),(360,800,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        agg={}; ov=0
        for st in ['today','catalog','sites','news','notices','learn','guide','glossary','records','lab']:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(780 if st not in ('sites','news') else 1200)
            d=json.loads(pg.evaluate(TARGETS_JS))
            for k,v in d.items():
                a=agg.setdefault(k,{'n':0,'below44H':0,'minH':999,'maxH':0,'below44W':0,'minW':999,'maxW':0})
                a['n']+=v['n']; a['below44H']+=v['below44H']; a['minH']=min(a['minH'],v['minH']); a['maxH']=max(a['maxH'],v['maxH'])
                a['below44W']+=v['below44W']; a['minW']=min(a['minW'],v['minW']); a['maxW']=max(a['maxW'],v['maxW'])
            ov=max(ov,pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)"))
        res['targets_%d'%w]={'agg':agg,'over':ov}
        tot=sum(v['n'] for v in agg.values()); bad=sum(v['below44H'] for v in agg.values())
        print('TARGETS %d: total %d, below44H %d, over=%d' % (w,tot,bad,ov), flush=True)
        for k,v in agg.items(): print('   %-22s n=%-3d below44H=%-3d h=%s..%s minW=%s' % (k,v['n'],v['below44H'],v['minH'],v['maxH'],v['minW']), flush=True)
        ctx.close()

    # 3) term tooltip keyboard / positioning
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1700)
        tr={'terms_by_screen':{}}
        for st in ('today','sites','lab'):
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(900)
            tr['terms_by_screen'][st]=json.loads(pg.evaluate(TERM_INFO))
        allterms=[x for v in tr['terms_by_screen'].values() for x in v]
        tr['n']=len(allterms); tr['tabbable']=sum(1 for x in allterms if x['tab']>=0); tr['role_btn']=sum(1 for x in allterms if x['role']=='button'); tr['exp_attr']=sum(1 for x in allterms if x['exp']=='false')
        pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}", 'today'); pg.wait_for_timeout(850)
        # focus first term + Enter
        f0=pg.evaluate("""()=>{ const e=document.querySelector('#today .term[data-tip]'); if(!e) return null; e.focus(); return {active: document.activeElement===e, tag:document.activeElement.className}; }""")
        tr['focus_first']=f0
        pg.keyboard.press('Enter'); pg.wait_for_timeout(250)
        tr['enter_open']=pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]'); return {tip:!!t, id:t?t.id:null, role:t?t.getAttribute('role'):null, exp:e?e.getAttribute('aria-expanded'):null, desc:e?e.getAttribute('aria-describedby'):null, text:t?t.textContent.slice(0,24):null}; }""")
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        tr['esc_closed']=pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]'); return {tip:!!t, exp:e?e.getAttribute('aria-expanded'):null}; }""")
        pg.keyboard.press('Space'); pg.wait_for_timeout(200)
        tr['space_open']=pg.evaluate("()=>!!document.querySelector('.term-tip')")
        # click same term to close (toggle) — pointer click
        tr['toggle_close']=False
        if tr['space_open']:
            try:
                pg.evaluate("()=>{const e=document.querySelector('#today .term[data-tip]'); e.scrollIntoView({block:'center'});}")
                pg.wait_for_timeout(150)
                pg.locator('#today .term[data-tip]').first.click()
                pg.wait_for_timeout(200)
                tr['toggle_close']=not pg.evaluate("()=>!!document.querySelector('.term-tip')")
            except Exception as ex:
                tr['toggle_err']=str(ex)[:100]
        # bottom clamp: sites term near viewport bottom
        pg.evaluate("()=>{location.hash='#sites';}"); pg.wait_for_timeout(1100)
        clamped=pg.evaluate("""()=>{ const e=document.querySelector('#sites .term[data-tip]'); if(!e) return null;
          document.documentElement.style.scrollBehavior='auto'; document.body.style.scrollBehavior='auto';
          const y=e.getBoundingClientRect().top + window.scrollY - (window.innerHeight - 32);
          document.documentElement.scrollTop = y; document.body.scrollTop = y;
          const r=e.getBoundingClientRect(); return {top:Math.round(r.top), bottom:Math.round(r.bottom), cx:Math.round(r.left+r.width/2), cy:Math.round(r.top+r.height/2), vh:window.innerHeight, vw:window.innerWidth}; }""")
        pg.wait_for_timeout(150)
        try:
            if clamped and clamped['cy'] < clamped['vh'] and clamped['cy'] > 0:
                pg.mouse.click(clamped['cx'], clamped['cy'])
            else:
                pg.locator('#sites .term[data-tip]').first.click()
            pg.wait_for_timeout(250)
            tipr=pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); if(!t) return null; const r=t.getBoundingClientRect(); return {top:Math.round(r.top), bottom:Math.round(r.bottom), left:Math.round(r.left), right:Math.round(r.right), vh:window.innerHeight, vw:window.innerWidth, inView: r.top>=8 && r.bottom<=window.innerHeight-8 && r.left>=8 && r.right<=window.innerWidth-8}; }""")
        except Exception as ex:
            tipr={'err':str(ex)[:100]}
        tr['bottom_term']=clamped; tr['bottom_tip']=tipr
        res['term_%d'%w]=tr
        print('TERM %d:'%w, json.dumps({k:v for k,v in tr.items() if k!='terms_by_screen'}, ensure_ascii=False), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()

(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('DONE', TAG, flush=True)
