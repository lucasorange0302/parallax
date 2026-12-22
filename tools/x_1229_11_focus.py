#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280,800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    # make sure live tools open
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
    pg.wait_for_timeout(500)
    targets = {'liveAz', 'liveAlt', 'liveFov', 'liveGrid', 'liveTimeSlider', 'ltcSlider'}
    found = {}
    for i in range(320):
        pg.keyboard.press('Tab')
        info = pg.evaluate("""() => { const a=document.activeElement; if(!a) return null; const cs=getComputedStyle(a); return {id:a.id, tag:a.tagName, type:a.type||'', cls:String(a.className||'').slice(0,24), fv: a.matches(':focus-visible'), os: cs.outlineStyle, ow: cs.outlineWidth, oc: cs.outlineColor}; }""")
        if not info: continue
        aid = info.get('id') or ''
        if aid in targets or info.get('type') == 'range':
            key = aid or ('range:' + info['cls'])
            if key not in found: found[key] = info
    br.close()
    if SRV: SRV.shutdown()
print(ARG, json.dumps(found, ensure_ascii=False))
