#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 점검 — 도감 상세 창 「🎯 라이브뷰에서 찾기」 실제 동작 확인 (audit_v3112_devices 셀렉터 누락 의심)"""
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
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.goto(BASE + ('/mobile.html' if W < 600 else '/desktop.html'), wait_until='load')
    pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove());
      const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")
    pg.evaluate("() => { location.hash = '#catalog'; }")
    pg.wait_for_timeout(1400)
    pg.fill('#searchInput', 'M42')
    pg.wait_for_timeout(900)
    pg.evaluate("() => { const c = document.querySelector('#catalogGrid .obj-card'); if (c) c.click(); }")
    pg.wait_for_timeout(1000)
    info = pg.evaluate("""() => { const m = document.getElementById('modal');
      const btns = [...m.querySelectorAll('button')].map(b => ({
        txt: b.textContent.trim().slice(0, 24),
        attrs: [...b.attributes].map(a => a.name).filter(n => n.startsWith('data-')),
        vis: !!(b.offsetParent) && b.getBoundingClientRect().height > 1 }));
      return { open: !m.hidden, btns: btns.filter(b => /찾기/.test(b.txt) || b.attrs.length) }; }""")
    print('modal', json.dumps(info, ensure_ascii=False))
    clicked = pg.evaluate("""() => { const m = document.getElementById('modal');
      const b = m.querySelector('[data-obj-aim]');
      if (!b) return 'no-btn';
      b.click(); return 'clicked'; }""")
    pg.wait_for_timeout(1800)
    after = pg.evaluate("""() => ({ screen: document.body.dataset.screen, hash: location.hash,
      modalHidden: document.getElementById('modal').hidden,
      guide: (() => { const g = document.getElementById('liveGuide'); return g && !g.hidden ? g.innerText.replace(/\\s+/g,' ').slice(0, 90) : null; })() })""")
    print('click', clicked, json.dumps(after, ensure_ascii=False))
    print('errors', errs[:5])
    br.close()
