#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.207 before/after 스크린샷 — before=v3.206 실서버 · after=v3.207 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3207'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2200 if MODE == 'before' else 1700
    wS = 700 if MODE == 'before' else 560

    # 390 — 메뉴 키보드: 열기 → ArrowDown×3
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_390.png' % prefix)))

    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    pg.screenshot(path=str(SHOT / ('%s_menu_390.png' % prefix)))
    for _ in range(3):
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(80)
    pg.screenshot(path=str(SHOT / ('%s_menu_arrow_390.png' % prefix)))
    # scroll down, close, reopen via keyboard → top?
    pg.evaluate("()=>{ document.getElementById('moreMenu').scrollTop = 500; }"); pg.wait_for_timeout(120)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(340)
    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    pg.screenshot(path=str(SHOT / ('%s_menu_scroll_390.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(340)

    # 390 — 20화면 전수
    pg.evaluate("()=>{ location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(500)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (prefix, st))))
    ctx.close()

    # 390 — 달력 초점 이동
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("""()=>{ const c=document.querySelector('#skcGrid button.skc-day:not(.is-out)'); if(c){ c.scrollIntoView({block:'center', behavior:'instant'}); c.focus(); } }""")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(90)
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(140)
    pg.screenshot(path=str(SHOT / ('%s_calendar_focus_390.png' % prefix)))
    ctx.close()

    # 390 — 학습관 허브 탭 End
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ document.querySelector('#hubTab-learn').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(120)
    pg.screenshot(path=str(SHOT / ('%s_learn_tab_390.png' % prefix)))
    ctx.close()

    # 390 — 구름 차트 안내(문구) · 설명서 팁(문구)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ const e=document.querySelector('.cc-hint'); if (e) { e.scrollIntoView({block:'center', behavior:'instant'}); } }")
    pg.wait_for_timeout(350)
    pg.screenshot(path=str(SHOT / ('%s_cloud_hint_390.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#manual'; }"); pg.wait_for_timeout(wS + 300)
    pg.evaluate("()=>{ const e=[...document.querySelectorAll('.mn-find-tip')][1]; if (e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(350)
    pg.screenshot(path=str(SHOT / ('%s_manual_tip_390.png' % prefix)))
    ctx.close()

    # 1280 — 메뉴 키보드 · 달력
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(100)
    pg.screenshot(path=str(SHOT / ('%s_menu_1280.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
    pg.evaluate("()=>{ location.hash = '#calendar'; }"); pg.wait_for_timeout(wS + 600)
    pg.evaluate("""()=>{ const c=document.querySelector('#skcGrid button.skc-day:not(.is-out)'); if(c){ c.scrollIntoView({block:'center', behavior:'instant'}); c.focus(); } }""")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(120)
    pg.screenshot(path=str(SHOT / ('%s_calendar_focus_1280.png' % prefix)))
    ctx.close()

    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done shots', MODE)
