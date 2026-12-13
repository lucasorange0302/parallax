#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.157 — 인트로(도입화면) 전/후 스크린샷 + 동작 점검.

  python3 tools/see_v3157_splash.py before|after
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3157')
SHOT.mkdir(parents=True, exist_ok=True)

STATE = """() => {
  const el = document.getElementById('bwSplash');
  if (!el) return { present: false };
  const cv = document.getElementById('bwSplashCanvas');
  const cs = getComputedStyle(el);
  const logo = el.querySelector('.bws-logo');
  const lr = logo ? logo.getBoundingClientRect() : null;
  return { present: true, out: el.classList.contains('is-out'), opacity: +cs.opacity,
           canvas: cv ? [cv.width, cv.height] : null,
           logo: lr ? [Math.round(lr.left), Math.round(lr.top), Math.round(lr.width), Math.round(lr.height)] : null,
           text: el.innerText.replace(/\\s+/g, ' ').trim().slice(0, 120),
           vw: innerWidth, vh: innerHeight };
}"""


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else 'now'
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
            ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                                 locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
            pg = ctx.new_page()
            pg.goto(base + '/' + page, wait_until='load')
            pg.wait_for_timeout(700)
            st = pg.evaluate(STATE)
            print(w, page, json.dumps(st, ensure_ascii=False)[:200])
            pg.screenshot(path=str(SHOT / ('splash_%s_%d.png' % (tag, w))))
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(SHOT / ('splash_%s_%d_b.png' % (tag, w))))
            # 2.8초 뒤 스스로 사라지는지
            pg.wait_for_timeout(2200)
            st2 = pg.evaluate(STATE)
            print('   4초 뒤:', json.dumps(st2, ensure_ascii=False)[:120])
            pg.screenshot(path=str(SHOT / ('splash_%s_%d_after.png' % (tag, w))))
            ctx.close()
        # 클릭하면 바로 건너뛰는지
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                             locale='ko-KR', service_workers='block')
        pg = ctx.new_page()
        pg.goto(base + '/mobile.html', wait_until='load')
        pg.wait_for_timeout(400)
        pg.mouse.click(195, 500)
        pg.wait_for_timeout(800)
        print('클릭 0.8초 뒤:', json.dumps(pg.evaluate(STATE), ensure_ascii=False)[:120])
        ctx.close()
        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
