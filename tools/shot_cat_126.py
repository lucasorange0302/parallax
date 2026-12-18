#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""도감 쉬운 순 — 현재 카드 모양 확인용 캡처."""
import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = '/workspace/screenshots/v3126-before'
os.makedirs(OUT, exist_ok=True)
srv, BASE = T.local_server()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h in ((390, 844), (1280, 900)):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if w < 900 else 'desktop.html', '#catalog',
                                    viewport=(w, h), mobile=w < 900)
        pg.wait_for_timeout(2800)
        pg.evaluate("() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.remove(); }); }")
        pg.evaluate("() => { const s = document.querySelector('#sortSelect'); if (s) { s.value='diff'; s.dispatchEvent(new Event('change')); } }")
        pg.wait_for_timeout(1600)
        pg.evaluate("() => { const g = document.querySelector('#catalogGrid'); if (g) g.scrollIntoView({block:'start'}); }")
        pg.wait_for_timeout(600)
        pg.screenshot(path=os.path.join(OUT, 'catFR-diff-%d.png' % w))
        info = pg.evaluate("""() => {
          const out = {screen: document.documentElement.dataset.screen, cards: 0, sample: []};
          const cards = document.querySelectorAll('#catalogGrid .obj-card');
          out.cards = cards.length;
          for (const c of [...cards].slice(0, 4)) {
            const f = c.querySelector('.obj-card-foot');
            out.sample.push({name: (c.querySelector('.obj-name')||{}).textContent, foot: f ? f.innerHTML.replace(/\\s+/g,' ').slice(0,220) : null});
          }
          const sel = document.querySelector('#sortSelect');
          out.sort = sel ? [...sel.options].map(o => o.value + ':' + o.textContent) : null;
          out.count = (document.querySelector('#catalogCount')||{}).textContent;
          return out;
        }""")
        print(w, info)
        print('errs', errs[:2])
        ctx.close()
    br.close()
srv.shutdown()
