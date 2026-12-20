#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.187 — 실서버(Vercel) 대표 스크린샷 → screenshots/v3187_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3187_remote')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # 카드 — 390 / 1280
    for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(2600)
        pg.evaluate("() => document.querySelector('#heroSummary').scrollIntoView({block: 'start'})")
        pg.wait_for_timeout(600)
        pg.locator('#heroSummary').screenshot(path=str(OUT / ('r_card_%d.png' % w)))
        pg.screenshot(path=str(OUT / ('r_today_%d.png' % w)))
        ctx.close()

    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2600)
    pg.evaluate("() => document.querySelector('#heroSummary').scrollIntoView({block: 'start'})")
    pg.wait_for_timeout(500)
    pg.evaluate("() => document.querySelector('#heroSummary .sum-score .sum-label.term').click()")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'r_score_tip_390.png'))
    pg.evaluate("() => document.body.click()")
    pg.wait_for_timeout(200)
    pg.evaluate("""() => {
      const rows = [...document.querySelectorAll('#heroSummary .sum-side-row')];
      const row = rows.find(r => r.innerText.indexOf('달 출/몰') >= 0);
      row.scrollIntoView({block: 'center'});
      setTimeout(() => row.querySelector('span').click(), 60);
    }""")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'r_moon_tip_390.png'))
    pg.evaluate("() => document.body.click()")
    pg.evaluate("""() => {
      const p = document.querySelector('#hourlyPlan').closest('.panel');
      p.setAttribute('data-shot', '1');
      p.scrollIntoView({block: 'center'});
    }""")
    pg.wait_for_timeout(600)
    pg.locator('.panel[data-shot="1"]').screenshot(path=str(OUT / 'r_hourly_panel_390.png'))
    print('remote', errs[:1])
    ctx.close()

    # 다른 화면 대표(회귀 확인용)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2200)
    for v in ('calendar', 'sites', 'notices', 'glossary'):
        pg.evaluate("v => { location.hash = '#' + v; }", v)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / ('r_390_%s.png' % v)))
    print('screens', errs[:1])
    ctx.close()
    br.close()
