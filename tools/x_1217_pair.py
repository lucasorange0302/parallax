#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 「관측지 고르기」 전·후 비교 캡처(390·360·1280).

  python3 tools/x_1217_pair.py                    # 로컬(after)
  python3 tools/x_1217_pair.py https://… after    # 실서버
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = (sys.argv[2] if len(sys.argv) > 2 else 'after')
SHOT = pathlib.Path('/workspace/screenshots') / 'v3178'
SHOT.mkdir(parents=True, exist_ok=True)

PICK = r"""() => {
  const s = document.getElementById('provinceSelect');
  const d = document.getElementById('districtSelect');
  s.value = 'spots'; s.dispatchEvent(new Event('change', { bubbles: true }));
  const want = [...d.options].find(o => o.textContent.indexOf('서산 류방택') >= 0);
  if (!want) return JSON.stringify({ err: 'no option', n: d.options.length });
  d.value = want.value; d.dispatchEvent(new Event('change', { bubbles: true }));
  const r = d.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  const cs = getComputedStyle(d);
  c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  return JSON.stringify({ sel: d.selectedOptions[0].textContent, w: Math.round(r.width),
    need: Math.round(c.measureText(d.selectedOptions[0].textContent).width),
    avail: Math.round(r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 30) });
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
                page = 'mobile.html' if mob else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "localStorage.setItem('bw.cookie.hidden.v1','1');"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1700)
                print(w, 'spots 선택 전:', pg.evaluate("""() => { const d = document.getElementById('districtSelect');
                    const r = d.getBoundingClientRect(); return JSON.stringify({ txt: d.selectedOptions[0].textContent, w: Math.round(r.width),
                      avail: Math.round(r.width - 54) }); }"""))
                print(w, '명소 선택:', pg.evaluate(PICK))
                pg.wait_for_timeout(1200)
                pg.evaluate("window.scrollTo(0, 0)")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / ('%s_%d_picker_spot.png' % (TAG, w))))
                pg.evaluate("""(() => { const p = document.getElementById('controlPanel'); if (p) p.scrollIntoView({block: 'center'}); })()""")
                pg.wait_for_timeout(500)
                try:
                    el = pg.query_selector('#controlPanel')
                    el.screenshot(path=str(SHOT / ('%s_%d_picker_panel.png' % (TAG, w))))
                except Exception as e:
                    print('panel shot 실패', e)
                if w == 390:
                    pg.evaluate("location.hash = '#mysky'")
                    pg.wait_for_timeout(1200)
                    pg.screenshot(path=str(SHOT / ('%s_390_mysky_search.png' % TAG)),
                                  clip={'x': 14, 'y': 350, 'width': 362, 'height': 90})
                    pg.evaluate("location.hash = '#learn'")
                    pg.wait_for_timeout(1200)
                    pg.screenshot(path=str(SHOT / ('%s_390_learn_search.png' % TAG)),
                                  clip={'x': 14, 'y': 620, 'width': 362, 'height': 120})
                print('errs', errs[:3])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
