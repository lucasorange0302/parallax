#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 라이브 하늘 이름표 겹침 조사: 같은 방향(방위 207°·고도 19°·70°)에서 쓴 이름표 목록"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
AZ = float(sys.argv[2]) if len(sys.argv) > 2 else 207
ALT = float(sys.argv[3]) if len(sys.argv) > 3 else 19

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=2, locale='ko-KR', timezone_id='Asia/Seoul',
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
    pg.evaluate("([a,b]) => { window.LiveSky.setView(a, b, 70); }", [AZ, ALT])
    pg.wait_for_timeout(1800)
    out = pg.evaluate("""() => {
      const L = window.LiveSky;
      const st = L.state ? L.state() : null;
      return { fov: st && st.fov,
               stars: L.starLabels(), cons: L.conLabels(), dso: L.dsoLabels(),
               labels: (document.getElementById('liveLabels')||{}).checked };
    }""")
    stars = out['stars'] or []
    dso = out['dso'] or []
    cons = out['cons'] or []
    print('fov', out['fov'], 'stars', len(stars), 'cons', len(cons), 'dso', len(dso))
    allL = [('con', c['name'], c['x'], c['y']) for c in cons] + \
           [('star', s['name'], s['x'], s['y']) for s in stars] + \
           [('dso', d['name'], d['x'], d['y']) for d in dso]
    # rough overlap: same-ish baseline within 12px and x ranges within 40px
    hits = []
    for i in range(len(allL)):
        for j in range(i + 1, len(allL)):
            a, b = allL[i], allL[j]
            if abs(a[3] - b[3]) <= 12 and abs(a[2] - b[2]) <= 60:
                hits.append([a, b])
    print(json.dumps({'near': hits[:12]}, ensure_ascii=False, indent=1))
    print('dso', json.dumps(dso[:14], ensure_ascii=False))
    print('stars', json.dumps([s for s in stars if abs(s['y'] - 0) < 2000][:20], ensure_ascii=False)[:1200])
    br.close()
