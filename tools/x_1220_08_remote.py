#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.208 실서버 스크린샷 — Vercel · GitHub Pages (vercel_* / pages_* 11장씩)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3208_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        # 기능 찾기
        pg.evaluate("()=>{ document.querySelector('#tabMore').click(); }"); pg.wait_for_timeout(450)
        pg.fill('#siteFind', '달력'); pg.wait_for_timeout(340)
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(160)
        pg.screenshot(path=str(OUT / ('%s_sitefind_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); if(!m.hidden) document.getElementById('tabMore').click(); }"); pg.wait_for_timeout(350)
        # 장비 단계 탭
        pg.evaluate("()=>{ const t=document.querySelector('#tierTabs .tier-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(260)
        pg.screenshot(path=str(OUT / ('%s_tier_390.png' % tag)))
        # 도감 탭 End
        pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ const t=document.querySelector('.cat-tabs'); if(t) t.scrollIntoView({block:'center', behavior:'instant'}); document.getElementById('tabObjects').focus(); }")
        pg.keyboard.press('End'); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / ('%s_catalog_tab_390.png' % tag)))
        # 학습관 탭 End
        pg.evaluate("()=>{ location.hash = '#learn'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ document.querySelector('.learn-tab').scrollIntoView({block:'center', behavior:'instant'}); document.querySelector('.learn-tab').focus(); }")
        pg.keyboard.press('End'); pg.wait_for_timeout(280)
        pg.screenshot(path=str(OUT / ('%s_learn_tab_390.png' % tag)))
        # 실험실 탭
        pg.evaluate("()=>{ location.hash = '#lab'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const t=document.querySelector('.lab-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
        pg.screenshot(path=str(OUT / ('%s_lab_tab_390.png' % tag)))
        # 마이페이지 탭
        pg.evaluate("()=>{ location.hash = '#mypage'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const t=document.querySelector('#mpTabs [data-mp-tab]'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(240)
        pg.screenshot(path=str(OUT / ('%s_mypage_tab_390.png' % tag)))
        ctx.close()

        # 1280
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_today_1280.png' % tag)))
        pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
        pg.fill('#siteFind', '달력'); pg.wait_for_timeout(340)
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(160)
        pg.screenshot(path=str(OUT / ('%s_sitefind_1280.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); if(!m.hidden) document.getElementById('btnMore').click(); }"); pg.wait_for_timeout(320)
        pg.evaluate("()=>{ const t=document.querySelector('#tierTabs .tier-tab'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
        pg.screenshot(path=str(OUT / ('%s_tier_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash = '#learn'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
        pg.keyboard.press('End'); pg.wait_for_timeout(280)
        pg.screenshot(path=str(OUT / ('%s_learn_tab_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
