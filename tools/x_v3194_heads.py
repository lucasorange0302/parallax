#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '{}';
  const panel = vis.querySelector('.hub-panel.is-active');
  const scope = panel || vis;
  const head = scope.querySelector('.section-head') || scope.querySelector('.wrap > .section-head') || vis.querySelector('.section-head');
  if (!head) return JSON.stringify({none: true});
  const g = (sel) => { const e = head.querySelector(sel); if (!e) return null; const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
    return {fs: cs.fontSize, lh: cs.lineHeight, fw: cs.fontWeight, mt: cs.marginTop, mb: cs.marginBottom, color: cs.color, h: Math.round(r.height), w: Math.round(r.width), disp: cs.display, t: e.innerText.replace(/\s+/g,' ').trim().slice(0,20)}; };
  const hr = head.getBoundingClientRect();
  const next = head.nextElementSibling; const nr = next ? next.getBoundingClientRect() : null;
  return JSON.stringify({cls: head.className, h: Math.round(hr.height), gap: nr ? Math.round(nr.top - hr.bottom) : null,
    eb: g('.eyebrow'), h2: g('h1, h2'), sub: g('.section-sub, p'), head_pad: getComputedStyle(head).padding, head_mb: getComputedStyle(head).marginBottom});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for mob, w, h, path in [(True, 390, 844, 'mobile.html'), (False, 1280, 800, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(JS))
            print(w, st.ljust(12), json.dumps(d, ensure_ascii=True)[:420])
        ctx.close()
    br.close(); srv.shutdown()
