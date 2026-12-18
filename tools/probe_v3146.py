#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.146 임시 탐침 — 별자리 그림 한 장 그리기: 중심·모서리 정확도와 조각남 확인."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path('/workspace/screenshots/v3146probe')
OUT.mkdir(parents=True, exist_ok=True)

READ = """() => (LiveSky.labelGuard().art || []).map(a => {
  const it = ConArt.item(a.abbr), aff = ConArt.affine(it);
  const w = it.w || 320, h = it.h || 320;
  function exp(px, py) {
    const sk = ConArt.pixelSky(it, aff, px, py);
    const p = LiveSky.screenOfRaw(sk.ra / 15, sk.dec);
    return p ? [p.x, p.y] : null;
  }
  function dev(pa, pb) {
    if (!pa || !pb) return null;
    return Math.round(Math.max(Math.abs(pa[0]-pb[0]), Math.abs(pa[1]-pb[1])) * 100) / 100;
  }
  const corners = [[0,0],[w,0],[w,h],[0,h]];
  return {
    abbr: a.abbr, ang: a.ang, fade: a.fade, alpha: a.alpha, parts: a.parts,
    box: a.box, center: a.center,
    dCenter: dev(a.center, exp(w/2, h/2)),
    dCorners: corners.map((q, i) => dev(a.corners[i], exp(q[0], q[1]))),
    fitMax: a.fitMax,
    drawCalls: (window.__drawCalls = (window.__drawCalls||0))
  };
})"""


def main():
    srv, base = T.local_server()
    print('==', base)
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True,
                                 has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul',
                                 user_agent=T.UA, service_workers='block', device_scale_factor=2)
            ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1');"
                                " localStorage.setItem('bw.deepExt','0');"
                                " localStorage.setItem('bw.live.conArt','1'); } catch (e) {}")
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            # drawImage 호출 수를 세어 '그림당 한 번'인지 확인
            pg.add_init_script("""
              (function () {
                const orig = CanvasRenderingContext2D.prototype.drawImage;
                window.__drawCalls = 0;
                CanvasRenderingContext2D.prototype.drawImage = function () {
                  window.__drawCalls++;
                  return orig.apply(this, arguments);
                };
              })();
            """)
            pg.goto(base + '/mobile.html#live', wait_until='load')
            pg.wait_for_timeout(3000)
            pg.evaluate("() => OneulBam.setViewDate('2026-12-12','18:30')")
            pg.wait_for_timeout(400)
            pg.evaluate("() => { if (window.__views) window.__views.go('live'); }")
            pg.wait_for_timeout(600)
            pg.evaluate("() => ConArt.set(true)")
            pg.wait_for_timeout(2600)
            for (az, alt, fov, name) in [(94, 53, 70, 'e53'), (315, 75, 70, 'nw75'), (0, 50, 68, 'north'), (180, 40, 140, 'wide140')]:
                pg.evaluate("(v) => LiveSky.setView(v[0], v[1], v[2], 0)", [az, alt, fov])
                pg.wait_for_timeout(1200)
                arts = pg.evaluate(READ)
                print('\n--- %s az=%s alt=%s fov=%s : %d arts' % (name, az, alt, fov, len(arts)))
                for a in arts:
                    print(json.dumps(a, ensure_ascii=False))
                pg.screenshot(path=str(OUT / ('p390_%s.png' % name)))
            print('\nerrs', errs[:4])
            br.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()
