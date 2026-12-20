#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.216 베이스 측정 — 로컬(또는 실서버) 조작 요소 높이·chip 44px·탭 aria 연결·문구."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

JS = r"""(sels) => { const out = {}; for (const s of sels) { const els = [...document.querySelectorAll(s)].filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden'; });
  out[s] = els.slice(0, 3).map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width*10)/10, Math.round(r.height*10)/10]; }); } return JSON.stringify(out); }"""

PLAN = {
    '390': [('catalog', ['#panelObjects .chip', '.chip']), ('calendar', ['.event-tools .chip']), ('sites', ['.krmap-nights .chip', '.site-bortles .chip', '.krl-item', '.kr-top']),
            ('learn', ['.chip']), ('glossary', ['.chip']), ('board', ['#bdChips .chip']), ('mypage', ['#mpTabs .chip']), ('news', ['#' + 'newsChips .chip']),
            ('today', ['.hour-obj', '.cc-sc']), ('live', ['.lq-btn', '#liveBestRow .lb-chip', '.sens-btn', '.live-zbtn', '.live-deep-chip']), ('plan', ['.chip', '.lf-tick'])],
    '1280': [('catalog', ['#panelObjects .chip', '.chip']), ('calendar', ['.event-tools .chip']), ('sites', ['.krmap-nights .chip', '.site-bortles .chip', '.krl-item', '.kr-top']),
             ('learn', ['.chip']), ('glossary', ['.chip']), ('board', ['#bdChips .chip']), ('mypage', ['#mpTabs .chip']),
             ('today', ['.hour-obj', '.cc-sc']), ('live', ['.lq-btn', '#liveBestRow .lb-chip', '.sens-btn', '.live-zbtn', '.live-deep-chip']), ('plan', ['.chip', '.lf-tick'])],
}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for key, w, h, mob, path in [('390', 390, 844, True, 'mobile.html'), ('1280', 1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        print('=====', key, BASE)
        cur = None
        for st, sels in PLAN[key]:
            if st != cur:
                pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
                pg.wait_for_timeout(700 if st not in ('live', 'sites', 'news') else 1100)
                if st == 'live':
                    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
                cur = st
            r = json.loads(pg.evaluate(JS, sels))
            print(' ', st, json.dumps(r, ensure_ascii=False))
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(250)
        # aria wiring
        aria = pg.evaluate("""()=>{ const q = s => [...document.querySelectorAll(s)];
          const out = {};
          out.learnTabs = q('.learn-tab').map(t => [t.id, t.getAttribute('aria-controls')]);
          out.learnPanels = q('.learn-panel').map(p => [p.id, p.getAttribute('role'), p.getAttribute('aria-labelledby')]);
          out.labTabs = q('.lab-tab').map(t => [t.id, t.getAttribute('aria-controls')]);
          out.labPanels = q('.lab-panel').map(p => [p.id, p.getAttribute('role'), p.getAttribute('aria-labelledby')]);
          out.mpTabs = q('[data-mp-tab]').map(t => [t.id, t.getAttribute('aria-controls')]);
          const ml = document.getElementById('mpList'); out.mpList = ml ? [ml.getAttribute('role'), ml.getAttribute('aria-labelledby')] : null;
          out.hubTabs = q('.hub-tab').map(t => [t.id, t.getAttribute('aria-controls'), t.getAttribute('aria-selected')]).length;
          out.catTabs = q('.cat-tab').map(t => [t.id, t.getAttribute('aria-controls')]).length;
          return JSON.stringify(out); }""")
        print('  ARIA', aria[:1200])
        # tab click -> aria-labelledby updates?
        pg.evaluate("()=>{ location.hash='#mypage'; }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const b=document.querySelector('[data-mp-tab=\"photos\"]'); if(b) b.click(); }"); pg.wait_for_timeout(500)
        ml = pg.evaluate("()=>{ const l=document.getElementById('mpList'); return l.getAttribute('aria-labelledby'); }")
        print('  mpList labelledby after photos click:', ml)
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
