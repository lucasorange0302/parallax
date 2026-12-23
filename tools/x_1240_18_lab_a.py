#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = pg.evaluate("""()=>{ const out=[];
      for (const el of document.querySelectorAll('section[data-view] a[href], section[data-view] [tabindex], section[data-view] button')) {
        const r=el.getBoundingClientRect(); if (!r.width||!r.height) continue;
        const cs=getComputedStyle(el); if (cs.display==='none'||cs.visibility==='hidden') continue;
        if (r.width>=44 && r.height>=44) continue;
        el.scrollIntoView({block:'center', behavior:'instant'});
        const rr=el.getBoundingClientRect();
        const hit=(dx,dy)=>{ const e=document.elementFromPoint(rr.left+rr.width/2+dx, rr.top+rr.height/2+dy); return !!e && (e===el||el.contains(e)); };
        out.push({tag:el.tagName, t:(el.innerText||'').trim().slice(0,16), cls:String(el.className||'').slice(0,30), href:el.getAttribute('href')||'', id:el.id||'',
          w:Math.round(rr.width*10)/10, h:Math.round(rr.height*10)/10, hit44: hit(-19,0)&&hit(19,0)&&hit(0,-19)&&hit(0,19),
          hit:{l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)}, inDetails:!!el.closest('details')});
      }
      return JSON.stringify(out); }""")
    print(w if False else '390', r[:3000])
    ctx.close(); br.close(); SRV.shutdown()
