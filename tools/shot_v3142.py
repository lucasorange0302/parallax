#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""임시 — 은하수·동양 별자리 시각 확인 스크린샷."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

SHOT = pathlib.Path('/workspace/screenshots/v3142'); SHOT.mkdir(parents=True, exist_ok=True)
srv, base = T.local_server()
errs = []

def mk(br, w, h, mobile):
    ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=mobile,
                         locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=T.UA if mobile else None, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');"
                        "localStorage.setItem('bw.locSkip','1');}catch(e){}")
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' else None)
    return pg

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    pg = mk(br, 390, 844, True)
    pg.goto(base + '/mobile.html#live', wait_until='load')
    pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]');
        if(b) b.click(); const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }""")
    pg.evaluate("() => OneulBam.setViewDate('2026-07-20','23:30')")
    pg.wait_for_timeout(1200)
    # 은하 중심(궁수자리) 방향
    pg.evaluate("() => { window.LiveSky.state(); }")
    pg.evaluate("""() => { const a=document.getElementById('liveAz'), b=document.getElementById('liveAlt');
        if(a){a.value=190;a.dispatchEvent(new Event('input',{bubbles:true}));}
        if(b){b.value=28;b.dispatchEvent(new Event('input',{bubbles:true}));} }""")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(SHOT / 'chk_live_mw.png'))
    print('mw stats', pg.evaluate("() => window.MWSTATS ? MWSTATS() : null"))
    # 동양
    pg.evaluate("() => document.getElementById('liveCultureBtn').click()")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=str(SHOT / 'chk_live_east.png'))
    # 전천 지도 (밤) — 먼저 서양으로 되돌려 서양 지도를 찍습니다
    pg.evaluate("() => { const b=document.getElementById('liveCultureBtn'); if (b && b.getAttribute('aria-pressed')==='true') b.click(); }")
    pg.wait_for_timeout(900)
    pg.evaluate("() => { location.hash='#skymap'; }")
    pg.wait_for_timeout(2500)
    pg.screenshot(path=str(SHOT / 'chk_map_west.png'))
    pg.evaluate("() => document.getElementById('skyCultureBtn').click()")
    pg.wait_for_timeout(2000)
    pg.screenshot(path=str(SHOT / 'chk_map_east.png'))
    # 상세 창 — 동양 유래
    pg.evaluate("() => OneulBam.openConstellation('Cas')")
    pg.wait_for_timeout(1200)
    print('cas myth', len(pg.evaluate("() => (document.querySelector('#mdMythSection .md-myth-p[data-myth=\"west\"]')||{}).textContent") or ''))
    pg.evaluate("() => { const m=document.getElementById('mdMythBtn'); if(m) m.click(); }")
    pg.wait_for_timeout(800)
    print('cas east', (pg.evaluate("() => (document.querySelector('#mdMythSection .md-myth-p[data-myth=\"east\"]')||{}).textContent") or '')[:160])
    pg.screenshot(path=str(SHOT / 'chk_modal_east.png'))
    pg.evaluate("() => { const c=document.getElementById('modalClose'); if(c) c.click(); }")
    pg.wait_for_timeout(400)
    # 도감 동양 카드
    pg.evaluate("() => { location.hash='#constellations'; }")
    pg.wait_for_timeout(1200)
    print('east cards', pg.evaluate("() => document.querySelectorAll('#conGrid .east-card').length"))
    pg.screenshot(path=str(SHOT / 'chk_catalog_east.png'))
    print('errs', errs[:8])
    br.close()
srv.shutdown()
