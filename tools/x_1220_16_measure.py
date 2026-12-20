#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 before/after 실측 — 공지 초점 유지 · 가로 표 키보드 · 라이브 하늘 제목 · 주 버튼 44px · 링크 전환 · 문구 길이."""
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
OUT = pathlib.Path('/workspace/screenshots/v3212'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
res = {'base': BASE, 'tag': TAG}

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

TARGETS_JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const sels=['.mini-btn','.tier-tab','.lab-tab','.cat-tab','.rec-chip','.nt-chip','.rec-lucky','.rec-btn','.qa-btn','.tm-play'];
  const out={};
  for(const sel of sels){
    const els=[...vis.querySelectorAll(sel)].filter(e=>{ if(e.closest('[hidden]')) return false; if(e.id==='btnNow'||e.id==='btnPrintPlan') return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; });
    if(!els.length) continue;
    const hs=els.map(e=>Math.round(e.getBoundingClientRect().height*10)/10), ws=els.map(e=>Math.round(e.getBoundingClientRect().width*10)/10);
    out[sel]={n:els.length, below44H:hs.filter(x=>x<43.5).length, minH:Math.min(...hs), below44W:ws.filter(x=>x<43.5).length, minW:Math.min(...ws)};
  }
  return JSON.stringify(out);
}"""

LINKS_JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  let n=0; const no=[];
  vis.querySelectorAll('a[href]').forEach(a=>{ if(a.closest('[hidden]')) return; const r=a.getBoundingClientRect(); if(r.width<4||r.height<4) return;
    const cs=getComputedStyle(a); if(cs.display==='none'||cs.visibility==='hidden') return; n++;
    const d=cs.transitionDuration.split(',').map(x=>parseFloat(x));
    if(d.every(x=>!x||x<=0.002)) no.push({cls:(a.className||'').toString().slice(0,24), t:(a.innerText||'').trim().slice(0,14)});
  });
  return JSON.stringify({n, no});
}"""

TABLE_JS = r"""() => {
  const out={};
  [['today','#today .table-scroll'],['guide','#guide .table-scroll']].forEach(([k,sel])=>{
    const t=document.querySelector(sel); if(!t) return;
    out[k]={tab:t.tabIndex, role:t.getAttribute('role'), label:t.getAttribute('aria-label'), sw:t.scrollWidth, cw:t.clientWidth, over:t.scrollWidth>t.clientWidth+2};
  });
  return JSON.stringify(out);
}"""

HEAD_JS = r"""() => {
  const sec=document.querySelector('#live'); const hs=[...sec.querySelectorAll('h1,h2,h3')];
  const sh=sec.querySelector('.section-head'); const shb=sh?sh.getBoundingClientRect():null;
  const panel=sec.querySelector('.live-panel');
  const inTree=hs.filter(h=>h.getClientRects().length>0 && h.offsetParent!==null).map(h=>h.tagName+':'+h.innerText.replace(/\s+/g,' ').trim().slice(0,26));
  return JSON.stringify({heads:hs.map(h=>h.tagName+':'+h.innerText.replace(/\s+/g,' ').trim().slice(0,26)), n:hs.length, inTree: inTree.length, inTreeHeads: inTree,
    shDisplay: sh?getComputedStyle(sh).display:null, shRects: sh?sh.getClientRects().length:0,
    shW: shb?Math.round(shb.width):null, shH: shb?Math.round(shb.height):null, panelTop: panel?Math.round(panel.getBoundingClientRect().top):null});
}"""

def ae(pg):
    return pg.evaluate("()=>{const a=document.activeElement; return {tag:a.tagName, cls:(a.className||'').toString().slice(0,26), t:(a.innerText||'').trim().slice(0,14), inCard:!!(a.closest&&a.closest('.nt-card')), inMore:!!(a.classList&&a.classList.contains('nt-more'))};}")

