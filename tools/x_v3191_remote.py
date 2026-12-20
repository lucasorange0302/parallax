#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.191 — 실서버(Vercel) 대표 스크린샷 → screenshots/v3191_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3191_remote')
OUT.mkdir(parents=True, exist_ok=True)


def hide(pg):
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # 390 화면
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    hide(pg); pg.wait_for_timeout(2200)
    for st in ['today', 'calendar', 'sites', 'records', 'notices', 'manual', 'plan']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_390.png' % st)))
        print('saved r_%s_390' % st, flush=True)
    # 390 짝 — 일정 목록 제목·달 표기, 지도 발치, D-Day 레일
    pg.evaluate("(s) => { location.hash = '#' + s; }", 'calendar')
    pg.wait_for_timeout(1400)
    pg.evaluate("""() => { const it=[...document.querySelectorAll('#eventList .event-item')].find(e=>e.innerText.includes('금환일식')); if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'r_event_invis_390.png'))
    pg.evaluate("""() => { const it=[...document.querySelectorAll('#eventList .event-item')].find(e=>e.innerText.includes('작은곰자리(우르시드)')); if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'r_event_list2_390.png'))
    pg.evaluate("document.querySelector('#ddayRailCal').scrollIntoView({block:'start'}); window.scrollBy(0,-80)")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'r_dday_cal_390.png'))
    pg.evaluate("(s) => { location.hash = '#' + s; }", 'sites')
    pg.wait_for_timeout(1800)
    pg.evaluate("document.querySelector('.krmap-foot').scrollIntoView({block:'center'})")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'r_sites_foot_390.png'))
    print('saved paired 390', flush=True)
    ctx.close()

    # 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    hide(pg); pg.wait_for_timeout(2400)
    for st in ['today', 'calendar']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1600)
        pg.screenshot(path=str(OUT / ('r_%s_1280.png' % st)))
        print('saved r_%s_1280' % st, flush=True)
    ctx.close()

    # 레드라이트 — 1280 도감 탭, 390 오늘 밤 flag
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("document.querySelector('.cat-tabs').scrollIntoView({block:'center'})")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / 'r_red_cattab_1280.png'))
    ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("""() => { const f=[...document.querySelectorAll('.flag')].find(e=>e.innerText.trim()==='낮'); if(f) f.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / 'r_red_flag_390.png'))
    ctx.close()
    print('saved red', flush=True)
    br.close()
