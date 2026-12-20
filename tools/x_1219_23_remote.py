#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.204 실서버 스크린샷 — Vercel · GitHub Pages (vercel_* / pages_*)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3204_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }")
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(OUT / ('%s_dialog_detail_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        pg.evaluate("() => { location.hash = '#news'; }"); pg.wait_for_timeout(1500)
        try:
            pg.wait_for_selector('.news-card', timeout=8000)
            pg.wait_for_timeout(300)
            pg.evaluate("() => { const c = document.querySelector('.news-card'); if (c) c.click(); }")
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(OUT / ('%s_dialog_news_390.png' % tag)))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        except Exception:
            pass
        pg.evaluate("() => { if (window.OneulBam && OneulBam.shareCard) OneulBam.shareCard(); }")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / ('%s_dialog_share_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        pg.evaluate("() => { if (window.Feedback) Feedback.open(); }")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / ('%s_dialog_feedback_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        ctx.close()
        # 1280
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        pg.evaluate("() => { const e = document.querySelector('#liveAz'); if (e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_slider_live_1280.png' % tag)))
        pg.evaluate("() => { location.hash = '#plan'; }"); pg.wait_for_timeout(1200)
        pg.evaluate("() => { const e = document.querySelector('#logSeeing'); if (e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_slider_plan_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote shots')
