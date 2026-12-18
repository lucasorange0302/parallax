#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 라이브 하늘 이름표 실제 픽셀 폭 측정(dpr=1): 재어 둔 폭과 그려진 폭이 같은지"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = '/workspace/screenshots/afternoon1209'
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=1, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
                                     '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780}, permissions=['geolocation'])
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','1'); } catch (e) {}")
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html#live', wait_until='load')
    pg.wait_for_timeout(2600)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove());
      const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")
    pg.evaluate("(a) => window.LiveSky.setView(a, 19, 70)", 207)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT + '/live-dpr1.png')
    info = pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas') || document.querySelector('#liveStage canvas');
      const r = cv.getBoundingClientRect();
      return { box: [r.x, r.y, r.width, r.height], w: cv.width, h: cv.height };
    }""")
    print(json.dumps(info))
    br.close()
