#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""임시 스모크 — v3.142 로컬 확인 (동양 토글·은하수 스크린샷)."""
import functools, http.server, pathlib, socketserver, sys, threading, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOT = pathlib.Path('/workspace/screenshots/v3142'); SHOT.mkdir(parents=True, exist_ok=True)
srv, base = T.local_server()
print('base', base)
errs = []

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');}catch(e){}")
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' else None)
    pg.goto(base + '/mobile.html#live', wait_until='load')
    pg.wait_for_timeout(3000)
    print('version', pg.evaluate("() => (document.getElementById('appVer')||{}).textContent"))
    print('east btn', pg.evaluate("() => !!document.getElementById('liveCultureBtn')"))
    print('live state', pg.evaluate("() => window.LiveSky && LiveSky.east()"))
    print('conlabels west', len(pg.evaluate("() => LiveSky.conLabels()")))
    pg.screenshot(path=str(SHOT / 'smoke_live_west.png'))
    # 동양으로
    pg.evaluate("() => document.getElementById('liveCultureBtn').click()")
    pg.wait_for_timeout(1800)
    print('after toggle', pg.evaluate("() => window.LiveSky.east()"))
    print('labels', [x['name'] for x in pg.evaluate("() => LiveSky.conLabels()")][:8])
    pg.screenshot(path=str(SHOT / 'smoke_live_east.png'))
    # 지도
    pg.evaluate("() => { location.hash = '#skymap'; }")
    pg.wait_for_timeout(2200)
    print('map', pg.evaluate("() => LiveSky.map()"))
    print('map east groups', pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"eastcon:\"]').length"))
    print('map east labels', pg.evaluate("() => [...document.querySelectorAll('#skyMap text.sky-con-name')].length"))
    pg.screenshot(path=str(SHOT / 'smoke_map_east.png'))
    # 서양으로 되돌리기
    pg.evaluate("() => document.getElementById('skyCultureBtn').click()")
    pg.wait_for_timeout(1500)
    print('back west map', pg.evaluate("() => LiveSky.map()"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"]').length"))
    pg.screenshot(path=str(SHOT / 'smoke_map_west.png'))
    # 도감 상세 — 신화
    pg.evaluate("() => OneulBam.openConstellation('Ori')")
    pg.wait_for_timeout(1200)
    myth = pg.evaluate("() => (document.querySelector('#mdMythSection .md-myth-p[data-myth=\"west\"]')||{}).textContent")
    print('myth len', len(myth or ''), (myth or '')[:120])
    pg.screenshot(path=str(SHOT / 'smoke_modal_west.png'))
    print('errs', errs[:10])
    br.close()
srv.shutdown()
