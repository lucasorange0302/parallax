#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3228')
DBG = r"""(needle) => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return 'null';
  const walker = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n; const hits = [];
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t.includes(needle)) continue;
    const el = n.parentElement; if (!el) continue;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    const chain = []; let p = el;
    for (let i = 0; i < 5 && p; i++) { const pr = p.getBoundingClientRect(); const cs = getComputedStyle(p);
      chain.push({tag: p.tagName, cls: String(p.className||'').slice(0,40), x: Math.round(pr.left), y: Math.round(pr.top), w: Math.round(pr.width), h: Math.round(pr.height), pos: cs.position, disp: cs.display}); p = p.parentElement; }
    hits.push({t: t.slice(0,30), chain});
  }
  return JSON.stringify(hits.slice(0, 6));
}"""
def run(br, w, h, mob, st, needle, tag):
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#'+st, viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = json.loads(pg.evaluate(DBG, needle))
    print('==', w, st, needle); print(json.dumps(r, ensure_ascii=False)[:1200])
    # scroll to hit
    pg.evaluate("""(needle) => {
      const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
      const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
      while ((n = w.nextNode())) { if ((n.nodeValue||'').trim().includes(needle)) { const el = n.parentElement; el.scrollIntoView({block:'center'}); break; } }
    }""", needle)
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('dbg_%s.png' % tag)))
    ctx.close()

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    run(br, 360, 800, True, 'calendar', '다음 천문 이벤트', 'cal360')
    run(br, 768, 1024, False, 'calendar', '달이 떠 있던 시간', 'cal768')
    run(br, 1024, 768, False, 'live', '딥스카이', 'live1024')
    run(br, 390, 844, True, 'manual', '패럴랙스 사용 설명서', 'manual390')
    run(br, 390, 844, True, 'sites', '경북 안동', 'sites390')
    run(br, 768, 1024, False, 'news', '기사 저작권은', 'news768')
    run(br, 360, 800, True, 'records', '제일 큰 것', 'rec360')
    run(br, 768, 1024, False, 'plan', '5', 'plan768')
    br.close()
    if SRV: SRV.shutdown()
