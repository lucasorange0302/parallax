#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.207 실서버 스크린샷 — Vercel · GitHub Pages (vercel_* / pages_* 7장씩)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3207_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390 — 메뉴 키보드(열기 · ArrowDown×3) · 달력 초점 · 오늘 밤 · 설명서 팁
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
        pg.screenshot(path=str(OUT / ('%s_menu_390.png' % tag)))
        for _ in range(3):
            pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(80)
        pg.screenshot(path=str(OUT / ('%s_menu_arrow_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
        pg.evaluate("()=>{ location.hash = '#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1200)
        pg.evaluate("""()=>{ const c=document.querySelector('#skcGrid button.skc-day:not(.is-out)'); if(c){ c.scrollIntoView({block:'center', behavior:'instant'}); c.focus(); } }""")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(90)
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(140)
        pg.screenshot(path=str(OUT / ('%s_calendar_focus_390.png' % tag)))
        pg.evaluate("()=>{ location.hash = '#manual'; }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const e=[...document.querySelectorAll('.mn-find-tip')][1]; if (e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
        pg.wait_for_timeout(350)
        pg.screenshot(path=str(OUT / ('%s_manual_tip_390.png' % tag)))
        ctx.close()
        # 1280 — 메뉴 키보드 · 달력 초점
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(100)
        pg.screenshot(path=str(OUT / ('%s_menu_1280.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
        pg.evaluate("()=>{ location.hash = '#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1200)
        pg.evaluate("""()=>{ const c=document.querySelector('#skcGrid button.skc-day:not(.is-out)'); if(c){ c.scrollIntoView({block:'center', behavior:'instant'}); c.focus(); } }""")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(120)
        pg.screenshot(path=str(OUT / ('%s_calendar_focus_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
