#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 여러 방향에서 이름표가 '맞닿는'(간격 3px 미만) 쌍이 얼마나 되는지 표본 조사"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
VIEWS = [(207, 19, 70), (120, 35, 70), (60, 45, 70), (270, 30, 40), (180, 55, 90), (330, 20, 110)]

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
    if (gapX < 3 && gapY < 0) bad.push([a.k + ':' + a.n, b.k + ':' + b.n, +gapX.toFixed(1)]);
  }
  return { n: rows.length, bad: bad };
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
    pg.goto(BASE + '/mobile.html#live', wait_until='load')
    pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove()); }""")
    tot = 0
    for az, alt, fov in VIEWS:
        pg.evaluate("([a,b,f]) => window.LiveSky.setView(a, b, f)", [az, alt, fov])
        pg.wait_for_timeout(1500)
        d = pg.evaluate(JS)
        tot += len(d['bad'])
        print('az%3d alt%3d fov%3d labels=%2d touching=%d %s' % (az, alt, fov, d['n'], len(d['bad']),
              json.dumps(d['bad'][:4], ensure_ascii=False)))
    print('total touching pairs', tot)
    br.close()
