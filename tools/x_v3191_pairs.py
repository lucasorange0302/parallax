#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.191 — before/after 짝 스크린샷. 인자: 접두사 [base]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'before'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3191')
OUT.mkdir(parents=True, exist_ok=True)


def hide(pg):
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, local = T.local_server()
    b = BASE or local

    # 1) 390 달력 — 제목 중복 / 달 표기
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("""() => { const it=[...document.querySelectorAll('#eventList .event-item')].find(e=>e.innerText.includes('금환일식')); if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_event_invis_390.png' % PREFIX)))
    pg.evaluate("""() => { const it=[...document.querySelectorAll('#eventList .event-item')].find(e=>e.innerText.includes('작은곰자리(우르시드)')); if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_event_list2_390.png' % PREFIX)))
    pg.evaluate("""() => { const el=document.querySelector('#nextEvent'); if(el) el.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_next_event_390.png' % PREFIX)))
    # D-Day 레일 (달력)
    pg.evaluate("""() => { const el=document.querySelector('#ddayRailCal'); if(el) el.scrollIntoView({block:'start'}); window.scrollBy(0,-80); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_dday_cal_390.png' % PREFIX)))
    errs.clear(); ctx.close()

    # 2) 390 오늘 밤 — D-Day 레일 (「달 가는 새벽달」·「달 약 95%」)
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("""() => { const el=document.querySelector('#ddayRail'); if(el) el.scrollIntoView({block:'start'}); window.scrollBy(0,-60); }""")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_dday_today_390.png' % PREFIX)))
    errs.clear(); ctx.close()

    # 3) 390 명소 — 지도 발치
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    hide(pg); pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const el=document.querySelector('.krmap-foot'); if(el) el.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_sites_foot_390.png' % PREFIX)))
    errs.clear(); ctx.close()

    # 4) 390 레드라이트 — .flag 「낮」
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("""() => { const f=[...document.querySelectorAll('.flag')].find(e=>e.innerText.trim()==='낮'); if(f) f.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_red_flag_390.png' % PREFIX)))
    errs.clear(); ctx.close()

    # 5) 1280 레드라이트 — 비활성 .cat-tab-num
    ctx, pg, errs = T.open_page(br, b, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    hide(pg); pg.wait_for_timeout(2000)
    pg.evaluate("document.querySelector('.cat-tabs').scrollIntoView({block:'center'})")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_red_cattab_1280.png' % PREFIX)))
    errs.clear(); ctx.close()

    br.close(); srv.shutdown()
print('pairs done', PREFIX, b)
