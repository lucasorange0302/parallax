#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 실서버 스크린샷 — Vercel · GitHub Pages (vercel_* / pages_* 7장씩)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3206_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 360 — 도감 제목
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(360, 800), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_catalog_head_360.png' % tag)))
        ctx.close()
        # 390 — 지도(시·도 / 함께 보기) · 기록관 토성 카드 · 오늘 밤
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const m = document.querySelector('#krMapPanel'); if (m) m.scrollIntoView({block: 'start', behavior: 'instant'}); window.scrollBy(0, -80); }")
        pg.wait_for_timeout(350)
        pg.screenshot(path=str(OUT / ('%s_map_region_390.png' % tag)))
        pg.evaluate("() => { const b = document.querySelector('[data-kr-layer=\"both\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s_map_both_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#records'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
        pg.evaluate("() => { const c = document.querySelector('[data-rec=\"saturnmoons\"]'); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('%s_records_saturn_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        ctx.close()
        # 1280 — 지도 함께 보기 · 기록관
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const b = document.querySelector('[data-kr-layer=\"both\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(500)
        pg.evaluate("() => { const m = document.querySelector('#krMapPanel'); if (m) m.scrollIntoView({block: 'start', behavior: 'instant'}); window.scrollBy(0, -70); }")
        pg.wait_for_timeout(350)
        pg.screenshot(path=str(OUT / ('%s_map_both_1280.png' % tag)))
        pg.evaluate("() => { location.hash = '#records'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
        pg.evaluate("() => { const c = document.querySelector('[data-rec=\"m87star\"]'); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('%s_records_m87_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
