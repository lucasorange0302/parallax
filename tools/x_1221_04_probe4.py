#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 4 — 숫자 정렬(tabular-nums) 범위 · 서브탭 전환 애니메이션(mypage/tier/도감 필터) · section-head 여백·타이포."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    # 1) 숫자 성분 요소의 font-variant-numeric
    NUM_JS = r"""() => {
      const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
      const sels=['.skc-day','.krl-item','.iv-item','.hour-obj','.top3-item','.cc-h','.cc-val','.cc-sc','.pname','.ex-val','.result-val','td','.bd-meta','.nt-date','.news-meta','.site-elev','.site-bortle','.ev-meta','.dd-time','.rec-val','.lc-val','.ws-dow','.cal-time','.sun-row','.sun-time','.stat b','.nc-date','.sa-meta','.tm-disp'];
      const o={};
      for (const s of sels){ const e=[...vis.querySelectorAll(s)].find(x=>!x.closest('[hidden]')&&x.getBoundingClientRect().width>2); if(!e) continue; o[s]={fv:getComputedStyle(e).fontVariantNumeric, t:(e.innerText||'').replace(/\s+/g,' ').trim().slice(0,20)}; }
      return JSON.stringify(o);
    }"""
    num = {}
    for st in ['today','calendar','sites','live','records','guide','news','spacearchive','plan','learn','glossary','lab','mypage','board']:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(750)
        d = json.loads(pg.evaluate(NUM_JS))
        for k,v in d.items(): num.setdefault(k, {**v, 'st': []})['st'].append(st)
    out['numeric390'] = num

    # 2) 서브탭 전환 애니메이션
    anim = {}
    pg.evaluate("()=>{ location.hash='#mypage'; }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=document.querySelector('[data-mp-tab=\"photos\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(40)
    anim['mpList'] = pg.evaluate("()=>{ const l=document.getElementById('mpList'); if(!l) return null; const cs=getComputedStyle(l); return {anim:cs.animationName+' '+cs.animationDuration, childrenAnim: l.firstElementChild?getComputedStyle(l.firstElementChild).animationName:null}; }")
    pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[1]) t[1].click(); }")
    pg.wait_for_timeout(40)
    anim['tonightTargets'] = pg.evaluate("()=>{ const l=document.getElementById('tonightTargets'); if(!l) return null; const cs=getComputedStyle(l); const f=l.firstElementChild; return {anim:cs.animationName+' '+cs.animationDuration, childAnim:f?getComputedStyle(f).animationName+' '+getComputedStyle(f).animationDuration:null, n:l.children.length}; }")
    pg.wait_for_timeout(400)
    # 도감 필터(칩) 후 목록 애니메이션
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const c=[...document.querySelectorAll('#panelObjects .chip')].find(x=>x.innerText.trim()==='은하'); if(c) c.click(); }")
    pg.wait_for_timeout(40)
    anim['catalogFilter'] = pg.evaluate("()=>{ const g=document.querySelector('#panelObjects .obj-grid, #panelObjects .obj-list, #objGrid, #objList'); if(!g) return null; const cs=getComputedStyle(g); const f=g.firstElementChild; return {cls:(g.className||'').slice(0,24), id:g.id, anim:cs.animationName+' '+cs.animationDuration, childAnim:f?getComputedStyle(f).animationName+' '+getComputedStyle(f).animationDuration:null}; }")
    out['anim'] = anim

    # 3) section-head 여백·타이포 (모바일/데스크톱)
    ctx.close()
    for w,h,mob,path in [(390,844,True,'mobile.html'),(1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        SH = r"""() => {
          const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
          const head = vis.querySelector('.hub-panel.is-active .section-head') || vis.querySelector('.section-head') || vis.querySelector('.hero-head');
          if (!head) return null;
          const h2 = head.querySelector('h2, h1'); const sub = head.querySelector('.section-sub, .hero-sub, p'); const eb = head.querySelector('.eyebrow');
          const cs = el => el ? getComputedStyle(el) : null;
          const r = el => el ? el.getBoundingClientRect() : null;
          return JSON.stringify({cls:(head.className||'').slice(0,26), mb:cs(head).marginBottom, h2: h2?{fs:cs(h2).fontSize, lh:cs(h2).lineHeight, ls:cs(h2).letterSpacing, fw:cs(h2).fontWeight, mt:cs(h2).marginTop, mb:cs(h2).marginBottom, h:Math.round(r(h2).height)}:null,
            sub: sub?{fs:cs(sub).fontSize, lh:cs(sub).lineHeight, ls:cs(sub).letterSpacing, mt:cs(sub).marginTop, mb:cs(sub).marginBottom, h:Math.round(r(sub).height), c:cs(sub).color}:null,
            eb: eb?{fs:cs(eb).fontSize, ls:cs(eb).letterSpacing, disp:cs(eb).display}:null });
        }"""
        sh = {}
        for st in ['today','skymap','catalog','calendar','sites','board','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
            pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(700)
            sh[st] = json.loads(pg.evaluate(SH) or 'null')
        out['head_%d' % w] = sh
        ctx.close()
    br.close()

pathlib.Path('/workspace/tools-out/probe4_v3217.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8','replace').decode('utf-8')+'\n')
_p('== NUMERIC'); 
for k,v in out['numeric390'].items(): _p('  %-14s fv=%-14s %s [%s]' % (k, v['fv'], v['t'][:26], ','.join(v['st'][:3])))
_p('== ANIM ' + json.dumps(out['anim'], ensure_ascii=False))
for w in (390,1280):
    _p('== HEAD %d' % w)
    for st,v in out['head_%d' % w].items():
        if not v: _p('  %-12s null' % st); continue
        h2=v['h2'] or {}; sub=v['sub'] or {}
        _p('  %-11s mb=%-5s h2 %s/%s ls=%s fw=%s h=%s | sub %s/%s mt=%s mb=%s | eb %s' % (st, v['mb'], h2.get('fs'), h2.get('lh'), h2.get('ls'), h2.get('fw'), h2.get('h'), sub.get('fs'), sub.get('lh'), sub.get('mt'), sub.get('mb'), (v['eb'] or {}).get('fs')))
