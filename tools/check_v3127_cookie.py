#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.127 쿠키가 화면 제목(h1·h2)을 가리는지 · 제대로 떠다니는지 빠르게 확인."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE_ARG = sys.argv[1] if len(sys.argv) > 1 else ''
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
VIEWS = (sys.argv[3] if len(sys.argv) > 3 else 'today,news,learn,lab,catalog,live').split(',')

SAMPLER = """() => {
  const c = SpaceUI.cookieFloat();
  if (!c.rect) return null;
  const heads = [];
  document.querySelectorAll('h1,h2').forEach(h => {
    const r = h.getBoundingClientRect();
    const cs = getComputedStyle(h);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.width < 20 || r.height < 8) return;
    if (r.bottom <= 0 || r.top >= innerHeight) return;
    heads.push({ left: r.left, top: r.top, right: r.right, bottom: r.bottom, t: (h.textContent || '').trim().slice(0, 18) });
  });
  const box = c.rect;
  let hit = null;
  for (const h of heads) {
    const ix = Math.min(box.right, h.right) - Math.max(box.left, h.left);
    const iy = Math.min(box.bottom, h.bottom) - Math.max(box.top, h.top);
    if (ix > 0 && iy > 0) { hit = h.t + ' ' + Math.round(ix) + 'x' + Math.round(iy); break; }
  }
  return { hit: hit, heads: heads.length, over: c.over, textOver: c.textOver, x: c.x, y: c.y };
}"""

srv, base = (None, BASE_ARG) if BASE_ARG else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
        for view in VIEWS:
            mobile = W < 700
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mobile else 'desktop.html', '#today',
                                        viewport=(W, 844 if mobile else 800), mobile=mobile)
            pg.evaluate("v => { location.hash = '#' + v; }", view)
            pg.wait_for_timeout(1600)
            frames = bad = 0
            path = 0
            prev = None
            worst = ''
            for i in range(120):                      # 약 24초
                pg.wait_for_timeout(200)
                m = pg.evaluate(SAMPLER)
                frames += 1
                if m and m['hit']:
                    bad += 1
                    worst = m['hit']
                if m and prev:
                    path += abs(m['x'] - prev[0]) + abs(m['y'] - prev[1])
                if m:
                    prev = (m['x'], m['y'])
            c = pg.evaluate("() => SpaceUI.cookieFloat()")
            print('%-8s %dpx frames=%d titleOver=%d (%s) path=%dpx pos=(%d,%d) errs=%s'
                  % (view, W, frames, bad, worst or '-', path, c['x'], c['y'], errs[:1]))
            ctx.close()
        br.close()
finally:
    if srv:
        srv.shutdown()
