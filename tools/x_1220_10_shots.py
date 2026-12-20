#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.209 before/after 스크린샷 — before=v3.208 실서버 · after=v3.209 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3209'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2200 if MODE == 'before' else 1700
    wS = 750 if MODE == 'before' else 600

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_390.png' % prefix)))

    # 20화면 전수
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (prefix, st))))
    ctx.close()

    # 로그인 창 — 로그인 탭 / 회원가입 탭 전환
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(SHOT / ('%s_auth_login_390.png' % prefix)))
    pg.evaluate("()=>{ document.querySelector('[data-au-tab=\"signup\"]').focus(); }")
    pg.keyboard.press('ArrowLeft'); pg.wait_for_timeout(220)
    pg.screenshot(path=str(SHOT / ('%s_auth_tab_390.png' % prefix)))
    pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(300)
    ctx.close()

    # 사진 갤러리 — 썸네일 키보드 이동
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(900)
    for _ in range(18):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): -1; }")
        if n and n >= 2: break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.wait_for_timeout(200)
    pg.screenshot(path=str(SHOT / ('%s_gallery_thumb_390.png' % prefix)))
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%s_gallery_tab_390.png' % prefix)))
    ctx.close()

    # 1280
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_1280.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#mypage'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; if(b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(SHOT / ('%s_auth_login_1280.png' % prefix)))
    pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(300)
    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }"); pg.wait_for_timeout(900)
    for _ in range(18):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): -1; }")
        if n and n >= 2: break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb'); if(t){ t.scrollIntoView({block:'center', behavior:'instant'}); t.focus(); } }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%s_gallery_tab_1280.png' % prefix)))
    ctx.close()

    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done shots', MODE)
