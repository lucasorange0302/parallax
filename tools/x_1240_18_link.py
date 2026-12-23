#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.240 — 실험실 「원리 자세히 보기」를 펼친 뒤 안의 「원리」 링크 누름 면 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
JS = r"""() => {
  const lab = document.querySelector('section[data-view="lab"]') || document.body;
  const d = document.querySelector('#tab-exposure details.explain') || lab.querySelector('details.explain');
  if (!d) return 'null';
  d.open = true;
  const a = d.querySelector('a');
  if (!a) return 'null';
  d.scrollIntoView({block:'center', behavior:'instant'});
  const r = a.getBoundingClientRect();
  const cx = r.left + r.width/2, cy = r.top + r.height/2;
  const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === a || a.contains(e)); };
  const cs = getComputedStyle(a);
  return JSON.stringify({w: Math.round(r.width*10)/10, h: Math.round(r.height*10)/10, text: a.innerText, href: a.getAttribute('href'),
    hit44: hit(-19,0) && hit(19,0) && hit(0,-19) && hit(0,19), hit: {l:hit(-19,0), r:hit(19,0), t:hit(0,-19), b:hit(0,19)},
    fs: cs.fontSize, detailsOpen: d.open});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#lab', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        # 노출 탭 — details 는 노출 탭 안에 있음
        try:
            pg.click('#labTab-exposure'); pg.wait_for_timeout(500)
        except Exception as e: pass
        print(w, pg.evaluate(JS), flush=True)
        # 클릭 동작 — #science 로 이동 확인
        clicked = pg.evaluate("""()=>{ const d=document.querySelector('#tab-exposure details.explain'); if(!d) return 'no'; const a=d.querySelector('a'); if(!a) return 'no'; a.click(); return location.hash; }""")
        pg.wait_for_timeout(700)
        print(' after click hash', clicked, pg.evaluate("()=>location.hash"), 'errs', errs[:2], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
