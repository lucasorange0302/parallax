#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.211 before/after 스크린샷 — before=v3.210 실서버 · after=v3.211 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3211'); SHOT.mkdir(parents=True, exist_ok=True)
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

    # 390 20 screens + today
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    shot(pg, 'today_390')
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(wS if st not in ('live','skymap','sites','spacearchive','news') else wS + 450)
        shot(pg, '%s_390' % st)

    # notices target card
    pg.evaluate("()=>{ location.hash='#notices'; window.scrollTo(0,0); }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const c=document.querySelector('#notices .nt-card'); if(c) c.scrollIntoView({block:'start'}); }")
    pg.wait_for_timeout(300); shot(pg, 'notices_targets_390')

    # term keyboard 390 — focus first term and press Enter
    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const e=document.querySelector('#today .term[data-tip]'); if(e){ e.scrollIntoView({block:'center'}); e.focus(); } }")
    pg.wait_for_timeout(220); pg.keyboard.press('Enter'); pg.wait_for_timeout(280)
    shot(pg, 'term_keyboard_390')
    pg.keyboard.press('Escape')

    # sites links / catalog 390
    pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const c=document.querySelector('#siteGrid .site-card'); if(c) c.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(300); shot(pg, 'sites_targets_390')
    ctx.close()

    # 1280 today · records · sites links · term bottom
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0); shot(pg, 'today_1280')
    pg.evaluate("()=>{ location.hash='#records'; window.scrollTo(0,0); }"); pg.wait_for_timeout(wS + 200); shot(pg, 'records_1280')
    pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(wS + 250)
    pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const e=document.querySelector('#sites .term[data-tip]'); if(e){ const y=e.getBoundingClientRect().top+window.scrollY-(window.innerHeight-32); document.documentElement.scrollTop=y; document.body.scrollTop=y; const r=e.getBoundingClientRect(); window.__tc=[r.left+r.width/2,r.top+r.height/2]; } }")
    pg.wait_for_timeout(220); shot(pg, 'term_bottom_beforeclick_1280')
    tc = pg.evaluate("()=>window.__tc || null")
    if tc and 0 < tc[1] < 800:
        pg.mouse.click(tc[0], tc[1]); pg.wait_for_timeout(300)
        shot(pg, 'term_bottom_1280')
        pg.keyboard.press('Escape')
    pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(850)
    pg.evaluate("()=>{ const c=document.querySelector('#siteGrid .site-card'); if(c) c.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(300); shot(pg, 'sites_targets_1280')
    ctx.close()
    br.close()
print('done shots', MODE)
