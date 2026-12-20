#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 before/after 스크린샷 — before=v3.209 실서버 · after=v3.210 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3210'); SHOT.mkdir(parents=True, exist_ok=True)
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
    wS = 750 if MODE == 'before' else 620

    # 390 20화면 전수 + today
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_390.png' % prefix)))
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (prefix, st))))

    # 도감 칩 — 「항성」 누른 뒤
    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
    pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const e=document.getElementById('typeFilters'); if(e && e.scrollIntoView) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(SHOT / ('%s_catalog_chips_390.png' % prefix)))
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='전체'); if(b) b.click(); }""")
    pg.wait_for_timeout(300)

    # 명소 칩 — 「강원」 누른 뒤
    pg.evaluate("()=>{ location.hash = '#sites'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(1100)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#siteRegions .chip')].find(x=>x.innerText.trim()==='강원'); if(b) b.click(); }""")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(SHOT / ('%s_sites_chips_390.png' % prefix)))
    ctx.close()

    # 라이브 시간 카드 — 빠른 시각 열린 화면
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0 + 300)
    pg.evaluate("()=>{ const b=document.getElementById('liveTimeBtn'); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(SHOT / ('%s_live_chips_390.png' % prefix)))
    ctx.close()

    # 1024×768 머리말 (고침 대상) — today
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1024, 768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_header_1024.png' % prefix)))
    ctx.close()

    # 1100×800 머리말
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1100, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_header_1100.png' % prefix)))
    ctx.close()

    # 1280 — today · records
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    pg.screenshot(path=str(SHOT / ('%s_today_1280.png' % prefix)))
    pg.evaluate("()=>{ location.hash = '#records'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(wS + 200)
    pg.screenshot(path=str(SHOT / ('%s_records_1280.png' % prefix)))
    ctx.close()
    br.close()
print('done shots', MODE)
