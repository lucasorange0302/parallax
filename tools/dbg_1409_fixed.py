#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 고정 시각(2026-12-09 22:00)에서 이름표 개수·맞닿음 측정 (전/후 비교용)
   python3 tools/dbg_1409_fixed.py <base> [label]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8899'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = '/workspace/astronomy-site/tools/out/'
VIEWS = [(207, 19, 70), (120, 35, 70), (60, 45, 70), (270, 30, 40), (180, 55, 90), (330, 20, 110), (0, 30, 25)]

JS = r"""() => {
  const cv = document.querySelector('#liveStage canvas');
  const ctx = cv.getContext('2d');
  const mw = (f, t) => { ctx.save(); ctx.font = f; const w = ctx.measureText(t).width; ctx.restore(); return w; };
  const rows = [];
  window.LiveSky.conLabels().forEach(c => {
    const f = (c.rank === 1 ? '700 12px' : c.rank === 2 ? '600 10.5px' : '600 9.5px') + ' system-ui, sans-serif';
    const w = mw(f, c.name); rows.push({ k: 'con', n: c.name, x: c.x - w / 2, y: c.y - 9, w: w, h: 13 });
  });
  window.LiveSky.starLabels().forEach(s => {
    const w = mw('600 11px system-ui, sans-serif', s.name); rows.push({ k: 'star', n: s.name, x: s.x, y: s.y - 9, w: w, h: 13 });
  });
  window.LiveSky.dsoLabels().forEach(d => {
    const w = mw('600 10px system-ui, sans-serif', d.name); rows.push({ k: 'dso', n: d.name, x: d.x, y: d.y - 9, w: w, h: 13 });
  });
  const bad = [];
  for (let i = 0; i < rows.length; i++) for (let j = i + 1; j < rows.length; j++) {
    const a = rows[i], b = rows[j];
    const gapX = Math.max(a.x - (b.x + b.w), b.x - (a.x + a.w));
    const gapY = Math.max(a.y - (b.y + b.h), b.y - (a.y + a.h));
    if (gapX < 2 && gapY < 1) bad.push([a.k + ':' + a.n, b.k + ':' + b.n, +gapX.toFixed(1)]);
  }
  const st = window.LiveSky.state();
  return { n: rows.length, stars: window.LiveSky.starLabels().length, dso: window.LiveSky.dsoLabels().length,
           cons: window.LiveSky.conLabels().length, bad: bad, t: st.time, az: Math.round(st.az) };
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=1, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
                                     '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780}, permissions=['geolocation'])
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','1'); } catch (e) {}")
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html#today', wait_until='load')
    pg.wait_for_timeout(2200)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove()); }""")
    pg.fill('#dateInput', '2026-12-09')
    pg.fill('#timeInput', '22:00')
    pg.evaluate("() => { const t = document.getElementById('timeInput'); t.dispatchEvent(new Event('change', {bubbles:true})); }")
    pg.wait_for_timeout(1200)
    pg.evaluate("() => { location.hash = '#live'; }")
    pg.wait_for_timeout(1800)
    res = []
    for az, alt, fov in VIEWS:
        pg.evaluate("([a,b,f]) => window.LiveSky.setView(a, b, f)", [az, alt, fov])
        pg.wait_for_timeout(1400)
        d = pg.evaluate(JS)
        res.append({'az': az, 'alt': alt, 'fov': fov, 'n': d['n'], 'stars': d['stars'], 'dso': d['dso'],
                    'cons': d['cons'], 'bad': d['bad']})
        print('az%3d alt%3d fov%3d → %2d (별%d 성운%d 자리%d) 맞닿음 %d %s'
              % (az, alt, fov, d['n'], d['stars'], d['dso'], d['cons'], len(d['bad']),
                 json.dumps(d['bad'][:3], ensure_ascii=False)))
    tot = sum(len(r['bad']) for r in res)
    print('%s: total labels %d · touching %d' % (TAG, sum(r['n'] for r in res), tot))
    os.makedirs(OUT, exist_ok=True)
    open(OUT + 'labels_%s.json' % TAG, 'w', encoding='utf-8').write(json.dumps(res, ensure_ascii=False, indent=1))
    br.close()
