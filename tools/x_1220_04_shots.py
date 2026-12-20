#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 before/after 스크린샷 — before=v3.205 실서버 · after=v3.206 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3206'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2300 if MODE == 'before' else 1800
    wS = 800 if MODE == 'before' else 640
    # 390 — 20화면 + 겹침 창(상세·라이선스) + D-Day 사분의자리 카드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_390_top.png' % prefix)))
    # D-Day 사분의자리 카드
    pg.evaluate("() => { const c = [...document.querySelectorAll('#ddayRail .dd-card')].find(x => x.innerText.includes('사분의자리')); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%s_dday_quad_390.png' % prefix)))
    pg.evaluate("() => window.scrollTo(0, 0)")
    pg.wait_for_timeout(200)
    # 상세 창
    pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }")
    pg.wait_for_timeout(1400)
    pg.screenshot(path=str(SHOT / ('%s_dialog_detail_390.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    # 라이선스 창
    pg.evaluate("() => { location.hash = '#manual'; }")
    pg.wait_for_timeout(wS + 300)
    pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
    pg.wait_for_timeout(1000)
    pg.screenshot(path=str(SHOT / ('%s_dialog_license_390.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    # 20화면 전수
    pg.evaluate("() => { location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(600)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (prefix, st))))
    ctx.close()

    # 360 — 요약 카드 (근거 줄)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_360.png' % prefix)))
    ctx.close()

    # 1280 — 상세·라이선스·D-Day
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.evaluate("() => { const c = [...document.querySelectorAll('#ddayRail .dd-card')].find(x => x.innerText.includes('사분의자리')); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%s_dday_quad_1280.png' % prefix)))
    pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }")
    pg.wait_for_timeout(1400)
    pg.screenshot(path=str(SHOT / ('%s_dialog_detail_1280.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    pg.evaluate("() => { location.hash = '#manual'; }")
    pg.wait_for_timeout(wS + 300)
    pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
    pg.wait_for_timeout(1000)
    pg.screenshot(path=str(SHOT / ('%s_dialog_license_1280.png' % prefix)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    ctx.close()
    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done', MODE)
