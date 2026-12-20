#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.215 스크린샷 — before(실서버 v3.214) · after(로컬 v3.215) · remote(vercel_/pages_)."""
import json, pathlib, sys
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
OUT = pathlib.Path('/workspace/screenshots/v3215_remote' if TAG.startswith(('vercel', 'pages')) else '/workspace/screenshots/v3215')
OUT.mkdir(parents=True, exist_ok=True)
P = lambda n: str(OUT / ('%s_%s.png' % (TAG, n)))

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_390'))
    for st, name, wait in [('calendar', 'calendar_390', 900), ('sites', 'sites_390', 1150), ('plan', 'plan_390', 900), ('manual', 'manual_390', 900)]:
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(wait)
        pg.screenshot(path=P(name))
    # 달력 체크 줄 위치
    pg.evaluate("()=>{ location.hash='#calendar'; }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const e=document.querySelector('#calendar label.check-inline'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(300)
    pg.screenshot(path=P('calendar_check_390'))
    # 설명서 기능 찾기 팁
    pg.evaluate("()=>{ location.hash='#manual'; }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const e=document.querySelector('.mn-find-tip'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(300)
    pg.screenshot(path=P('manual_tip_390'))
    # 라이브 하늘 + 조작 열어 민감도
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
    pg.screenshot(path=P('live_390'))
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const e=document.querySelector('.sens-btn'); if(e) e.scrollIntoView({block:'center'}); }"); pg.wait_for_timeout(300)
    pg.screenshot(path=P('live_sens_390'))
    ctx.close()

    # 360
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#plan', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=P('plan_360'))
    ctx.close()

    # 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=P('today_1280'))
    pg.evaluate("()=>{ location.hash='#plan'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.screenshot(path=P('plan_1280'))
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.screenshot(path=P('calendar_1280'))
    pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(500)
    pg.screenshot(path=P('live_sens_1280'))
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
print('DONE shots', TAG, BASE)
