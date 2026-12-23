#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""키보드 Tab 초점 표시 감사 — 20화면 390·1280."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3239')
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
INFO = r"""() => {
  const e = document.activeElement; if (!e || e === document.body) return null;
  const cs = getComputedStyle(e);
  const r = e.getBoundingClientRect();
  const vis = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || (cs.boxShadow && cs.boxShadow !== 'none') || cs.borderColor !== getComputedStyle(e.parentElement||e).borderColor;
  const isSvg = e instanceof SVGElement;
  return JSON.stringify({tag:e.tagName, cls:String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className).slice(0,34), id:e.id||'',
    t:(e.innerText||e.getAttribute('aria-label')||e.getAttribute('title')||'').trim().replace(/\s+/g,' ').slice(0,20),
    w:Math.round(r.width), h:Math.round(r.height), vis, outline: (cs.outlineStyle||'')+' '+(cs.outlineWidth||''), shadow: (cs.boxShadow||'none').slice(0,40), svg:isSvg});
}"""
res = {}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 900)
            pg.evaluate("()=>{ if(document.activeElement) document.activeElement.blur(); window.scrollTo(0,0); }")
            bad=[]; seen=0; prev=-1
            for i in range(70):
                pg.keyboard.press('Tab')
                info = pg.evaluate(INFO)
                if not info: continue
                d=json.loads(info)
                # detect wrap (same element again)
                key=(d['tag'],d['cls'],d['id'],d['t'])
                if key in getattr(pg, '_seen', set()): break
                seen+=1
                if not d['vis'] and not d['svg']:
                    bad.append(d)
            if bad:
                res['%d:%s'%(w,st)] = bad[:14]
                print(w, st, 'seen', seen, 'no-visible', len(bad), json.dumps(bad[:6], ensure_ascii=False)[:500], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('focus_before.json')).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== focus total', sum(len(v) for v in res.values()), 'in', len(res))
