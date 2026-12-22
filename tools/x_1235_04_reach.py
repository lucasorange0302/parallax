#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""슬라이더가 실제로 잡히는 세로 길이 — 중심선을 1px씩 훑어 elementFromPoint."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'after'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3235')
REACH = r"""(id) => {
  const e = document.getElementById(id); if (!e) return 'null';
  e.scrollIntoView({block:'center', behavior:'instant'});
  const b = e.getBoundingClientRect(); const cx = b.left + b.width/2, cy = b.top + b.height/2;
  let lo = null, hi = null;
  for (let dy = -30; dy <= 30; dy++) {
    const t = document.elementFromPoint(cx, cy + dy);
    const own = !!(t && (t === e || e.contains(t) || t.contains(e)));
    if (own) { if (lo === null) lo = dy; hi = dy; }
  }
  return JSON.stringify({h: Math.round(b.height), w: Math.round(b.width), reachLo: lo, reachHi: hi,
    reach: (lo === null ? 0 : hi - lo + 1)});
}"""
res = {}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(768,1024,False),(1280,800,False)]:
        res[str(w)]={}
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#live',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
        pg.wait_for_timeout(700)
        for id in ('liveAz','liveAlt','liveFov'):
            res[str(w)][id] = json.loads(pg.evaluate(REACH, id))
        ctx.close()
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#plan',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for id in ('logSeeing','logTrans'):
            res[str(w)][id] = json.loads(pg.evaluate(REACH, id))
        ctx.close()
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#lab',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        res[str(w)]['exSecs'] = json.loads(pg.evaluate(REACH, 'exSecs'))
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('reach_%s.json'%TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for wk,d in res.items():
    print('==', wk)
    for k,v in d.items(): print('  ', k, v)
