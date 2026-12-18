#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 실제 겹침 사례 재현: 2026-12-09 14:26 · 방위 207°·고도 19°·70° 에서 두 이름표"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8899'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=2, locale='ko-KR', timezone_id='Asia/Seoul',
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
    pg.fill('#timeInput', '14:26')
    pg.evaluate("() => { document.getElementById('timeInput').dispatchEvent(new Event('change',{bubbles:true})); }")
    pg.wait_for_timeout(900)
    pg.evaluate("() => { location.hash = '#live'; }")
    pg.wait_for_timeout(1400)
    pg.evaluate("() => window.LiveSky.setView(207, 19, 70)")
    pg.wait_for_timeout(1600)
    d = pg.evaluate("""() => {
      const cv = document.querySelector('#liveStage canvas'); const ctx = cv.getContext('2d');
      const mw = (f, t) => { ctx.save(); ctx.font = f; const w = ctx.measureText(t).width; ctx.restore(); return w; };
      const stars = window.LiveSky.starLabels().filter(s => /카우스/.test(s.name));
      const dso = window.LiveSky.dsoLabels().filter(s => /나비|프톨레/.test(s.name));
      const out = { stars: stars.map(s => ({ n: s.name, x: +s.x.toFixed(1), y: +s.y.toFixed(1), w: +mw('600 11px system-ui, sans-serif', s.name).toFixed(1) })),
                    dso: dso.map(s => ({ n: s.name, x: +s.x.toFixed(1), y: +s.y.toFixed(1), w: +mw('600 10px system-ui, sans-serif', s.name).toFixed(1) })),
                    counts: { stars: window.LiveSky.starLabels().length, dso: window.LiveSky.dsoLabels().length } };
      return out;
    }""")
    print(json.dumps(d, ensure_ascii=False))
    pg.screenshot(path='/workspace/screenshots/afternoon1209/live-1426-after.png')
    br.close()
