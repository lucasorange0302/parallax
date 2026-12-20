#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.213 실서버 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3213_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_calendar_390.png' % tag)))
        # skip link: focus → Enter → stays on calendar, heading focus
        pg.evaluate("()=>{ document.querySelector('.skip-link').focus(); }"); pg.wait_for_timeout(220)
        pg.screenshot(path=str(OUT / ('%s_skip_link_390.png' % tag)))
        pg.keyboard.press('Enter'); pg.wait_for_timeout(480)
        pg.screenshot(path=str(OUT / ('%s_skip_after_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_catalog_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ const i=document.getElementById('msSearch'); i.scrollIntoView({block:'center'}); i.focus(); }"); pg.wait_for_timeout(320)
        pg.screenshot(path=str(OUT / ('%s_ms_search_focus_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ const i=document.getElementById('ntQuery'); i.scrollIntoView({block:'center'}); i.focus(); }"); pg.wait_for_timeout(320)
        pg.screenshot(path=str(OUT / ('%s_nt_search_focus_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.evaluate("()=>{ const e=document.querySelector('#guide .lg-step, #guide .guide-step, #guide p'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(250)
        pg.screenshot(path=str(OUT / ('%s_guide_390.png' % tag)))
        pg.evaluate("()=>{ location.hash='#manual'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
        pg.screenshot(path=str(OUT / ('%s_manual_390.png' % tag)))
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_catalog_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ const i=document.getElementById('msSearch'); i.focus(); }"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_ms_search_focus_1280.png' % tag)))
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(768, 1024), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_catalog_768.png' % tag)))
        ctx.close()
    br.close()
print('done remote')
