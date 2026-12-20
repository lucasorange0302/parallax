#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 실서버 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3212_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_catalog_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_calendar_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_records_390.png' % tag)))
        # notices keyboard focus
        pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const c=document.querySelector('#ntList .nt-card'); if(c){ c.scrollIntoView({block:'start'}); c.focus(); } }")
        pg.wait_for_timeout(220); pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
        pg.screenshot(path=str(OUT / ('%s_notices_focus_390.png' % tag)))
        pg.keyboard.press('Enter'); pg.wait_for_timeout(250)
        # guide table focus + scroll
        pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const t=document.querySelector('#guide .table-scroll'); if(t){ t.scrollIntoView({block:'center'}); t.focus(); } }")
        pg.wait_for_timeout(220)
        for _ in range(3): pg.keyboard.press('ArrowRight')
        pg.wait_for_timeout(260)
        pg.screenshot(path=str(OUT / ('%s_guide_table_390.png' % tag)))
        ctx.close()
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_records_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote')
