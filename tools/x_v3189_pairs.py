#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""before/after 대표 그림 — 붉은 띠·명소 카드(글자 21px)·「오늘 밤」 눈금."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)


def shot(pg, sel, name, pad=6):
    el = pg.query_selector(sel)
    if not el:
        print('missing', sel)
        return
    el.scroll_into_view_if_needed()
    pg.wait_for_timeout(250)
    box = el.bounding_box()
    pg.screenshot(path=str(OUT / name), clip={'x': max(0, box['x'] - pad), 'y': max(0, box['y'] - pad),
                                              'width': min(390, box['width'] + pad * 2), 'height': box['height'] + pad * 2})
    print('saved', name)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE)
    if BASE == 'local':
        srv, base = T.local_server()

    # ① 레드라이트 — 보이는 시간 띠 + 라이브 조준 십자선
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','true');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    shot(pg, '.summary-card', '%s_red_card_390.png' % TAG)
    shot(pg, '.top3-item', '%s_red_band_390.png' % TAG)
    pg.evaluate("location.hash='#live'")
    pg.wait_for_timeout(2200)
    shot(pg, '.live-cross-h', '%s_red_cross_390.png' % TAG, pad=26)
    ctx.close()

    # ② 글자 크기 최대 — 명소 카드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(360, 800), mobile=True,
                                init_extra="try{localStorage.setItem('ob.fs','21');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2600)
    shot(pg, '#siteGrid .site-card', '%s_fs21_sitecard_360.png' % TAG)
    ctx.close()

    # ③ 「오늘 밤」 눈금
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    shot(pg, '.summary-card', '%s_today_card_390.png' % TAG)
    shot(pg, '.top3-note', '%s_today_note_390.png' % TAG, pad=8)
    ctx.close()

    br.close()
    if srv:
        srv.shutdown()
