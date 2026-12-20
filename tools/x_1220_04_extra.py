#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 before(v3.205 실서버)/after(v3.206 로컬) — 지도 층별·기록관·화면 제목 추가 컷."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3206'); SHOT.mkdir(parents=True, exist_ok=True)
if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; p = 'before'
else:
    srv, base = T.local_server(); p = 'after'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2200)
        for layer in ['region', 'site', 'both']:
            pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
            pg.wait_for_timeout(500)
            pg.evaluate("() => { const m = document.querySelector('#krMapPanel'); if (m) m.scrollIntoView({block: 'start', behavior: 'instant'}); window.scrollBy(0, -80); }")
            pg.wait_for_timeout(350)
            pg.screenshot(path=str(SHOT / ('%s_map_%s_%d.png' % (p, layer, w))))
        # 기록관
        pg.evaluate("() => { location.hash = '#records'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
        pg.evaluate("() => document.querySelector('#records .section-head').scrollIntoView({block: 'start', behavior: 'instant'}); window.scrollBy(0, -70);")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(SHOT / ('%s_records_top_%d.png' % (p, w))))
        # 화면 제목 (도감 · 초보자 가이드)
        pg.evaluate("() => { location.hash = '#catalog'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
        pg.screenshot(path=str(SHOT / ('%s_catalog_head_%d.png' % (p, w))))
        ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    pg.screenshot(path=str(SHOT / ('%s_catalog_head_360.png' % p)))
    pg.evaluate("() => { location.hash = '#guide'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(800)
    pg.screenshot(path=str(SHOT / ('%s_guide_head_360.png' % p)))
    ctx.close(); br.close()
    if MODE != 'before': srv.shutdown()
print('done', MODE)
