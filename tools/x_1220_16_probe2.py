#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 탐색 2 — 라이브 토글 ARIA · 초점 표시 · 모션 최소화 · 대화상자 초점 · 가로 스크롤 접근."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

# 1) live buttons attributes
ATTRS = r"""() => {
  const ids=['liveLabelsBtn','liveConBtn','liveDeepBtn','liveGridBtn','liveCultureBtn','liveGrid','liveTimeBtn','liveToolsBtn','liveCalBtnQ','liveTrackBtnQ','liveToolsBtn','liveControlsClose','liveFindBtn','liveFovBtn','liveFavBtn','liveSatBtn','liveArtChip','liveDeepChip','skyConBtn','skyCultureBtn','liveSensorBtn'];
  const out={};
  ids.forEach(id=>{ const e=document.getElementById(id); if(!e) return; const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    out[id]={tag:e.tagName, t:(e.innerText||e.value||'').replace(/\s+/g,' ').trim().slice(0,24), pressed:e.getAttribute('aria-pressed'), exp:e.getAttribute('aria-expanded'), ctrl:e.getAttribute('aria-controls'), label:e.getAttribute('aria-label'), h:Math.round(r.height), w:Math.round(r.width), vis: r.width>1&&r.height>1&&cs.display!=='none'}; });
  return JSON.stringify(out);
}"""

# 2) focus ring probe: focus each focusable control in visible screen and compare outline/boxShadow before/after
FOCUS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return JSON.stringify({n:0,bad:[]});
  const els=[...vis.querySelectorAll('a[href],button,summary,input,select,textarea,[tabindex]')].filter(e=>{
    if(e.closest('[hidden]')) return false; if(e.tabIndex<0) return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false;
    const cs=getComputedStyle(e); return cs.visibility!=='hidden'&&cs.display!=='none'; });
  const bad=[]; let n=0;
  for(const e of els){
    e.focus({preventScroll:true});
    if(document.activeElement!==e) continue;
    n++;
    const cs=getComputedStyle(e);
    const ol=cs.outlineStyle, ow=parseFloat(cs.outlineWidth)||0, bs=cs.boxShadow;
    const parent= e.parentElement?getComputedStyle(e.parentElement).boxShadow:'';
    if(!((ol!=='none'&&ow>0) || (bs&&bs!=='none'))) bad.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,30), id:e.id, t:(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,18), ol, ow, bs:bs.slice(0,30)});
  }
  return JSON.stringify({n, bad});
}"""

# 4) reduced motion: running animations
ANIM = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out=[];
  document.getAnimations().forEach(a=>{ try{ const tgt=a.effect&&a.effect.target; if(!tgt) return; if(tgt.closest&&tgt.closest('[hidden]')) return; if(vis&&tgt.closest('section[data-view]')&&tgt.closest('section[data-view]')!==vis) return;
    const tm=a.effect.getComputedTiming(); if(a.playState==='running' && tm.duration>50 && tm.iterations!==1) out.push({cls:(tgt.className||tgt.tagName).toString().slice(0,26), name:a.animationName||'', dur:tm.duration, it:tm.iterations}); }catch(e){} });
  return JSON.stringify(out.slice(0,20));
}"""

