#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.212 before/after 스크린샷 — before=v3.211 실서버 · after=v3.212 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3212'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

def shot(pg, name):
    pg.screenshot(path=str(SHOT / ('%s_%s.png' % (prefix, name))))

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2100 if MODE == 'before' else 1700
    wS = 720 if MODE == 'before' else 600

    # 390 20 screens
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    shot(pg, 'today_390')
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(wS if st not in ('live','skymap','sites','spacearchive','news') else wS + 450)
        shot(pg, '%s_390' % st)

    # notices keyboard focus (card Enter)
    pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const c=document.querySelector('#ntList .nt-card'); if(c){ c.scrollIntoView({block:'start'}); c.focus(); } }")
    pg.wait_for_timeout(220); pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    shot(pg, 'notices_focus_390')
    pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
    # guide table keyboard focus + scroll
    pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const t=document.querySelector('#guide .table-scroll'); if(t){ t.scrollIntoView({block:'center'}); t.focus(); } }")
    pg.wait_for_timeout(220)
    for _ in range(3): pg.keyboard.press('ArrowRight')
    pg.wait_for_timeout(260)
    shot(pg, 'guide_table_390')
    ctx.close()

    # 1280 today · records · notices
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0); shot(pg, 'today_1280')
    pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }"); pg.wait_for_timeout(wS + 200); shot(pg, 'records_1280')
    pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(wS + 250); shot(pg, 'notices_1280')
    ctx.close()
    br.close()
    if MODE != 'before': srv.shutdown()
print('done shots', MODE)
