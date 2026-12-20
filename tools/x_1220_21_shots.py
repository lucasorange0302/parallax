#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.213 before/after 스크린샷 — before=v3.212 실서버 · after=v3.213 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3214'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

def shot(pg, name):
    pg.screenshot(path=str(SHOT / ('%s_%s.png' % (prefix, name))))

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 1900 if MODE == "before" else 1700
    wS = 720 if MODE == 'before' else 600

    # 390 20 screens
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    shot(pg, 'today_390')
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(wS if st not in ('live','skymap','sites','spacearchive','news') else wS + 450)
        shot(pg, '%s_390' % st)

    # 검색칸 초점 — 내 사진(#msSearch) · 공지(#ntQuery)
    pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const i=document.getElementById('msSearch'); i.scrollIntoView({block:'center'}); i.focus(); }"); pg.wait_for_timeout(300)
    shot(pg, 'search_ms_focus_390')
    pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const i=document.getElementById('ntQuery'); i.scrollIntoView({block:'center'}); i.focus(); }"); pg.wait_for_timeout(300)
    shot(pg, 'search_nt_focus_390')

    # 기능 찾기 초점
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }"); pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(280)
    shot(pg, 'sitefind_focus_390')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # 건너뛰기 — 관측 일정에서 링크 초점 → Enter
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
    pg.evaluate("()=>{ document.querySelector('.skip-link').focus(); }"); pg.wait_for_timeout(250)
    shot(pg, 'skip_link_focus_390')
    pg.keyboard.press('Enter'); pg.wait_for_timeout(500)
    shot(pg, 'skip_after_390')
    ctx.close()

    # redlight 390 calendar
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700); shot(pg, 'red_calendar_390')
    ctx.close()

    # 1280 desktop
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0); shot(pg, 'today_1280')
    for st in ('catalog', 'mysky', 'guide', 'calendar', 'notices'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(wS + 250 if st not in ('calendar', 'notices') else wS + 400)
        shot(pg, '%s_1280' % st)
    pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const i=document.getElementById('msSearch'); i.focus(); }"); pg.wait_for_timeout(300)
    shot(pg, 'search_ms_focus_1280')
    ctx.close()

    # 768 tablet
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0); shot(pg, 'catalog_768')
    ctx.close()
    br.close()
    if MODE != 'before': srv.shutdown()
print('done shots', MODE)
