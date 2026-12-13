#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.157 — 동양 별자리 그림 배치를 눈으로 보는 점검(스크린샷 · 콘솔).

  python3 tools/see_v3157.py [태그]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOT = pathlib.Path('/workspace/screenshots/v3157')
SHOT.mkdir(parents=True, exist_ok=True)

EA = """() => {
  const e = LiveSky.eastArt();
  return { on: e.on, ready: e.ready, drawn: e.drawn,
           items: (e.items||[]).map(a => ({ id: a.id, kind: a.kind, name: a.name,
                     nearest: a.nearest, fade: a.fade, alpha: a.alpha,
                     center: a.center, corners: a.corners, cells: a.cells })) };
}"""

VIEWS = [('qinglong_head', 202.5, -5.9, 50), ('qinglong_mid', 240.4, -23.7, 60),
         ('xuanwu_head', 281.3, -26.3, 55), ('xuanwu_mid', 320.9, -0.2, 60),
         ('baihu_head', 84.0, -1.4, 55), ('baihu_mid', 41.5, 28.0, 60),
         ('zhuque_head', 100.3, 20.3, 55), ('zhuque_mid', 142.0, -5.9, 60),
         ('wide', 140.0, -5.0, 110)]


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else 'now'
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        pg.evaluate("() => { Eastern.set(true); ConArt.set(true); EastArt.load(); }")
        pg.wait_for_timeout(2000)
        for name, ra, dec, fov in VIEWS:
            pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
            pg.wait_for_timeout(250)
            pg.evaluate("(v) => LiveSky.setView(null, null, v[2], 0)", [ra, dec, fov])
            pg.evaluate("() => { try { LiveSky.aimClear(); } catch (e) {} }")
            pg.wait_for_timeout(1500)
            st = pg.evaluate(EA)
            print(name, {k: st[k] for k in ('on', 'ready', 'drawn')})
            for a in st['items']:
                print('   ', a['id'], a['kind'], 'nearest', a['nearest'], 'fade', a['fade'],
                      'alpha', a['alpha'], 'center', a['center'], 'cells', a.get('cells'))
            pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (tag, name))))
        print('오류:', errs[:5])
        ctx.close()
        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
