#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'live'
OUT = pathlib.Path('/workspace/screenshots/v3209_peek'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(2200)
    for st in ['today','catalog','records','mysky','lab','mypage','sites','board']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1400 if st in ('catalog','sites','board') else 900)
        pg.screenshot(path=str(OUT / ('%s_%s_390.png' % (TAG, st))))
    # auth modal
    pg.evaluate("()=>{ location.hash='#mypage'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_auth_390.png' % TAG)))
    pg.evaluate("()=>{ const c=document.querySelector('#authModal [data-au-close]'); if(c) c.click(); }"); pg.wait_for_timeout(300)
    # gallery modal
    pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }"); pg.wait_for_timeout(2500)
    pg.screenshot(path=str(OUT / ('%s_gallery_390.png' % TAG)))
    ctx.close()
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(2200)
    pg.screenshot(path=str(OUT / ('%s_today_1280.png' % TAG)))
    ctx.close()
    br.close()
print('peek done')
