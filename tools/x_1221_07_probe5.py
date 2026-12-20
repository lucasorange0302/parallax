#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 — 화면 위에 떠 있는 주황 원(?) 요소 정체 확인."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    for st in ('today', 'catalog', 'skymap', 'live'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1000)
        r = pg.evaluate("""()=>{
          const out=[];
          document.querySelectorAll('body *').forEach(el=>{
            const cs=getComputedStyle(el); if(cs.position!=='fixed' && cs.position!=='absolute') return;
            const r=el.getBoundingClientRect(); if(r.width<12||r.height<12||r.width>90||r.height>90) return;
            if(r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth) return;
            const t=(el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,16);
            out.push({tag:el.tagName, id:el.id, cls:(el.className||'').toString().slice(0,30), x:Math.round(r.left), y:Math.round(r.top), w:Math.round(r.width), h:Math.round(r.height), t, z:cs.zIndex, op:cs.opacity});
          });
          return out;
        }""")
        print('==', st)
        for x in r[:14]: print('   ', json.dumps(x, ensure_ascii=False)[:200])
    ctx.close()
    br.close()
