#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys, re, glob
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
tests='\n'.join(open(f,encoding='utf-8',errors='ignore').read() for f in glob.glob('/workspace/astronomy-site/tools/test_v3*.py'))
JS=r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  if(!vis) return '[]';
  const out=[]; const seen=new Set();
  for(const el of vis.querySelectorAll('p, small, li, span, div, button, a, summary, label')){
    if(el.closest('[hidden]')) continue;
    if(el.closest('details:not([open])')) continue;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) continue;
    const r=el.getBoundingClientRect(); if(r.width<4||r.height<4) continue;
    if([...el.children].some(c=>((c.innerText||'').trim().length>0))) continue;
    const t=(el.innerText||'').replace(/\s+/g,' ').trim(); if(t.length<28) continue;
    if(seen.has(t)) continue; seen.add(t);
    out.push({tag:el.tagName, cls:String(el.className||'').slice(0,36), id:el.id||'', len:t.length, t:t});
  }
  out.sort((a,b)=>b.len-a.len);
  return JSON.stringify(out);
}"""
STATES=['plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','mypage']
SUBS={'plan':['#hubTab-plan'],'board':['#hubTab-board','#hubTab-mysky'],'learn':['[data-learn-tab="qna"]','[data-learn-tab="history"]','[data-learn-tab="lab"]']}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800)
        r=json.loads(pg.evaluate(JS))
        print('=====',st)
        for x in r:
            if x['len']<30: continue
            # check pinned: test file contains a 12+ char slice of this text (strip tags/spaces)
            plain=re.sub(r'\s+','',x['t'])
            pinned = plain[:18] in re.sub(r'\s+','',tests) or plain[-18:] in re.sub(r'\s+','',tests)
            mark='PIN' if pinned else '   '
            print(f"  {mark} {x['len']:3d} {x['tag']:6s} .{x['cls']:26s} | {x['t'][:150]}")
        # click subs for this state
        for sel in SUBS.get(st,[]):
            if pg.locator(sel).count():
                pg.locator(sel).first.click(); pg.wait_for_timeout(900)
                r=json.loads(pg.evaluate(JS))
                print('  --- sub', sel)
                for x in r:
                    if x['len']<30: continue
                    plain=re.sub(r'\s+','',x['t'])
                    pinned = plain[:18] in re.sub(r'\s+','',tests) or plain[-18:] in re.sub(r'\s+','',tests)
                    mark='PIN' if pinned else '   '
                    print(f"    {mark} {x['len']:3d} {x['tag']:6s} .{x['cls']:24s} | {x['t'][:150]}")
    ctx.close(); br.close()
