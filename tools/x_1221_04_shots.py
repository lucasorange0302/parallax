#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 스크린샷 — before(실서버 v3.216) · after(로컬 v3.217) · remote(vercel_/pages_)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'after'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3217_remote' if TAG.startswith(('vercel', 'pages')) else '/workspace/screenshots/v3217')
OUT.mkdir(parents=True, exist_ok=True)
P = lambda n: str(OUT / ('%s_%s.png' % (TAG, n)))


def hide_fv(pg):
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")


def go(pg, st, wait=950):
    pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
    pg.wait_for_timeout(wait)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ---- 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    hide_fv(pg); pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_390'))
    go(pg, 'learn', 1100); pg.screenshot(path=P('learn_390'))
    pg.evaluate("()=>{ const e=document.querySelector('.lu-fonts'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('learn_font_390'))
    go(pg, 'sites', 1300); pg.screenshot(path=P('sites_390'))
    pg.evaluate("()=>{ const e=document.querySelector('.krmap-foot'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('sites_foot_390'))
    go(pg, 'calendar', 1050)
    pg.evaluate("()=>{ const e=document.querySelector('.skc-hint'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('calendar_hint_390'))
    go(pg, 'catalog', 1100); pg.screenshot(path=P('catalog_390'))
    go(pg, 'live', 1500); pg.screenshot(path=P('live_390'))
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
    pg.screenshot(path=P('live_tools_390'))
    go(pg, 'manual', 1100)
    pg.evaluate("()=>{ const e=[...document.querySelectorAll('#manual .op-txt')].find(x=>x.innerText.includes('낮·박명')); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('manual_op_390'))
    go(pg, 'news', 1400)
    pg.evaluate("()=>{ const e=document.querySelector('.news-sub-note'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('news_note_390'))
    pg.evaluate("()=>{ location.hash='#spacearchive'; }"); pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const e=document.querySelector('.sa-note'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('arch_note_390'))
    ctx.close()

    # ---- 360
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    hide_fv(pg); pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_360'))
    go(pg, 'live', 1500); pg.screenshot(path=P('live_360'))
    ctx.close()

    # ---- 768 / 1024 / 1280
    for w, h in [(768, 1024), (1024, 768), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        hide_fv(pg); pg.wait_for_timeout(1800)
        pg.screenshot(path=P('header_%d' % w))
        if w == 1280:
            pg.screenshot(path=P('today_1280'))
            go(pg, 'catalog', 1100); pg.screenshot(path=P('catalog_1280'))
            go(pg, 'learn', 1100); pg.screenshot(path=P('learn_1280'))
            go(pg, 'live', 1500); pg.screenshot(path=P('live_1280'))
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
            pg.screenshot(path=P('live_tools_1280'))
            pg.evaluate("()=>{ const e=document.querySelector('.lc-close'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
            pg.screenshot(path=P('live_close_1280'))
            go(pg, 'sites', 1300)
            pg.evaluate("()=>{ const e=document.querySelector('.site-warn-note'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
            pg.screenshot(path=P('sites_foot_1280'))
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
print('DONE shots', TAG, BASE)
