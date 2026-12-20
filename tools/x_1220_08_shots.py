#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.208 before/after 스크린샷 — before=v3.207 실서버 · after=v3.208 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3208'); SHOT.mkdir(parents=True, exist_ok=True)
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

    # ---- 390
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_390.png' % prefix)))

    # 기능 찾기 — 검색어 + ArrowDown
    pg.evaluate("()=>{ const b=document.querySelector('#tabMore'); b.click(); }"); pg.wait_for_timeout(450)
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(340)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(160)
    pg.screenshot(path=str(SHOT / ('%s_sitefind_390.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); if(!m.hidden){ document.getElementById('tabMore').click(); } }")
    pg.wait_for_timeout(350)

    # 오늘 밤 장비 단계 탭 — 화살표로 옮긴 자리
    pg.evaluate("""()=>{ const t=document.querySelector('#tierTabs .tier-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }""")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(260)
    pg.screenshot(path=str(SHOT / ('%s_tier_390.png' % prefix)))

    # 20화면 전수
    pg.evaluate("()=>{ location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(500)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (prefix, st))))
    ctx.close()

    # 도감 탭 End
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ const t=document.querySelector('.cat-tabs'); if(t) t.scrollIntoView({block:'center', behavior:'instant'}); document.getElementById('tabObjects').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(200)
    pg.screenshot(path=str(SHOT / ('%s_catalog_tab_390.png' % prefix)))
    ctx.close()

    # 학습관 탭 End → 실험실 · 교육 단계 · 천문학사 · 페이드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ document.querySelector('.learn-tab').scrollIntoView({block:'center', behavior:'instant'}); document.querySelector('.learn-tab').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(280)
    pg.screenshot(path=str(SHOT / ('%s_learn_tab_390.png' % prefix)))
    pg.keyboard.press('Home'); pg.wait_for_timeout(260)
    pg.evaluate("()=>{ const a=document.querySelector('.learn-level'); if(a){ a.scrollIntoView({block:'center', behavior:'instant'}); a.focus(); } }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(260)
    pg.screenshot(path=str(SHOT / ('%s_learn_levels_390.png' % prefix)))
    pg.evaluate("()=>{ const t=document.querySelector('.learn-tab[data-learn-tab=\"qna\"]'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(50)
    pg.screenshot(path=str(SHOT / ('%s_learn_fade_390.png' % prefix)))
    ctx.close()

    # 실험실 탭 ArrowRight
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ const t=document.querySelector('.lab-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
    pg.screenshot(path=str(SHOT / ('%s_lab_tab_390.png' % prefix)))
    ctx.close()

    # 마이페이지 탭 ArrowRight
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ const t=document.querySelector('#mpTabs [data-mp-tab]'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(240)
    pg.screenshot(path=str(SHOT / ('%s_mypage_tab_390.png' % prefix)))
    ctx.close()

    # ---- 1280
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_1280.png' % prefix)))
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(340)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(160)
    pg.screenshot(path=str(SHOT / ('%s_sitefind_1280.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); if(!m.hidden) document.getElementById('btnMore').click(); }"); pg.wait_for_timeout(320)
    pg.evaluate("()=>{ const t=document.querySelector('#tierTabs .tier-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
    pg.screenshot(path=str(SHOT / ('%s_tier_1280.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(wS + 400)
    pg.evaluate("()=>{ document.getElementById('tabObjects').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(200)
    pg.screenshot(path=str(SHOT / ('%s_catalog_tab_1280.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#learn'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(wS + 500)
    pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(280)
    pg.screenshot(path=str(SHOT / ('%s_learn_tab_1280.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#lab'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(wS + 300)
    pg.evaluate("()=>{ document.querySelector('.lab-tab').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
    pg.screenshot(path=str(SHOT / ('%s_lab_tab_1280.png' % prefix)))
    ctx.close()

    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done shots', MODE)
