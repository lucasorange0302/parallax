#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.199 before/after 항목별 스크린샷 — before=v3.198 실서버(parallax-kr.vercel.app) · after=v3.199 로컬."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3199'); SHOT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if MODE == 'before':
        base = 'https://parallax-kr.vercel.app'; prefix = 'before'; wait0 = 2600; waitS = 900
    else:
        srv, base = T.local_server(); prefix = 'after'; wait0 = 1600; waitS = 650

    def open_at(hash_, w=390, h=844, mob=True):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(wait0)
        return ctx, pg, errs

    def shot(el, name):
        try:
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(280)
            el.screenshot(path=str(SHOT / name)); return True
        except Exception as e:
            print('shot_err', name, str(e)[:100]); return False

    # ① sites Bortle
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#sites', w, h, mob)
        pg.wait_for_timeout(600)
        el = pg.query_selector('#siteGrid .site-card')
        if el: shot(el, '%s_sites_bortle_%d.png' % (prefix, w))
        ctx.close()

    # ② records 배
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#records', w, h, mob)
        pg.wait_for_timeout(400)
        el = pg.query_selector('#records .rec-card')
        if el: shot(el, '%s_records_bat_%d.png' % (prefix, w))
        ctx.close()

    # ③ guide twilight · glossary · manual · notices head
    ctx, pg, errs = open_at('#guide')
    el = pg.query_selector('#twilightList')
    if el: shot(el, '%s_guide_twilight_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#glossary')
    try:
        pg.fill('#glossSearch', '월령'); pg.wait_for_timeout(700)
        pg.evaluate("() => { const s=document.querySelector('#glossaryList .gloss-item summary'); if (s) s.click(); }")
        pg.wait_for_timeout(500)
        el = pg.query_selector('#glossaryList .gloss-item')
        if el: shot(el, '%s_glossary_moonage_390.png' % prefix)
        pg.fill('#glossSearch', 'Bortle 등급'); pg.wait_for_timeout(700)
        pg.evaluate("() => { const s=document.querySelector('#glossaryList .gloss-item summary'); if (s) s.click(); }")
        pg.wait_for_timeout(500)
        el = pg.query_selector('#glossaryList .gloss-item')
        if el: shot(el, '%s_glossary_bortle_390.png' % prefix)
    except Exception as e:
        print('glossary err', str(e)[:120])
    ctx.close()

    ctx, pg, errs = open_at('#manual')
    el = pg.evaluate_handle("""() => { const es=[...document.querySelectorAll('#manual .op-txt')];
      return es.find(e => (e.innerText||'').includes('시야 1′')) || null; }""").as_element()
    if el: shot(el, '%s_manual_fov_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#notices')
    el = pg.query_selector('#ntStats')
    if el: shot(el, '%s_notices_head_390.png' % prefix)
    el = pg.query_selector('#notices .nt-badge')
    card = pg.evaluate_handle("() => { const b=document.querySelector('#notices .nt-badge'); return b ? b.closest('.nt-card') : null; }").as_element()
    if card: shot(card, '%s_notices_badge_390.png' % prefix)
    ctx.close()

    # ④ today daynote + moon line
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#today', w, h, mob)
        pg.wait_for_timeout(800)
        el = pg.query_selector('#dayNote')
        if el: shot(el, '%s_today_daynote_%d.png' % (prefix, w))
        el = pg.query_selector('#heroSummary .sum-moon')
        if el: shot(el, '%s_today_moon_%d.png' % (prefix, w))
        ctx.close()

    # ⑤ 10px 글자 — skymap dock · calendar weekday · mysky badge
    ctx, pg, errs = open_at('#skymap')
    pg.wait_for_timeout(700)
    el = pg.evaluate_handle("""() => [...document.querySelectorAll('.tm-dock')].find(d => d.getBoundingClientRect().width > 0) || null""").as_element()
    if el: shot(el, '%s_skymap_dock_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#calendar')
    el = pg.query_selector('.skc-dow')
    if el: shot(el, '%s_calendar_dow_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#mysky')
    el = pg.query_selector('#myskyPage .ms-card, .ms-card')
    if el: shot(el, '%s_mysky_badge_390.png' % prefix)
    ctx.close()

    # ⑥ 손끝 — plan ticks · hour cell · live center name
    ctx, pg, errs = open_at('#plan')
    el = pg.query_selector('.lf-scale')
    if el: shot(el, '%s_plan_ticks_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#today')
    pg.wait_for_timeout(600)
    el = pg.query_selector('#hourlyPlan .hour-cell')
    if el: shot(el, '%s_today_hourcell_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#live')
    pg.wait_for_timeout(700)
    el = pg.query_selector('.live-center-card')
    if el: shot(el, '%s_live_center_390.png' % prefix)
    ctx.close()

    # 20화면 전수 (390 · 1280)
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#today', w, h, mob)
        for st in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
                   'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
                   'lab', 'manual', 'mypage']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(waitS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else waitS + 500)
            pg.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, st, w))))
        ctx.close()
    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done', MODE)
