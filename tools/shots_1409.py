#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 390·360 스크린샷(눈으로 보는 점검): 오늘밤·라이브·도감 상세(새 버튼)·기록관·설명서·학습관"""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = '/workspace/screenshots/afternoon1209'
os.makedirs(OUT, exist_ok=True)
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')


def shot(pg, name):
    pg.screenshot(path=os.path.join(OUT, name + '.png'), full_page=False)


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for W, H in [(390, 844), (360, 800)]:
        ctx = br.new_context(viewport={'width': W, 'height': H}, is_mobile=True, has_touch=True,
                             device_scale_factor=2, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=UA,
                             geolocation={'latitude': 37.5665, 'longitude': 126.9780},
                             permissions=['geolocation'])
        ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
        pg = ctx.new_page()
        pg.goto(BASE + '/mobile.html#today', wait_until='load')
        pg.wait_for_timeout(2600)
        pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
          document.querySelectorAll('.bww-back').forEach(e => e.remove());
          const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")
        shot(pg, 'w%d-today-top' % W)
        pg.evaluate("() => { document.getElementById('tonightTargets').scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(500)
        shot(pg, 'w%d-today-targets' % W)
        pg.evaluate("() => { document.getElementById('planetTable').scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        shot(pg, 'w%d-today-planets' % W)
        pg.evaluate("() => { document.getElementById('bestNights').scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        shot(pg, 'w%d-today-best' % W)

        pg.evaluate("() => { location.hash = '#catalog'; }")
        pg.wait_for_timeout(1500)
        pg.fill('#searchInput', 'M42')
        pg.wait_for_timeout(800)
        pg.evaluate("() => { const c = document.querySelector('#catalogGrid .obj-card'); if (c) c.click(); }")
        pg.wait_for_timeout(1000)
        shot(pg, 'w%d-catalog-modal-top' % W)
        pg.evaluate("""() => { const b = document.querySelector('#modalBody [data-obj-aim]');
          if (b) b.scrollIntoView({block:'center'}); }""")
        pg.wait_for_timeout(400)
        shot(pg, 'w%d-catalog-modal-aim' % W)
        pg.evaluate("() => { const x = document.getElementById('modalClose'); if (x) x.click(); }")

        pg.evaluate("() => { location.hash = '#records'; }")
        pg.wait_for_timeout(1500)
        shot(pg, 'w%d-records' % W)
        pg.evaluate("() => { location.hash = '#manual'; }")
        pg.wait_for_timeout(1200)
        shot(pg, 'w%d-manual' % W)
        pg.evaluate("() => { location.hash = '#live'; }")
        pg.wait_for_timeout(1600)
        shot(pg, 'w%d-live' % W)
        ctx.close()
    br.close()
    print('saved', sorted(os.listdir(OUT))[:20])
