#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.201 before/after 항목별 스크린샷 — before=v3.200 실서버 · after=v3.201 로컬."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3201'); SHOT.mkdir(parents=True, exist_ok=True)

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
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(wait0)
        return ctx, pg, errs

    def snap(pg, sel, name, allm=False):
        try:
            loc = pg.locator(sel)
            n = loc.count()
            if not n: print('missing', name); return False
            el = loc.first if not allm else loc.nth(allm if isinstance(allm, int) and allm is not True else 0)
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
            el.screenshot(path=str(SHOT / name), timeout=6000)
            return True
        except Exception as e:
            print('shot_err', name, str(e)[:120]); return False

    # ① guide — step 1 · step 5 (「오늘 밤」 · 레드라이트 모드 · 관측 로그 링크)
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#guide', w, h, mob)
        steps = pg.locator('#beginnerSteps .step')
        for idx, tag in [(0, 'guide_step1'), (2, 'guide_step3'), (4, 'guide_step5'), (6, 'guide_step7')]:
            try:
                el = steps.nth(idx); el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
                el.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, tag, w))), timeout=6000)
            except Exception as e: print('err', tag, str(e)[:90])
        ctx.close()

    # ① calendar source list · lab explain
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#calendar', w, h, mob); pg.wait_for_timeout(500)
        snap(pg, '#calendar .source-list', '%s_calendar_src_%d.png' % (prefix, w))
        ctx.close()
        ctx, pg, errs = open_at('#lab', w, h, mob)
        try:
            pg.evaluate("() => { document.querySelectorAll('#lab .explain').forEach(d => d.open = true); }")
            pg.wait_for_timeout(400)
        except Exception: pass
        snap(pg, '#lab .explain', '%s_lab_explain_%d.png' % (prefix, w))
        ctx.close()

    # ① today custom coords row (위경도 직접 입력) + cloud note (Open-Meteo)
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#today', w, h, mob); pg.wait_for_timeout(500)
        snap(pg, '#controlPanel .control-row-sub', '%s_today_custom_%d.png' % (prefix, w))
        snap(pg, '#cloudPanel .panel-head', '%s_today_cloudnote_%d.png' % (prefix, w))
        # ② scores 13칸
        try: pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
        except Exception: pass
        snap(pg, '#cloudChart .cc-scores', '%s_today_scores_%d.png' % (prefix, w))
        ctx.close()

    # ② 360 scores
    ctx, pg, errs = open_at('#today', 360, 800, True)
    try: pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
    except Exception: pass
    snap(pg, '#cloudChart .cc-scores', '%s_today_scores_360.png' % prefix)
    ctx.close()

    # ④ search boxes
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#catalog', w, h, mob); pg.wait_for_timeout(700)
        snap(pg, '#catalog .filter-bar .search-box', '%s_catalog_search_%d.png' % (prefix, w))
        ctx.close()
        ctx, pg, errs = open_at('#glossary', w, h, mob); pg.wait_for_timeout(600)
        snap(pg, '#glossary .search-box', '%s_glossary_search_%d.png' % (prefix, w))
        ctx.close()

    # ② km 붙임 — 도감 태양 카드 · 기록관 TON 618 · 과학 500 법칙 공식
    ctx, pg, errs = open_at('#catalog'); pg.wait_for_timeout(700)
    snap(pg, '#catalogGrid .obj-card', '%s_catalog_sun_390.png' % prefix)
    ctx.close()
    ctx, pg, errs = open_at('#records'); pg.wait_for_timeout(700)
    try:
        pg.locator('[data-rec="ton618"]').first.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
        pg.locator('[data-rec="ton618"]').first.screenshot(path=str(SHOT / ('%s_records_ton_390.png' % prefix)), timeout=6000)
    except Exception as e: print('err ton', str(e)[:100])
    ctx.close()
    ctx, pg, errs = open_at('#science'); pg.wait_for_timeout(700)
    try:
        pg.evaluate("() => { const d=[...document.querySelectorAll('#principlesList details.principle')].find(x=>/500 법칙과 NPF/.test(x.querySelector('summary').innerText)); if (d) d.open = true; }")
        pg.wait_for_timeout(500)
        pg.evaluate("() => { const d=[...document.querySelectorAll('#principlesList details.principle')].find(x=>/500 법칙과 NPF/.test(x.querySelector('summary').innerText)); if (d) d.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        pg.locator('#principlesList code.p-formula').first.screenshot(path=str(SHOT / ('%s_science_500_390.png' % prefix)), timeout=6000)
        pg.locator('#principlesList details.principle').nth(1).screenshot(path=str(SHOT / ('%s_science_500card_390.png' % prefix)), timeout=6000)
    except Exception as e: print('err science', str(e)[:120])
    ctx.close()

    # ⑤ 우주 쿠키 서랍 「지금 하늘」 미니 상자 (관측 지수)
    ctx, pg, errs = open_at('#today')
    try:
        pg.evaluate("() => { if (window.SpaceUI) SpaceUI.openCookie(); }")
        pg.wait_for_timeout(1200)
        snap(pg, '#ckSky', '%s_drawer_sky_390.png' % prefix)
    except Exception as e: print('err drawer', str(e)[:120])
    ctx.close()

    # ① records TON 618 · ② explain details
    if MODE != 'before':
        srv.shutdown()
    br.close()
print('done', MODE)
