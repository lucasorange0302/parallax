#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 검증 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3203_remote'); OUT.mkdir(parents=True, exist_ok=True)
SITES = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]


def scroll_el(pg, sel):
    pg.evaluate("""(sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""", sel)
    pg.wait_for_timeout(350)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in SITES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2300)
        ver = pg.evaluate("() => (document.getElementById('appVer')||{}).textContent || ''")
        scroll_el(pg, '#heroTop3'); pg.wait_for_timeout(300)
        pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.focus(); }")
        pg.wait_for_timeout(250)
        pg.screenshot(path=str(OUT / ('%s_today_top3_focus_390.png' % tag)))
        pg.evaluate("() => { const e = document.querySelector('.hour-now'); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_today_hournow_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(1100)
        scroll_el(pg, '#searchInput'); pg.screenshot(path=str(OUT / ('%s_catalog_ph_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#plan'; }"); pg.wait_for_timeout(1000)
        scroll_el(pg, '#logPlace'); pg.screenshot(path=str(OUT / ('%s_plan_ph_390.png' % tag)))
        pg.evaluate("() => { location.hash = '#science'; }"); pg.wait_for_timeout(1100)
        pg.evaluate("""() => { const hs = [...document.querySelectorAll('#science .q, #science summary, #science h3, #science [class*=prin]')];
          const t = hs.find(x => (x.innerText || '').includes('반짝이고')) || hs[hs.length - 1];
          if (t) t.scrollIntoView({block: 'center', behavior: 'instant'}); }""")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_science_title_390.png' % tag)))
        print(tag, '390 ver', ver, 'errs', errs[:2], flush=True)
        ctx.close()
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2300)
        scroll_el(pg, '#heroTop3'); pg.wait_for_timeout(300)
        pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.focus(); }")
        pg.wait_for_timeout(250)
        pg.screenshot(path=str(OUT / ('%s_today_top3_focus_1280.png' % tag)))
        pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(2000)
        scroll_el(pg, '#liveInView'); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_live_iv_1280.png' % tag)))
        print(tag, '1280 errs', errs[:2], flush=True)
        ctx.close()
    br.close()
print('done')
