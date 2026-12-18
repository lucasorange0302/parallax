#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.148 — 오늘 밤 고도 곡선 눈으로 확인: 인스펙터(전천 지도)·라이브 카드·모달."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3148probe')
SHOT.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

INFO = """() => {
  const b = document.querySelector('[data-alt-curve] canvas');
  if (!b) return null;
  const r = b.getBoundingClientRect();
  const d = b.dataset;
  return {w: r.width, h: r.height, peak: d.peakAlt, peakT: d.peakTime, px: d.peakX, py: d.peakY,
    hz: d.horizonY, th: d.threshY, gf: d.goodFrom, gt: d.goodTo, never: d.neverUp, nx: d.nowX,
    na: d.nowAlt, start: d.start, end: d.end, sum: (document.querySelector('[data-ac-line]')||{}).textContent,
    top: (document.querySelector('[data-ac-peak]')||{}).textContent, aria: b.getAttribute('aria-label')};
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    # ① 전천 지도 인스펙터
    for (w, h, m) in [(390, 844, True), (1280, 800, False)]:
        f = 'mobile.html' if m else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, f, '#skymap', viewport=(w, h), mobile=m)
        pg.wait_for_timeout(2600)
        for oid in ['m42', 'sirius', 'moon']:
            pg.evaluate("(id) => OneulBam.showInspector(%s, id)" % ("'dso'" if oid != 'moon' else "'moon'"), oid)
            pg.wait_for_timeout(400)
            print(oid, w, pg.evaluate(INFO))
            pg.evaluate("() => document.querySelector('[data-alt-curve]').scrollIntoView({block: 'center'})")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(SHOT / ('curve_%s_%d.png' % (oid, w))))
        pg.evaluate("() => OneulBam.showInspector('con', 'Ori')")
        pg.wait_for_timeout(400)
        print('con', w, pg.evaluate(INFO))
        pg.evaluate("() => document.querySelector('[data-alt-curve]').scrollIntoView({block: 'center'})")
        pg.wait_for_timeout(250)
        pg.screenshot(path=str(SHOT / ('curve_con_%d.png' % w)))
        print('errs', errs[:3])
        ctx.close()
    # ② 라이브 카드(모달)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#skymap', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(2600)
    pg.evaluate("() => OneulBam.skyCard({name: '리겔', sub: '항성 · 오리온자리', raH: 5.4188, decD: -8.2016, mag: 0.18})")
    pg.wait_for_timeout(700)
    print('card', pg.evaluate(INFO), errs[:2])
    pg.evaluate("() => document.querySelector('[data-alt-curve]').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(SHOT / ('curve_card_390.png')))
    ctx.close()
    br.close()
    if srv:
        srv.shutdown()
