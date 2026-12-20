#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 탐색용 스크린샷 — 실서버 v3.216 768/1024 머리말·화면 몇 장."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3217'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h in [(768, 1024), (1024, 768), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        hdr = pg.evaluate("""()=>{ const h=document.querySelector('.site-header')||document.getElementById('siteHeader'); if(!h) return null; const r=h.getBoundingClientRect(); const cs=getComputedStyle(h); return {h:Math.round(r.height), w:Math.round(r.width), pos:cs.position, wrap:cs.flexWrap, ch:h.children.length}; }""")
        print(w, h, 'header', hdr, flush=True)
        pg.screenshot(path=str(OUT / ('probe_header_%d.png' % w)))
        for st in ('catalog', 'live', 'calendar'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(1100 if st != 'live' else 1400)
            pg.screenshot(path=str(OUT / ('probe_%s_%d.png' % (st, w))))
        ctx.close()
    br.close()
print('DONE')
