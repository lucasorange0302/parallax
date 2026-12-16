#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 스크린샷 — 12/31 고정 예보의 추천 줄 · 레드라이트 지도 독도 점

  python3 tools/shots_v3177.py "" before      # 로컬(=수정한 판)
  python3 tools/shots_v3177.py https://parallax-kr.vercel.app before   # 실서버(수정 전 판)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
import test_v3175 as V
import test_v3177 as W
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
PREFIX = sys.argv[2] if len(sys.argv) > 2 else ''
SHOT = pathlib.Path('/workspace/screenshots') / ('v3177_remote' if BASE else 'v3177')
SHOT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        # ① 12/31 고정 예보 — 추천 줄과 시각별 지수 띠
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                    init_extra=V.WX_FIX)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(1800)
        pg.evaluate("() => OneulBam.setViewDate('2026-12-31', '23:00')")
        pg.wait_for_timeout(1600)
        pg.evaluate("() => { const el=document.getElementById('cloudChart'); if(el) el.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(500)
        pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(SHOT / (PREFIX + 'best_1231_strip.png')))
        pg.evaluate("() => { const el=document.getElementById('heroSummary'); if(el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 70); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(SHOT / (PREFIX + 'best_1231_hero.png')))
        print('best ok', errs[:2])
        ctx.close()
        # ② 레드라이트 지도 — 독도 점
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(2400)
        pg.keyboard.press('r')
        pg.wait_for_timeout(700)
        pg.evaluate("""() => {
          const d = document.querySelector('.kr-dokdo circle');
          if (d) { const r = d.getBoundingClientRect();
            window.scrollTo(0, r.top + window.scrollY - 200); }
        }""")
        pg.wait_for_timeout(600)
        pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(SHOT / (PREFIX + 'red_sites_dokdo.png')))
        box = pg.evaluate("""() => { const d = document.querySelector('.kr-dokdo circle'); if (!d) return null;
          const r = d.getBoundingClientRect(); return {x:r.left, y:r.top, w:r.width, h:r.height}; }""")
        print('dokdo box', box)
        if box:
            x, y = max(0, box['x'] - 90), max(0, box['y'] - 90)
            pg.screenshot(path=str(SHOT / (PREFIX + 'red_dokdo_zoom.png')),
                          clip={'x': x, 'y': y, 'width': 200, 'height': 200})
        print('sites ok', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
