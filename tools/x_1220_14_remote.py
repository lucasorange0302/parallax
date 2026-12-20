#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.211 실서버 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3211_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        # notices
        pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_notices_390.png' % tag)))
        # records
        pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_records_390.png' % tag)))
        # term keyboard
        pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const e=document.querySelector('#today .term[data-tip]'); if(e){ e.scrollIntoView({block:'center'}); e.focus(); } }")
        pg.wait_for_timeout(220); pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_term_keyboard_390.png' % tag)))
        pg.keyboard.press('Escape')
        # sites targets
        pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ const c=document.querySelector('#siteGrid .site-card'); if(c) c.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_sites_targets_390.png' % tag)))
        ctx.close()
        # 1280
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_1280.png' % tag)))
        pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const e=document.querySelector('#sites .term[data-tip]'); if(e){ const y=e.getBoundingClientRect().top+window.scrollY-(window.innerHeight-32); document.documentElement.scrollTop=y; document.body.scrollTop=y; const r=e.getBoundingClientRect(); window.__tc=[r.left+r.width/2,r.top+r.height/2]; } }")
        pg.wait_for_timeout(220)
        tc = pg.evaluate("()=>window.__tc || null")
        if tc and 0 < tc[1] < 800:
            pg.mouse.click(tc[0], tc[1]); pg.wait_for_timeout(320)
            pg.screenshot(path=str(OUT / ('%s_term_bottom_1280.png' % tag)))
            pg.keyboard.press('Escape')
        pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(850)
        pg.evaluate("()=>{ const c=document.querySelector('#siteGrid .site-card'); if(c) c.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_sites_targets_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote')
