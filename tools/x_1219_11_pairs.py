#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 before/after 항목별 스크린샷 — before=v3.199 실서버 · after=v3.200 로컬."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3200'); SHOT.mkdir(parents=True, exist_ok=True)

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

    def shot(pg, el, name):
        try:
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(280)
            el.screenshot(path=str(SHOT / name)); return True
        except Exception as e:
            print('shot_err', name, str(e)[:100]); return False

    # ②③ ④ glossary — 검색으로 항목 하나만 펼쳐 그 카드만 찍기
    for term, tag, w, h, mob in [('코로나', 'glossary_corona', 390, 844, True),
                                 ('박명', 'glossary_twilight', 390, 844, True),
                                 ('분해능', 'glossary_resolution', 390, 844, True),
                                 ('실시야', 'glossary_fov', 390, 844, True),
                                 ('적위', 'glossary_dec', 390, 844, True),
                                 ('코로나', 'glossary_corona_1280', 1280, 800, False)]:
        ctx, pg, errs = open_at('#glossary', w, h, mob)
        try:
            pg.fill('#glossSearch', term); pg.wait_for_timeout(waitS)
            pg.evaluate("() => { const s=document.querySelector('#glossaryList .gloss-item summary'); if (s) s.click(); }")
            pg.wait_for_timeout(500)
            el = pg.query_selector('#glossaryList .gloss-item')
            if el: shot(pg, el, '%s_%s_%d.png' % (prefix, tag, w))
        except Exception as e:
            print('err', tag, str(e)[:120])
        ctx.close()

    # ① catalog aim 버튼 · 출처 링크
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#catalog', w, h, mob)
        pg.wait_for_timeout(500)
        card = pg.query_selector('#catalogGrid .obj-card')
        if card: shot(pg, card, '%s_catalog_aim_%d.png' % (prefix, w))
        ctx.close()

    # ① today 추천 카드 aim 버튼 · 지수 13칸
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#today', w, h, mob)
        pg.evaluate("() => { const el=document.querySelector('#cloudChart'); if(el) el.scrollIntoView(); }")
        pg.wait_for_timeout(600)
        el = pg.query_selector('#cloudChart .cc-scores')
        if el: shot(pg, el, '%s_today_scores_%d.png' % (prefix, w))
        rec = pg.query_selector('#today .hour-obj, #today .rec-card')
        if rec: shot(pg, rec, '%s_today_rec_%d.png' % (prefix, w))
        ctx.close()

    # ① records 안내 줄 · Q&A 펼침
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_at('#records', w, h, mob)
        pg.wait_for_timeout(400)
        el = pg.query_selector('#records .rec-guide')
        if el: shot(pg, el, '%s_records_guide_%d.png' % (prefix, w))
        el = pg.query_selector('#records .rec-qa')
        if el: shot(pg, el, '%s_records_qa_%d.png' % (prefix, w))
        ctx.close()

    # ① manual 조작 사전 항목
    ctx, pg, errs = open_at('#manual')
    el = pg.query_selector('text=도감·기록관의')
    try:
        pg.evaluate("() => { const el=[...document.querySelectorAll('.op-txt')].find(x=>/도감·기록관/.test(x.innerText)); if(el) el.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(500)
        els = pg.query_selector_all('.op-txt')
        for e in els:
            if '도감·기록관' in (e.inner_text() or ''):
                shot(pg, e, '%s_manual_aim_390.png' % prefix); break
    except Exception as e:
        print('err manual', str(e)[:100])
    ctx.close()

    # ④ skymap 방향 칩 · lab 펼침 줄 · ⑤ skymap 390
    ctx, pg, errs = open_at('#skymap')
    pg.wait_for_timeout(700)
    el = pg.query_selector('.tm-dock')
    if el: shot(pg, el, '%s_skymap_dock_390.png' % prefix)
    ctx.close()

    ctx, pg, errs = open_at('#lab')
    el = pg.query_selector('.explain')
    if el: shot(pg, el, '%s_lab_explain_390.png' % prefix)
    ctx.close()

    if MODE != 'before':
        srv.shutdown()
    br.close()
print('done', MODE)
