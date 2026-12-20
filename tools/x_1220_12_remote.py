#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 실서버 스크린샷 — Vercel · GitHub Pages."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3210_remote'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
        # 달력
        pg.evaluate("()=>{ location.hash = '#calendar'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.screenshot(path=str(OUT / ('%s_calendar_390.png' % tag)))
        # 도감 — 항성 누르기
        pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
        pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
        pg.wait_for_timeout(600)
        pg.evaluate("()=>{ const e=document.getElementById('typeFilters'); if(e && e.scrollIntoView) e.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('%s_catalog_chips_390.png' % tag)))
        # 명소 — 강원 누르기
        pg.evaluate("()=>{ location.hash = '#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
        pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#siteRegions .chip')].find(x=>x.innerText.trim()==='강원'); if(b) b.click(); }""")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / ('%s_sites_chips_390.png' % tag)))
        ctx.close()

        # 라이브 시간 카드 — 빠른 시각
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2300)
        pg.evaluate("()=>{ const b=document.getElementById('liveTimeBtn'); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s_live_chips_390.png' % tag)))
        ctx.close()

        # 1024×768 머리말
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1024, 768), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_header_1024.png' % tag)))
        ctx.close()

        # 1280 기록관
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#records', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2100)
        pg.screenshot(path=str(OUT / ('%s_records_1280.png' % tag)))
        ctx.close()
    br.close()
print('done remote')
