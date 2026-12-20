#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 검증 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3202_remote'); OUT.mkdir(parents=True, exist_ok=True)
SITES = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]

def scroll_el(pg, sel):
    pg.evaluate("""(sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""", sel)
    pg.wait_for_timeout(350)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in SITES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        pg.evaluate("() => { location.hash = '#calendar'; }"); pg.wait_for_timeout(1300)
        scroll_el(pg, '#hidePast'); pg.screenshot(path=str(OUT / ('%s_calendar_checkin_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#learn'; }"); pg.wait_for_timeout(1500)
        scroll_el(pg, '.lu-search'); pg.screenshot(path=str(OUT / ('%s_learn_search_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#sites'; }"); pg.wait_for_timeout(2400)
        scroll_el(pg, '#krMap'); pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / ('%s_map_region_390.png' % tag)))
        pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
        pg.wait_for_timeout(1000); scroll_el(pg, '#krMap'); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_map_site_390.png' % tag)))
        scroll_el(pg, '#krMapList'); pg.wait_for_timeout(300); pg.screenshot(path=str(OUT / ('%s_map_list_390.png' % tag)))
        ver = pg.evaluate("() => (document.getElementById('appVer')||{}).textContent || ''")
        ctx.close()
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        scroll_el(pg, '#krMap'); pg.wait_for_timeout(400); pg.screenshot(path=str(OUT / ('%s_map_region_1280.png' % tag)))
        pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
        pg.wait_for_timeout(1000); scroll_el(pg, '#krMap'); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_map_site_1280.png' % tag)))
        print(tag, 'ver', ver, 'errs', errs[:2], flush=True)
        ctx.close()
    br.close()
print('done')