with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])

    # A. notices focus
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#notices',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1700)
    nt={}
    nt['controls']=pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {btnCtrl:b?b.getAttribute('aria-controls'):null, btnExp:b?b.getAttribute('aria-expanded'):null, cardExp:c.getAttribute('aria-expanded'), cardCtrl:c.getAttribute('aria-controls'), ulId:c.querySelector('.nt-pts')?c.querySelector('.nt-pts').id:null};}")
    pg.evaluate("()=>document.querySelector('#ntList .nt-card').focus()")
    nt['cardBefore']=ae(pg)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nt['cardAfter']=ae(pg)
    nt['cardOpen']=pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {open:c.classList.contains('is-open'), exp:b.getAttribute('aria-expanded'), li:c.querySelectorAll('.nt-pts li').length};}")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nt['cardAfterClose']=ae(pg)
    pg.evaluate("()=>{const b=document.querySelector('#ntList .nt-card .nt-more'); if(b) b.focus();}")
    nt['btnBefore']=ae(pg)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nt['btnAfter']=ae(pg)
    nt['btnOpen']=pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {open:c.classList.contains('is-open'), exp:b.getAttribute('aria-expanded'), text:(b.innerText||'').trim()};}")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nt['btnAfterClose']=ae(pg)
    res['notices']=nt
    print('NOTICES', json.dumps(nt, ensure_ascii=False), flush=True)
    ctx.close()

    # B. table keyboard at 390/360
    tb={}
    for w,h in [(390,844),(360,800)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#guide',viewport=(w,h),mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        d={}
        for st in ('guide','today'):
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(1000 if st=='guide' else 750)
            d[st]=json.loads(pg.evaluate(TABLE_JS))[st]
            sel='#guide .table-scroll' if st=='guide' else '#today .table-scroll'
            pg.evaluate("(sel)=>{ const t=document.querySelector(sel); t.scrollLeft=0; t.focus(); }", sel)
            d[st]['focused']=pg.evaluate("(sel)=>document.activeElement===document.querySelector(sel)", sel)
            d[st]['outline']=pg.evaluate("(sel)=>{const cs=getComputedStyle(document.querySelector(sel)); return cs.outlineStyle+' '+cs.outlineWidth;}", sel)
            before=pg.evaluate("(sel)=>document.querySelector(sel).scrollLeft", sel)
            for _ in range(3): pg.keyboard.press('ArrowRight')
            pg.wait_for_timeout(220)
            after=pg.evaluate("(sel)=>document.querySelector(sel).scrollLeft", sel)
            d[st]['arrowScroll']=[before, after]
            try: pg.keyboard.press('Escape')
            except Exception: pass
        tb[w]=d
        print('TABLE', w, json.dumps(d, ensure_ascii=False), flush=True)
        ctx.close()
    res['table']=tb

    # C. live heading at 390 & 1280
    hd={}
    for w,h,mob,path in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx,pg,errs=T.open_page(br,BASE,path,'#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1800)
        hd[w]=json.loads(pg.evaluate(HEAD_JS))
        hd[w]['over']=pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)")
        print('HEAD', w, json.dumps(hd[w], ensure_ascii=False), flush=True)
        ctx.close()
    res['livehead']=hd

    # D. copy + targets + links + overflow across 20 screens at 1280, 390, 360
    for w,h,mob,path in [(390,844,True,'mobile.html'),(360,800,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx,pg,errs=T.open_page(br,BASE,path,'#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        agg={}; links_tot={}; links_no={}; copy={}; over=0; swerr=0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
            over=max(over, pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)"))
            for k,v in json.loads(pg.evaluate(TARGETS_JS)).items():
                a=agg.setdefault(k,{'n':0,'below44H':0,'below44W':0,'minH':999,'minW':999})
                a['n']+=v['n']; a['below44H']+=v['below44H']; a['below44W']+=v['below44W']; a['minH']=min(a['minH'],v['minH']); a['minW']=min(a['minW'],v['minW'])
            L=json.loads(pg.evaluate(LINKS_JS))
            links_tot[st]=L['n']; links_no[st]=L['no']
            if w==390:
                c=json.loads(pg.evaluate(COPY_JS))
                for k,v in c.items():
                    if v: copy[k]=v
        tot=sum(a['n'] for a in agg.values()); badH=sum(a['below44H'] for a in agg.values()); badW=sum(a['below44W'] for a in agg.values())
        res['targets_%d'%w]={'agg':agg,'total':tot,'below44H':badH,'below44W':badW,'over':over}
        res['links_%d'%w]={'total':sum(links_tot.values()),'no_total':sum(len(v) for v in links_no.values()),'no':{k:v for k,v in links_no.items() if v}}
        if w==390: res['copy']=copy
        print('TARGETS', w, 'n', tot, 'below44H', badH, 'below44W', badW, 'over', over, flush=True)
        print('  ', json.dumps({k:(v['n'],v['below44H'],v['below44W'],v['minH'],v['minW']) for k,v in agg.items()}, ensure_ascii=False), flush=True)
        print('LINKS', w, res['links_%d'%w]['no_total'], '/', res['links_%d'%w]['total'], json.dumps(res['links_%d'%w]['no'], ensure_ascii=False)[:300], flush=True)
        if w==390:
            print('COPYLEN', json.dumps({k:len(v) for k,v in res['copy'].items()}, ensure_ascii=False), 'TOTAL', sum(len(v) for v in res['copy'].values()), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()

(OUT / ('measure_%s.json' % TAG)).write_bytes(json.dumps(res, ensure_ascii=False, indent=1).encode('utf-8', 'ignore'))
print('DONE', TAG)
