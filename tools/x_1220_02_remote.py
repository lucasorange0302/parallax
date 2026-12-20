#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 스크린샷 — Vercel · GitHub Pages (vercel_* / pages_* 7장씩)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3205_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390 — 오늘 밤 · D-Day 사분의자리 · 상세 창 · 라이선스 창
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2200)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        pg.evaluate("() => { const c = [...document.querySelectorAll('#ddayRail .dd-card')].find(x => x.innerText.includes('사분의자리')); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('%s_dday_quad_390.png' % tag)))
        pg.evaluate("() => window.scrollTo(0, 0)"); pg.wait_for_timeout(200)
        pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }")
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(OUT / ('%s_dialog_detail_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(1200)
        pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
        pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_dialog_license_390.png' % tag)))
        ctx.close()
        # 360 — 요약 카드
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2200)
        pg.evaluate("() => { const e = document.querySelector('#today .summary-card'); if (e) e.scrollIntoView({block: 'start', behavior: 'instant'}); window.scrollBy(0, -10); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('%s_today_360_summary.png' % tag)))
        ctx.close()
        # 1280 — 라이선스 창 · D-Day 사분의자리
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#manual', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
        pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_dialog_license_1280.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(1200)
        pg.evaluate("() => { const c = [...document.querySelectorAll('#ddayRail .dd-card')].find(x => x.innerText.includes('사분의자리')); if (c) c.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / ('%s_dday_quad_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
