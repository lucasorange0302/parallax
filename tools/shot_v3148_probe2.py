#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.148 점검용 — 화면 뷰포트 캡처 + 라이브뷰 상세 창(인스펙터) 캡처."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3148probe')
SHOT.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
what = sys.argv[2] if len(sys.argv) > 2 else 'insp'

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    if what == 'insp':
        for (w, h, m) in [(390, 844, True), (1280, 800, False)]:
            f = 'mobile.html' if m else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, f, '#skymap', viewport=(w, h), mobile=m)
            pg.wait_for_timeout(2500)
            for kind, key in [('dso', 'M042'), ('con', 'Ori'), ('planet', 'jupiter')]:
                pg.evaluate("([k, id]) => OneulBam.showInspector(k, id)", [kind, key])
                pg.wait_for_timeout(700)
                info = pg.evaluate("() => { const b = document.getElementById('skyInspector'); const r = b.getBoundingClientRect(); return {txt: (b.querySelector('.si-name')||{}).textContent, y: r.top + window.scrollY, h: r.height}; }")
                print('   ', kind, key, info)
                pg.evaluate("() => document.getElementById('skyInspector').scrollIntoView({block: 'center'})")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / ('insp_%s_%s_%d.png' % (kind, key or 'x', w))))
            print('insp errs', errs[:3])
            ctx.close()
    else:
        for v in what.split(','):
            for (w, h, m) in [(390, 844, True)]:
                f = 'mobile.html' if m else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, f, '#' + v, viewport=(w, h), mobile=m)
                pg.wait_for_timeout(3600)
                pg.screenshot(path=str(SHOT / ('vp_%s_%d.png' % (v, w))))
                pg.evaluate("() => window.scrollTo(0, Math.round(document.documentElement.scrollHeight*0.35))")
                pg.wait_for_timeout(500)
                pg.screenshot(path=str(SHOT / ('vp_%s_%d_b.png' % (v, w))))
                print(v, w, errs[:2])
                ctx.close()
    br.close()
    if srv:
        srv.shutdown()
