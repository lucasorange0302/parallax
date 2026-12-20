#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 눌러야 열리는 화면 스크린샷."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/tmp/v3193')
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if not BASE:
        srv, base = T.local_server()
    else:
        base = BASE

    def page(h, w=390, hh=844, mob=True):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', h,
                                    viewport=(w, hh), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        return ctx, pg, errs

    # catalog modal
    ctx, pg, errs = page('#catalog')
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / 'st_catalog_modal.png'))
    ctx.close()

    # manual expanded rows
    ctx, pg, errs = page('#manual')
    pg.evaluate("() => { const d=document.querySelector('#manual details'); if(d) d.open = true; }")
    pg.wait_for_timeout(500)
    pg.evaluate("() => { const h=[...document.querySelectorAll('#manual .op-cat-head')][2]; if(h) h.scrollIntoView({block:'start'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'st_manual_op.png'))
    ctx.close()

    # site card detail
    ctx, pg, errs = page('#sites')
    pg.wait_for_timeout(1000)
    pg.evaluate("() => { const c=document.querySelector('#siteGrid .site-card'); if(c) c.click(); }")
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / 'st_site_card.png'))
    ctx.close()

    # more menu
    ctx, pg, errs = page('#today')
    pg.click('#tabMore'); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'st_more.png'))
    ctx.close()

    # sitefind
    ctx, pg, errs = page('#today')
    pg.click('#tabMore'); pg.wait_for_timeout(500)
    pg.fill('#siteFind', '관측'); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'st_sitefind.png'))
    ctx.close()

    # notices detail
    ctx, pg, errs = page('#notices')
    pg.evaluate("() => { const b=[...document.querySelectorAll('#notices button')].find(x=>/자세히/.test(x.innerText)); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(OUT / 'st_notice_detail.png'))
    ctx.close()

    # today: click chart hour
    ctx, pg, errs = page('#today')
    pg.evaluate("() => { const h=[...document.querySelectorAll('#hourlyBars .hour-cell, .hourly-bars .hour-cell, .hour-cell')][3]; if(h) h.click(); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'st_today_hour.png'))
    ctx.close()

    br.close()
    if srv:
        srv.shutdown()
print('done')
