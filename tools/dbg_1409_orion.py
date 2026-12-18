#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 오리온 벨트 별 이름표 위치 확인(겹침 재현)"""
import json
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8899'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=1, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
                                     '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780}, permissions=['geolocation'])
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','1');}catch(e){}")
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html#today', wait_until='load')
    pg.wait_for_timeout(2000)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove()); }""")
    pg.fill('#dateInput', '2026-12-09')
    pg.fill('#timeInput', '22:00')
    pg.evaluate("() => { document.getElementById('timeInput').dispatchEvent(new Event('change',{bubbles:true})); }")
    pg.wait_for_timeout(1000)
    pg.evaluate("() => { location.hash = '#live'; }")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => window.LiveSky.setView(120, 35, 70)")
    pg.wait_for_timeout(1600)
    d = pg.evaluate("""() => {
      const cv = document.querySelector('#liveStage canvas'); const ctx = cv.getContext('2d');
      const mw = (f, t) => { ctx.save(); ctx.font = f; const w = ctx.measureText(t).width; ctx.restore(); return w; };
      return window.LiveSky.starLabels().map(s => ({ n: s.name, x: +s.x.toFixed(1), y: +s.y.toFixed(1),
        w: +mw('600 11px system-ui, sans-serif', s.name).toFixed(1), fixed: s.fixed }));
    }""")
    print(json.dumps(d, ensure_ascii=False, indent=1))
    pg.screenshot(path='/workspace/screenshots/afternoon1209/live-fixed-az120.png')
    br.close()
