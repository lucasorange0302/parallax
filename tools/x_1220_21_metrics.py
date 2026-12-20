#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 3 — 화면별 머리글 여백·타이포·카드 마감·글자 크기 분포."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3214'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
J = lambda x: json.loads(x) if isinstance(x, str) else x

M = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '{}';
  const visShown = e => { if (!e || e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width<4||r.height<4) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; };
  const out = {head: null, kicker: null, h2: null, gap: null, sizes: {}, radii: {}, sectionPad: null};
  const head = [...vis.querySelectorAll('.section-head, .view-head, .page-head, header')].filter(visShown)[0];
  if (head) { const cs = getComputedStyle(head); const r = head.getBoundingClientRect();
    out.head = {cls: head.className.slice(0,30), mt: cs.marginTop, mb: cs.marginBottom, pt: cs.paddingTop, pb: cs.paddingBottom, h: Math.round(r.height)};
    const nx = head.nextElementSibling; if (nx && visShown(nx)) { out.gap = Math.round(nx.getBoundingClientRect().top - r.bottom); }
    const k = head.querySelector('.eyebrow, .kicker, .sh-kicker, .head-kicker, small, .section-kicker'); if (k) { const ks=getComputedStyle(k); out.kicker = {cls:k.className.slice(0,20), fs:ks.fontSize, fw:ks.fontWeight, ls:ks.letterSpacing, mb:ks.marginBottom, tt:ks.textTransform}; }
    const h2 = head.querySelector('h1, h2'); if (h2) { const hs=getComputedStyle(h2); out.h2 = {fs:hs.fontSize, lh:hs.lineHeight, fw:hs.fontWeight, ls:hs.letterSpacing, mb:hs.marginBottom, mt:hs.marginTop}; }
  } else {
    const h = [...vis.querySelectorAll('h1,h2')].filter(visShown)[0];
    if (h) { const hs=getComputedStyle(h); const cs=getComputedStyle(h.parentElement); out.head = {cls:'(parent)'+h.parentElement.className.slice(0,24), mt:cs.marginTop, mb:cs.marginBottom, pt:cs.paddingTop, pb:cs.paddingBottom, h:Math.round(h.parentElement.getBoundingClientRect().height)};
      out.h2 = {fs:hs.fontSize, lh:hs.lineHeight, fw:hs.fontWeight, ls:hs.letterSpacing, mb:hs.marginBottom, mt:hs.marginTop};
      const nx = h.parentElement.nextElementSibling; if (nx && visShown(nx)) out.gap = Math.round(nx.getBoundingClientRect().top - h.parentElement.getBoundingClientRect().bottom); }
  }
  vis.querySelectorAll('p, li, td, .panel-note, small, .muted, .sub, .hint').forEach(e => { if (!visShown(e)) return; if (!(e.innerText||'').trim()) return; if (e.children.length>2) return; const fs=getComputedStyle(e).fontSize; out.sizes[fs]=(out.sizes[fs]||0)+1; });
  vis.querySelectorAll('.card, .panel, .obj-card, .nt-card, .news-card, .site-card, .glass, .md-stat, .hub-tab, .sheet, .box').forEach(e => { if (!visShown(e)) return; const cs=getComputedStyle(e); const k=cs.borderRadius.split(' ')[0]+' / '+cs.paddingTop; out.radii[k]=(out.radii[k]||0)+1; });
  const cs = getComputedStyle(vis); out.sectionPad = cs.paddingTop + ' ' + cs.paddingBottom;
  return JSON.stringify(out);
}"""

rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        d = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
            m = J(pg.evaluate(M)); d[st] = m
            print(w, st, json.dumps({k:m.get(k) for k in ('head','kicker','h2','gap','sectionPad')}, ensure_ascii=False)[:520], flush=True)
            print('     sizes', json.dumps(m.get('sizes'), ensure_ascii=False)[:300], flush=True)
        rep[str(w)] = d
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_metrics.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE metrics')
