#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.216 스크린샷 — before(실서버 v3.215) · after(로컬 v3.216) · remote(vercel_/pages_)."""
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
OUT = pathlib.Path('/workspace/screenshots/v3216_remote' if TAG.startswith(('vercel', 'pages')) else '/workspace/screenshots/v3216')
OUT.mkdir(parents=True, exist_ok=True)
P = lambda n: str(OUT / ('%s_%s.png' % (TAG, n)))


def hide_fv(pg):
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ---- 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    hide_fv(pg); pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_390'))
    pg.evaluate("()=>{ const e=document.querySelector('.hour-obj'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('today_hours_390'))
    for st, name, wait in [('catalog', 'catalog_390', 1100), ('calendar', 'calendar_390', 950), ('sites', 'sites_390', 1300),
                           ('guide', 'guide_390', 950), ('skymap', 'skymap_390', 950), ('news', 'news_390', 1200),
                           ('mypage', 'mypage_390', 950), ('board', 'board_390', 1200)]:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(wait)
        pg.screenshot(path=P(name))
    # sites 지도 아래 목록 (.krl-item)
    pg.evaluate("()=>{ location.hash='#sites'; }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const e=document.querySelector('.krl-item'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('sites_list_390'))
    # guide 발치 문구
    pg.evaluate("()=>{ location.hash='#guide'; }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const e=[...document.querySelectorAll('#guide .panel-foot')].find(x=>x.innerText.includes('남중 최고 고도')); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('guide_foot_390'))
    # live 기본 + 조작 연 뒤
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
    pg.screenshot(path=P('live_390'))
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const e=document.querySelector('#liveBestRow .lb-chip'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('live_tools_390'))
    ctx.close()

    # ---- 360
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(360, 800), mobile=True)
    hide_fv(pg); pg.wait_for_timeout(1800)
    pg.screenshot(path=P('catalog_360'))
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
    pg.screenshot(path=P('live_360'))
    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.screenshot(path=P('today_360'))
    ctx.close()

    # ---- 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    hide_fv(pg); pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_1280'))
    pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
    pg.screenshot(path=P('catalog_1280'))
    pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
    pg.screenshot(path=P('sites_1280'))
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
    pg.screenshot(path=P('live_1280'))
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const e=document.querySelector('#liveBestRow .lb-chip'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(350)
    pg.screenshot(path=P('live_tools_1280'))
    pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.screenshot(path=P('guide_1280'))
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
print('DONE shots', TAG, BASE)
