#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 탐색 — 화면별 텍스트 덤프(문구·수치 어색함 찾기용)"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
W = 390
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
VIEWS = sys.argv[2].split(',') if len(sys.argv) > 2 else ['live', 'catalog', 'records', 'guide', 'manual', 'calendar']

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': W, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=UA,
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780},
                         permissions=['geolocation'])
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto(BASE + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(2200)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove());
      const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")
    for v in VIEWS:
        pg.evaluate("(h) => { location.hash = h; }", v)
        pg.wait_for_timeout(1500)
        txt = pg.evaluate("""(v) => { const s = document.querySelector('main > section[data-view="'+v+'"]');
          if (!s) return null; return s.innerText.replace(/\\n{3,}/g, '\\n\\n').slice(0, 2600); }""", v)
        print('=' * 20, v, '=' * 20)
        print(txt)
    print('errors', errs[:6])
    br.close()