# 5) scroll containers: what's inside
SCROLL = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out=[];
  if(!vis) return JSON.stringify(out);
  vis.querySelectorAll('*').forEach(el=>{ if(el.closest('[hidden]')) return; const cs=getComputedStyle(el);
    if((cs.overflowX==='auto'||cs.overflowX==='scroll') && el.scrollWidth>el.clientWidth+4){
      const foc=el.querySelectorAll('a[href],button,input,select,textarea,[tabindex="0"]').length;
      out.push({cls:(el.className||'').toString().slice(0,40), tab:el.tabIndex, role:el.getAttribute('role'), label:el.getAttribute('aria-label'), sw:el.scrollWidth, cw:el.clientWidth, foc}); } });
  return JSON.stringify(out.slice(0,25));
}"""

res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()

    # live attrs 390
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#live',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    res['live_attrs_390']=json.loads(pg.evaluate(ATTRS))
    res['live_headings_390']=pg.evaluate("()=>[...document.querySelectorAll('#live h1,#live h2,#live h3')].filter(h=>h.getClientRects().length).map(h=>h.tagName+':'+h.innerText.slice(0,20))")
    # scroll containers
    res['scroll_live']=json.loads(pg.evaluate(SCROLL))
    # focus test on live (open 작 panel? just visible)
    res['focus_live_390']=json.loads(pg.evaluate(FOCUS))
    ctx.close()

    # focus ring per screen at 390
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
    fagg={}; scroll={}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(620 if st not in ('live','skymap','sites','spacearchive','news') else 1000)
        r=json.loads(pg.evaluate(FOCUS))
        if r['bad']: fagg[st]={'n':r['n'],'bad':r['bad']}
        scroll[st]=json.loads(pg.evaluate(SCROLL))
    res['focus_390']=fagg; res['scroll_390']=scroll
    ctx.close()

    # reduced motion animations
    ctx=br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='ko-KR',timezone_id='Asia/Seoul',reduced_motion='reduce',service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');}catch(e){}")
    pg=ctx.new_page(); pg.goto(base+'/mobile.html#today',wait_until='load'); pg.wait_for_timeout(1800)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    anim={}
    for st in ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news') else 1100)
        a=json.loads(pg.evaluate(ANIM))
        if a: anim[st]=a
    res['reduced_anim_390']=anim
    ctx.close()

    # dialog focus-on-open checks: catalog detail (click first item), notices detail? share modal, auth
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#catalog',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    # try open catalog card
    dlg={}
    try:
        card=pg.locator('#catalogGrid .cat-card, #catalogGrid [data-cat], #catalogGrid button, #catalogGrid a').first
        card.click(); pg.wait_for_timeout(500)
        dlg['catalog']=pg.evaluate("()=>{const d=[...document.querySelectorAll('[role=dialog][aria-modal=true],.modal:not([hidden])')].filter(e=>e.getClientRects().length); const top=d[d.length-1]; if(!top) return {open:false}; const a=document.activeElement; const inner=top.querySelector('[role=dialog][aria-modal=true]')||top; return {open:true, inside: inner.contains(a), active:a.tagName+'.'+(a.className||'').toString().slice(0,24), id:a.id, label:inner.getAttribute('aria-labelledby')||inner.getAttribute('aria-label')};}")
    except Exception as e: dlg['catalog']={'err':str(e)[:120]}
    ctx.close()
    res['dialog']=dlg
    br.close(); srv.shutdown()

outp=pathlib.Path('/workspace/screenshots/v3212'); outp.mkdir(parents=True,exist_ok=True)
(outp/'probe2_before.json').write_bytes(json.dumps(res,ensure_ascii=False,indent=1).encode('utf-8','ignore'))
print('=== live attrs'); 
for k,v in res['live_attrs_390'].items(): print(' ',k,json.dumps(v,ensure_ascii=False))
print('=== live headings', res['live_headings_390'])
print('=== scroll live', json.dumps(res['scroll_live'],ensure_ascii=False)[:600])
print('=== focus 390 per screen:')
for st,v in res['focus_390'].items(): print(' ',st,'checked',v['n'],'no-ring',len(v['bad']),json.dumps(v['bad'][:4],ensure_ascii=False))
print('=== scroll 390:')
for st,v in res['scroll_390'].items():
    for x in v: print(' ',st,json.dumps(x,ensure_ascii=False))
print('=== reduced anim', json.dumps(res['reduced_anim_390'],ensure_ascii=False)[:1200])
print('=== dialog', json.dumps(res['dialog'],ensure_ascii=False))
