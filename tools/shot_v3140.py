#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.140 스크린샷 — 도감 「별자리」 탭 서양/동양 · 상세 유래 · 레드라이트."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3140')
SHOT.mkdir(parents=True, exist_ok=True)
DISMISS = """() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true;
  const cf=document.getElementById('cookieFloat'); if(cf) cf.hidden=true;
  const t=document.getElementById('toast'); if(t) t.classList.remove('active'); }"""


def main(base):
    srv = None
    if not base:
        srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for m in ('west', 'east'):
            init = "try{localStorage.setItem('bw.culture.v1','%s')}catch(e){}" % m
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', init_extra=init)
            pg.evaluate(DISMISS)
            pg.evaluate("document.querySelector('[data-cat-tab=\"const\"]').click()")
            pg.wait_for_timeout(700)
            pg.evaluate(DISMISS)
            pg.evaluate("window.scrollTo(0, document.querySelector('#panelConstellations').getBoundingClientRect().top + window.scrollY - 70)")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(SHOT / ('v3140_mobile_%s.png' % m)))
            if m == 'east':
                pg.click('#conCultureBtn')
                pg.wait_for_timeout(700)
                pg.evaluate(DISMISS)
                pg.click('#conCultureBtn')
                pg.wait_for_timeout(700)
                pg.evaluate(DISMISS)
                # 상세 — 북두
                pg.fill('#conSearch', '북두')
                pg.wait_for_timeout(400)
                pg.evaluate("document.querySelector('#conGrid .east-card').click()")
                pg.wait_for_timeout(700)
                pg.evaluate(DISMISS)
                pg.screenshot(path=str(SHOT / 'v3140_mobile_east_modal.png'))
                pg.evaluate("document.querySelector('[data-east-aim-modal]').scrollIntoView({block:'center'})")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / 'v3140_mobile_east_modal_bottom.png'))
                pg.evaluate("document.querySelector('#mdMythBtn').click()")
                pg.wait_for_timeout(400)
                pg.screenshot(path=str(SHOT / 'v3140_mobile_east_modal_west.png'))
                pg.evaluate("document.querySelector('#modalClose').click()")
                pg.wait_for_timeout(300)
                # 레드라이트
                pg.evaluate("document.body.classList.add('red')")
                pg.fill('#conSearch', '')
                pg.wait_for_timeout(500)
                pg.evaluate(DISMISS)
                pg.screenshot(path=str(SHOT / 'v3140_mobile_east_red.png'))
                pg.evaluate("document.body.classList.remove('red')")
            ctx.close()
        # 서양 별자리 상세 — 동양 유래
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog')
        pg.evaluate(DISMISS)
        pg.evaluate("document.querySelector('[data-cat-tab=\"const\"]').click()")
        pg.wait_for_timeout(500)
        pg.fill('#conSearch', '거문고')
        pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#conGrid .con-card').click()")
        pg.wait_for_timeout(600)
        pg.evaluate(DISMISS)
        pg.evaluate("document.querySelector('#mdMythBtn').click()")
        pg.wait_for_timeout(400)
        pg.evaluate("document.querySelector('#mdMythSection').scrollIntoView({block:'center'})")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(SHOT / 'v3140_mobile_west_myth.png'))
        ctx.close()
        # 데스크톱 동양
        init = "try{localStorage.setItem('bw.culture.v1','east')}catch(e){}"
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800),
                                    mobile=False, init_extra=init)
        pg.evaluate(DISMISS)
        pg.evaluate("document.querySelector('[data-cat-tab=\"const\"]').click()")
        pg.wait_for_timeout(700)
        pg.evaluate(DISMISS)
        pg.screenshot(path=str(SHOT / 'v3140_desktop_east.png'))
        # 데스크톱 동양 상세
        pg.fill('#conSearch', '북두')
        pg.wait_for_timeout(400)
        pg.evaluate("document.querySelector('#conGrid .east-card').click()")
        pg.wait_for_timeout(700)
        pg.evaluate(DISMISS)
        pg.screenshot(path=str(SHOT / 'v3140_desktop_east_modal.png'))
        ctx.close()
        # 데스크톱 서양(복원)
        init = "try{localStorage.setItem('bw.culture.v1','west')}catch(e){}"
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800),
                                    mobile=False, init_extra=init)
        pg.evaluate(DISMISS)
        pg.evaluate("document.querySelector('[data-cat-tab=\"const\"]').click()")
        pg.wait_for_timeout(600)
        pg.evaluate(DISMISS)
        pg.screenshot(path=str(SHOT / 'v3140_desktop_west.png'))
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    print('done', sorted(p.name for p in SHOT.glob('v3140_*.png')))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '')
