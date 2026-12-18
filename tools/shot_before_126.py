#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.126 작업 전 — 지도 재생 중 도크·도감 쉬운 순 화면 캡처 (before)."""
import sys, pathlib, os, functools, http.server, socketserver, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = '/workspace/screenshots/v3126-before'
os.makedirs(OUT, exist_ok=True)
srv, BASE = T.local_server()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h in ((390, 844), (402, 874), (360, 780), (1280, 900)):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if w < 900 else 'desktop.html', '#skymap',
                                    viewport=(w, h), mobile=w < 900)
        pg.wait_for_timeout(2500)
        pg.evaluate("() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.remove(); }); }")
        # 재생 시작
        pg.evaluate("() => { const b = document.querySelector('#skymapView [data-tm-play]'); if (b) b.click(); }")
        pg.wait_for_timeout(1800)
        pg.evaluate("() => { const d = document.querySelector('#skymapView .tm-dock'); if (d) d.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(OUT, 'dock-play-%d.png' % w))
        box = pg.evaluate("""() => {
          const out = {};
          const d = document.querySelector('#skymapView .tm-dock');
          const r = el => { if (!el) return null; const b = el.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
          out.dock = r(d);
          out.readout = r(d && d.querySelector('.tm-readout'));
          out.clock = r(d && d.querySelector('[data-tm-clock]'));
          out.quick = r(d && d.querySelector('.tm-quick'));
          out.dial = r(d && d.querySelector('[data-tm-dial]'));
          out.chips = [...(d ? d.querySelectorAll('.tm-chip') : [])].map(r);
          out.play = r(d && d.querySelector('.tm-play'));
          out.slide = r(d && d.querySelector('.tm-slide'));
          out.overX = (d ? d.scrollWidth - d.clientWidth : null);
          return out;
        }""")
        print(w, box)
        # 도감 쉬운 순
        pg.evaluate("() => { const s = document.querySelector('#sortSelect'); if (s) { s.value='diff'; s.dispatchEvent(new Event('change')); } }")
        pg.wait_for_timeout(1500)
        pg.evaluate("() => { const g = document.querySelector('#catalogGrid'); if (g) g.scrollIntoView({block:'start'}); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(OUT, 'catalog-diff-%d.png' % w))
        pg.evaluate("window.scrollBy(0, 620)")
        pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(OUT, 'catalog-diff-%db.png' % w))
        print('errs', errs[:2])
        ctx.close()
    br.close()
srv.shutdown()
