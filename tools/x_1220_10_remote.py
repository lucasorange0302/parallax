#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.209 실서버 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3209_remote'); OUT.mkdir(parents=True, exist_ok=True)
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
        # 마이페이지 · 로그인 창 — 탭 키보드(회원가입으로)
        pg.evaluate("()=>{ location.hash = '#mypage'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_mypage_390.png' % tag)))
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
        pg.wait_for_timeout(600)
        pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(240)
        pg.screenshot(path=str(OUT / ('%s_auth_tab_390.png' % tag)))
        pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(300)
        # 달력 · 기록관 · 내가 찍은 하늘 (다듬은 문구)
        for st in ('calendar', 'records', 'mysky'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(1000)
            pg.screenshot(path=str(OUT / ('%s_%s_390.png' % (tag, st))))
        # 갤러리 모달 — 썸네일 ArrowRight
        pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
        pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }"); pg.wait_for_timeout(1000)
        for _ in range(18):
            n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): 0; }")
            if n and n >= 2: break
            pg.wait_for_timeout(500)
        pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.wait_for_timeout(220)
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(420)
        pg.screenshot(path=str(OUT / ('%s_gallery_tab_390.png' % tag)))
        ctx.close()

        # 1280
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_today_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash = '#mypage'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; if(b) b.click(); }")
        pg.wait_for_timeout(550)
        pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
        pg.screenshot(path=str(OUT / ('%s_auth_tab_1280.png' % tag)))
        pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(300)
        pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1200)
        pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }"); pg.wait_for_timeout(1000)
        for _ in range(18):
            n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): 0; }")
            if n and n >= 2: break
            pg.wait_for_timeout(500)
        pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(420)
        pg.screenshot(path=str(OUT / ('%s_gallery_tab_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
