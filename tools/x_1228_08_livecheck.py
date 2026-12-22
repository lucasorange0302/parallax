#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SHOT = sys.argv[2] if len(sys.argv) > 2 else None
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE=ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3228')
JS = r"""() => {
  const st = document.querySelector('#liveStage');
  const box = e => { if(!e) return null; const r=e.getBoundingClientRect(); return {l:Math.round(r.left),t:Math.round(r.top),r:Math.round(r.right),b:Math.round(r.bottom),w:Math.round(r.width),h:Math.round(r.height)}; };
  const ix = (a,b) => Math.max(0, Math.min(a.r,b.r)-Math.max(a.l,b.l)) * Math.max(0, Math.min(a.b,b.b)-Math.max(a.t,b.t));
  const sr=box(st), deep=box(document.querySelector('#liveDeepChip')), art=box(document.querySelector('#liveArtChip')), zoom=box(document.querySelector('.live-zoom')),
        card=box(document.querySelector('#liveCenterCard')), quick=box(document.querySelector('.live-quick'));
  const btns=[...document.querySelectorAll('.live-zoom .live-zbtn')].map(box);
  const clipTop = zoom ? Math.max(0, sr.t - zoom.t) : 0;
  return JSON.stringify({vw:innerWidth,vh:innerHeight,short:st.classList.contains('is-short'),stageH:sr.h,
    zoomW:zoom.w, zoomH:zoom.h, topClip:clipTop,
    hit:{deepZoom:ix(deep,zoom), artZoom:ix(art,zoom), cardZoom:ix(card,zoom), cardQuick:ix(card,quick), quickZoom:ix(quick,zoom)},
    btnSizes: btns.map(b=>[b.w,b.h]), btnOrder: btns.map(b=>b.l+','+b.t)});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(768,1024),(1024,768),(1280,720),(1280,800),(1366,768),(1152,800),(1280,600),(1024,700)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(w,h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        print(w,h, pg.evaluate(JS), flush=True)
        if SHOT and (w,h) in [(1024,768),(768,1024),(1280,720)]:
            pg.screenshot(path=str(OUT / ('%s_live_%dx%d.png' % (SHOT, w, h))))
        ctx.close()
    # mobile 390 & 360 sanity
    for w,h in [(390,844),(360,800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(w,h), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        print('M', w,h, pg.evaluate(JS), flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
