#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.194 — before/after 스크린샷. 인자: 접두사 [base] [outdir]"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'before'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '/workspace/screenshots/v3194')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']


def shot(pg, name):
    pg.screenshot(path=str(OUT / ('%s_%s.png' % (PREFIX, name))))
    print('saved', PREFIX, name, flush=True)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if BASE:
        base = BASE
    else:
        srv, base = T.local_server()

    # 1) 20화면 × 390·1280 전체 화면
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(OUT / ('%s_%s_%d.png' % (PREFIX, st, w))), full_page=False)
        ctx.close()

    # 2) 사용 설명서 「더보기 주요 기능」 — 390 · 360 · 1280
    for w, h, mob in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#manual',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.evaluate("() => { const e = document.querySelector('#manual .mn-h'); const h=[...document.querySelectorAll('#manual .mn-h')][2]; if (h) h.scrollIntoView({block:'start'}); window.scrollBy(0, -70); }")
        pg.wait_for_timeout(400)
        shot(pg, 'manual_more_top_%d' % w)
        pg.evaluate("() => { const e = [...document.querySelectorAll('#manual .mn-cat-head')][2]; if (e) e.scrollIntoView({block:'start'}); window.scrollBy(0, -90); }")
        pg.wait_for_timeout(400)
        shot(pg, 'manual_more_setting_%d' % w)
        pg.evaluate("() => { const e = [...document.querySelectorAll('#manual .mn-cat-head')][3]; if (e) e.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        shot(pg, 'manual_more_help_%d' % w)
        ctx.close()

    # 3) 설명서 「사용자 피드백」 줄 → 의견함 (after 동작)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e=>/사용자 피드백/.test(e.innerText)); if (b) { b.scrollIntoView({block:'center'}); b.click(); } }")
    pg.wait_for_timeout(700)
    shot(pg, 'manual_feedback_open_390')
    ctx.close()

    # 4) 설명서 「딥스카이 확장」 줄 → ☰ 더보기 메뉴
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e=>/딥스카이 확장/.test(e.innerText)); if (b) { b.scrollIntoView({block:'center'}); b.click(); } }")
    pg.wait_for_timeout(700)
    shot(pg, 'manual_more_open_390')
    ctx.close()

    # 5) 관측 로그 1~5 눈금(누른 순간 — CDP :active 강제) 390
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.evaluate("() => { const e = document.querySelector('#plan .lf-scale'); if (e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(400)
    shot(pg, 'plan_lf_390')
    try:
        cdp = ctx.new_cdp_session(pg)
        cdp.send('DOM.enable'); cdp.send('CSS.enable'); cdp.send('DOM.getDocument', {'depth': 0})
        obj = cdp.send('Runtime.evaluate', {'expression': "document.querySelector('#plan .lf-tick')"})['result']
        node = cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
        cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': ['active']})
        pg.wait_for_timeout(250)
        shot(pg, 'plan_lf_active_390')
        cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': []})
    except Exception as e:
        print('lf active shot skip', str(e)[:120])
    ctx.close()

    # 6) 지도 마커 누른 순간 390
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.evaluate("() => { const e = document.querySelector('#krMap'); if (e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(400)
    shot(pg, 'sites_map_390')
    try:
        cdp = ctx.new_cdp_session(pg)
        cdp.send('DOM.enable'); cdp.send('CSS.enable'); cdp.send('DOM.getDocument', {'depth': 0})
        obj = cdp.send('Runtime.evaluate', {'expression': "document.querySelector('#krMap g.kr-reg')"})['result']
        node = cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']
        cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': ['active']})
        pg.wait_for_timeout(250)
        shot(pg, 'sites_map_active_390')
        cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': []})
    except Exception as e:
        print('map active shot skip', str(e)[:120])
    ctx.close()

    br.close()
    if srv:
        srv.shutdown()
print('shots done', PREFIX, base)
