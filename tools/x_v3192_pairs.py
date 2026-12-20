#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — before/after 짝 스크린샷. 인자: 접두사 base [outdir]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'before'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else pathlib.Path('/workspace/screenshots/v3192')
OUT.mkdir(parents=True, exist_ok=True)


def shot(pg, name, sel=None):
    try:
        if sel:
            el = pg.locator(sel).first
            el.scroll_into_view_if_needed(timeout=6000)
            pg.wait_for_timeout(350)
            el.screenshot(path=str(OUT / ('%s_%s.png' % (PREFIX, name))), timeout=8000)
        else:
            pg.screenshot(path=str(OUT / ('%s_%s.png' % (PREFIX, name))))
        print('saved', name, flush=True)
    except Exception as e:
        print('fail', name, str(e)[:100], flush=True)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, local = T.local_server()
    b = BASE or local

    # 390
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("document.documentElement.style.scrollBehavior='auto';")
    pg.wait_for_timeout(2000)
    shot(pg, 'lunar_390', '.lunar-note')
    shot(pg, 'skcnote_390', '#skcNote')
    # toast
    pg.evaluate("() => { const c=document.querySelector('#calendar .dd-card, #ddayRailCal .dd-card'); if(c) c.click(); }")
    pg.wait_for_timeout(650)
    shot(pg, 'toast_390')
    pg.wait_for_timeout(300)

    pg.evaluate("() => { location.hash = '#sites'; }"); pg.wait_for_timeout(2600)
    shot(pg, 'sitecard_390', '#siteGrid .site-card')

    pg.evaluate("() => { location.hash = '#mypage'; }"); pg.wait_for_timeout(1600)
    shot(pg, 'mpactivity_390', '#mpActivity')

    pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(1800)
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }"); pg.wait_for_timeout(900)
    shot(pg, 'modal_credit_390')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(900)
    pg.click('#tabMore'); pg.wait_for_timeout(50)
    pg.evaluate("() => { const f=document.getElementById('siteFind'); if (f) f.blur(); }")
    pg.wait_for_timeout(400)
    shot(pg, 'more_390')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    pg.evaluate("() => { location.hash = '#lab'; }"); pg.wait_for_timeout(1300)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
    shot(pg, 'lab_head_390')

    pg.evaluate("() => { location.hash = '#records'; }"); pg.wait_for_timeout(1400)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
    shot(pg, 'records_head_390')

    pg.evaluate("() => { location.hash = '#news'; }"); pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
    shot(pg, 'news_head_390')

    pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(1300)
    try:
        pg.evaluate("""() => { const r=[...document.querySelectorAll('#manual .mn-row')].find(e=>/광학 계산기/.test(e.innerText)); if(r){ r.scrollIntoView({block:'center'}); } }""")
        pg.wait_for_timeout(400)
        shot(pg, 'manual_rows_390')
    except Exception as e:
        print('manual rows fail', str(e)[:80])
    ctx.close()

    # live info (Jupiter)
    ctx, pg, errs = T.open_page(br, b, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("() => window.OneulBam.setViewDate('2026-12-18', '22:00')")
    pg.wait_for_timeout(1600)
    pg.evaluate("() => window.OneulBam.aimAt('planet', 'jupiter')")
    pg.wait_for_timeout(3000)
    box = pg.locator('#liveStage').bounding_box()
    if box:
        pg.mouse.click(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
        pg.wait_for_timeout(2800)
    shot(pg, 'liveinfo_credit_390')
    ctx.close()

    # 1280 sidebar
    ctx, pg, errs = T.open_page(br, b, 'desktop.html', '#lab', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    shot(pg, 'sidebar_1280', '.app-side')
    ctx.close()

    br.close(); srv.shutdown()
print('pairs done', PREFIX, b)
