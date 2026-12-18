#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 「앞으로 30일 별 보기 좋은 날」 후보·점수 확인 + 기상 캐시 상태"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': W, 'height': 844}, is_mobile=W < 600, has_touch=W < 600,
                         locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=UA if W < 600 else None,
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780},
                         permissions=['geolocation'])
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto(BASE + ('/mobile.html' if W < 600 else '/desktop.html') + '#today', wait_until='load')
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove());
      const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")
    # 구름 차트가 뜰 때까지(최대 20초)
    for i in range(40):
        pg.wait_for_timeout(500)
        st = pg.evaluate("() => { const c = document.getElementById('cloudChart'); return { n: c ? c.querySelectorAll('.cc-cols > *').length : 0, e: !!(c && c.querySelector('.cc-empty')) }; }")
        if st['n'] >= 10 or st['e']:
            break
    out = pg.evaluate("""() => {
      const t = s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\\s+/g,' ').trim() : null; };
      const cols = [...document.querySelectorAll('#cloudChart .cc-cols > *')].map(c => c.getAttribute('title') || c.innerText.replace(/\\s+/g,' ').slice(0, 40));
      return { score: t('#scoreVal') || t('.score-val') || null,
               scoreNote: t('#scoreNote') || null,
               best: t('#bestNights'),
               cloud: cols.slice(0, 16),
               cloudHead: t('#cloudChart') ? t('#cloudChart').slice(0, 160) : null,
               cloudNote: t('#cloudNote'),
               ls: Object.keys(localStorage).filter(k => /wx|weather|cloud/i.test(k)),
      };
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:3000])
    print('errors', errs[:5])
    br.close()
