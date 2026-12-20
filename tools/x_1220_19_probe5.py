#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 초점 표시 전수 — 20화면 Tab 이동에서 초점 표시(outline·box-shadow·border 변화) 없는 조작."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
J = lambda x: json.loads(x) if isinstance(x, str) else x
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']

CHECK = r"""()=>{ const a=document.activeElement; if(!a||a===document.body) return JSON.stringify({none:true});
  const cs=getComputedStyle(a); const r=a.getBoundingClientRect();
  const outline = cs.outlineStyle!=='none' && parseFloat(cs.outlineWidth)>0;
  const shadow = cs.boxShadow && cs.boxShadow!=='none';
  const isInp = a.matches('input:not([type=checkbox]):not([type=radio]), select, textarea');
  return JSON.stringify({tag:a.tagName, id:a.id, cls:(a.className||'').toString().slice(0,26), t:(a.innerText||a.getAttribute('aria-label')||a.getAttribute('placeholder')||'').replace(/\s+/g,' ').trim().slice(0,18), outline, shadow, isInp, vis:!!(r.width&&r.height), fv:a.matches(':focus-visible'), bg:cs.backgroundColor, bc:cs.borderColor}); }"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,path in [(390,844,True,'mobile.html'), (1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        allbad = {}; tot = 0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','board') else 1000)
            pg.evaluate("()=>{ try{ document.activeElement.blur(); window.scrollTo(0,0); }catch(e){} }")
            seen = set(); bad = 0
            for _ in range(130):
                pg.keyboard.press('Tab'); pg.wait_for_timeout(14)
                r = J(pg.evaluate(CHECK))
                if r.get('none'): break
                key = (r['tag'], r['id'], r['cls'], r['t'])
                if key in seen: continue
                seen.add(key); tot += 1
                if not (r['outline'] or r['shadow']):
                    # input border color change is subtle but present; count separately
                    mark = 'INPUT' if r['isInp'] else 'NOIND'
                    allbad.setdefault((mark, r['tag'], r['id'], r['cls'], r['t']), []).append(st)
                    bad += 1
            print('FOC %d %s — unique stops %d · no-indicator %d' % (w, st, len(seen), bad), flush=True)
        print('== %d TOTAL stops %d · no-indicator unique %d' % (w, tot, len(allbad)), flush=True)
        for k, v in sorted(allbad.items()):
            print('   ', k[0], k[1], '#'+k[2], '.'+k[3], repr(k[4]), sorted(set(v))[:4], flush=True)
        ctx.close()
    br.close()
print('DONE probe5')
