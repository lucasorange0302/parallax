#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 실서버 스크린샷 — Vercel·GitHub Pages 의 v3.199 화면(항목 10장 × 두 주소)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

HOSTS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
SHOT = pathlib.Path('/workspace/screenshots/v3199_remote'); SHOT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in HOSTS:
        def open_at(hash_, w=390, h=844, mob=True):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(2400)
            return ctx, pg, errs

        def shot(el, name):
            try:
                el.scroll_into_view_if_needed(); pg.wait_for_timeout(260)
                el.screenshot(path=str(SHOT / ('%s_%s' % (tag, name))))
            except Exception as e:
                print('shot_err', name, str(e)[:90])

        ctx, pg, errs = open_at('#sites')
        pg.wait_for_timeout(500)
        el = pg.query_selector('#siteGrid .site-card')
        if el: shot(el, 'sites_bortle_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#sites', 1280, 800, False)
        pg.wait_for_timeout(500)
        el = pg.query_selector('#siteGrid .site-card')
        if el: shot(el, 'sites_bortle_1280.png')
        ctx.close()

        ctx, pg, errs = open_at('#records')
        el = pg.query_selector('#records .rec-card')
        if el: shot(el, 'records_bat_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#today')
        el = pg.query_selector('#dayNote')
        if el: shot(el, 'today_daynote_390.png')
        el = pg.query_selector('#heroSummary .sum-moon')
        if el: shot(el, 'today_moon_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#guide')
        el = pg.query_selector('#twilightList')
        if el: shot(el, 'guide_twilight_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#notices')
        el = pg.query_selector('#ntStats')
        if el: shot(el, 'notices_head_390.png')
        el = pg.evaluate_handle("() => { const b=document.querySelector('#notices .nt-badge'); return b ? b.closest('.nt-card') : null; }").as_element()
        if el: shot(el, 'notices_badge_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#skymap')
        el = pg.evaluate_handle("() => [...document.querySelectorAll('.tm-dock')].find(d => d.getBoundingClientRect().width > 0) || null").as_element()
        if el: shot(el, 'skymap_dock_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#plan')
        el = pg.query_selector('.lf-scale')
        if el: shot(el, 'plan_ticks_390.png')
        ctx.close()

        ctx, pg, errs = open_at('#manual')
        el = pg.evaluate_handle("""() => { const es=[...document.querySelectorAll('#manual .op-txt')];
          return es.find(e => (e.innerText||'').includes('시야 1′')) || null; }""").as_element()
        if el: shot(el, 'manual_fov_390.png')
        ctx.close()
        print('done', tag, flush=True)
    br.close()
