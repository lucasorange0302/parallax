#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.201 실서버(두 주소) 스크린샷 — vercel_* / pages_*."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3201_remote'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax/')]:
        base = base.rstrip('/')
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2600)
        def snap(sel, name):
            try:
                el = pg.locator(sel).first; el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
                el.screenshot(path=str(OUT / ('%s_%s.png' % (tag, name))), timeout=8000); return True
            except Exception as e:
                print('shot_err', tag, name, str(e)[:90]); return False
        snap('#heroSummary', 'hero_summary_390')
        pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000) if pg.locator('#cloudChart .cc-sc').count() == 0 else None
        pg.wait_for_timeout(300)
        snap('#cloudChart .cc-scores', 'scores_390')
        pg.evaluate("location.hash = '#guide'"); pg.wait_for_timeout(900)
        snap('#beginnerSteps .step:nth-child(5)', 'guide_step5_390')
        pg.evaluate("location.hash = '#catalog'"); pg.wait_for_timeout(900)
        snap('#catalog .filter-bar .search-box', 'catalog_search_390')
        pg.evaluate("location.hash = '#sites'"); pg.wait_for_timeout(1400)
        snap('.site-card:has-text("김해천문대")', 'sites_gh_390')
        pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(1200)
        snap('.fresh-note', 'calendar_freshnote_390')
        m = pg.evaluate("() => [document.getElementById('heroScoreNum').innerText, document.getElementById('heroMoonPct').innerText, OneulBam.nightScore(OneulBam.state.dateStr).score]")
        print(tag, 'hero/night:', m, 'errs', errs[:2])
        errs.clear(); ctx.close()
        # 데스크톱 1280 「위경도 직접 입력」
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        snap('#controlPanel .control-row-sub', 'today_custom_1280')
        errs.clear(); ctx.close()
    br.close()
print('remote shots done')
