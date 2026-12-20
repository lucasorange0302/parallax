#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 미세 점검 — 더보기 글자 크기 버튼 · 레일 높이 · 기타."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, f in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, f, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const b=document.getElementById('btnMore')||document.getElementById('tabMore'); if(b) b.click(); }")
        pg.wait_for_timeout(500)
        r = pg.evaluate("""()=>{
          const box=document.getElementById('moreMenu'); if(!box) return {none:true};
          const out={open: !box.hidden && getComputedStyle(box).display!=='none', small:[], fs:[]};
          box.querySelectorAll('button, a[href], [role=button], summary').forEach(el=>{
            const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
            if(r.height<43.5 || r.width<43.5) out.small.push({cls:(el.className||'').toString().slice(0,26), w:Math.round(r.width), h:Math.round(r.height), t:(el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,14)});
          });
          box.querySelectorAll('.more-fs button').forEach(el=>{ const r=el.getBoundingClientRect(); out.fs.push([Math.round(r.width), Math.round(r.height), getComputedStyle(el).display]); });
          const fsc=box.querySelector('.more-fs'); if(fsc){ const r=fsc.getBoundingClientRect(); out.fsBox=[Math.round(r.width), Math.round(r.height), getComputedStyle(fsc).display]; }
          return out;
        }""")
        print(w, 'MORE', json.dumps(r, ensure_ascii=False)[:900])
        if w == 1280:
            r2 = pg.evaluate("""()=>{ const s=document.querySelector('.app-side'); const cs=getComputedStyle(s); return {top:cs.top, height:cs.height, vh:innerHeight, bottom: Math.round(s.getBoundingClientRect().bottom)}; }""")
            print(1280, 'SIDE', json.dumps(r2))
        ctx.close()
    br.close()
