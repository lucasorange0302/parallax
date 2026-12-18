#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 이름표 상자 계산: 캔버스 실제 크기·dpr·measureText 로 겹침 여부 확인"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
JS = r"""() => {
  const cv = document.getElementById('liveCanvas') || document.querySelector('#liveStage canvas');
  const st = window.LiveSky.state ? window.LiveSky.state() : {};
  const stars = window.LiveSky.starLabels(), dso = window.LiveSky.dsoLabels(), cons = window.LiveSky.conLabels();
  const ctx = cv.getContext('2d');
  const mw = (font, t) => { ctx.save(); ctx.font = font; const w = ctx.measureText(t).width; ctx.restore(); return w; };
  const rows = [];
  const push = (kind, nm, x, y, font, align) => {
    const w = mw(font, nm);
    const bx = align === 'center' ? { x: x - w / 2, y: y - 9, w: w, h: 13 } : { x: x, y: y - 9, w: w, h: 13 };
    rows.push({ kind, nm, x: +x.toFixed(1), y: +y.toFixed(1), w: +w.toFixed(1), bx });
  };
  cons.forEach(c => push('con', c.name, c.x, c.y, (c.rank === 1 ? '700 12px' : c.rank === 2 ? '600 10.5px' : '600 9.5px') + ' system-ui, sans-serif', 'center'));
  stars.forEach(s => push('star', s.name, s.x, s.y, '600 11px system-ui, sans-serif', 'left'));
  dso.forEach(d => push('dso', d.name, d.x, d.y, '600 10px system-ui, sans-serif', 'left'));
  const ov = [];
  for (let i = 0; i < rows.length; i++) for (let j = i + 1; j < rows.length; j++) {
    const a = rows[i].bx, b = rows[j].bx;
    if (a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y)
      ov.push([rows[i].kind + ':' + rows[i].nm, rows[j].kind + ':' + rows[j].nm]);
  }
  return { canvas: cv ? { w: cv.width, h: cv.height, cw: cv.clientWidth, ch: cv.clientHeight } : null,
           dpr: window.devicePixelRatio, fov: st.fov, letterspacing: cv ? getComputedStyle(cv).letterSpacing : null,
           rows, ov };
}"""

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
    pg.evaluate("(a) => window.LiveSky.setView(a, 19, 70)", 207)
    pg.wait_for_timeout(1800)
    d = pg.evaluate(JS)
    print('canvas', d['canvas'], 'dpr', d['dpr'], 'fov', d['fov'], 'ls', d['letterspacing'])
    for r in d['rows']:
        print('%-5s %-22s x=%6.1f y=%6.1f w=%6.1f box=%s' % (r['kind'], r['nm'], r['x'], r['y'], r['w'],
              json.dumps({k: round(v, 1) for k, v in r['bx'].items()})))
    print('overlaps', d['ov'])
    br.close()
