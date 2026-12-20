#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.204 before/after 스크린샷 — before=v3.203 실서버 · after=v3.204 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3204'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'


def scroll_el(pg, sel):
    pg.evaluate("""(sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""", sel)
    pg.wait_for_timeout(300)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2300 if MODE == 'before' else 1700
    wS = 800 if MODE == 'before' else 620
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(w0)
        # ① 대화상자 — 상세(오늘 밤 추천 카드)
        pg.evaluate("() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }")
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(SHOT / ('%s_dialog_detail_%d.png' % (prefix, w))))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        # ② 밤하늘 카드
        if w == 390:
            pg.evaluate("() => { const b = document.querySelector('#btnNightCard'); if (b) b.click(); }")
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(SHOT / ('%s_dialog_nightcard_%d.png' % (prefix, w))))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        # ③ 뉴스 상세
        pg.evaluate("() => { location.hash = '#news'; }"); pg.wait_for_timeout(wS + 400)
        try:
            pg.wait_for_selector('.news-card', timeout=6000)
            pg.wait_for_timeout(300)
            pg.evaluate("() => { const c = document.querySelector('.news-card'); if (c) c.click(); }")
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(SHOT / ('%s_dialog_news_%d.png' % (prefix, w))))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        except Exception:
            pass
        # ④ 공유 카드
        pg.evaluate("() => { if (window.OneulBam && OneulBam.shareCard) OneulBam.shareCard(); }")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(SHOT / ('%s_dialog_share_%d.png' % (prefix, w))))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        # ⑤ 피드백 창 (390)
        if w == 390:
            pg.evaluate("() => { if (window.Feedback) Feedback.open(); }")
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(SHOT / ('%s_dialog_feedback_%d.png' % (prefix, w))))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        # ⑥ 데스크톱 슬라이더 (1280)
        if w == 1280:
            pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(1700)
            scroll_el(pg, '#liveAz')
            pg.screenshot(path=str(SHOT / ('%s_slider_live_%d.png' % (prefix, w))))
            pg.evaluate("() => { location.hash = '#plan'; }"); pg.wait_for_timeout(wS + 200)
            scroll_el(pg, '#logSeeing')
            pg.screenshot(path=str(SHOT / ('%s_slider_plan_%d.png' % (prefix, w))))
            pg.evaluate("() => { location.hash = '#lab'; }"); pg.wait_for_timeout(wS + 200)
            scroll_el(pg, '#exSecs')
            pg.screenshot(path=str(SHOT / ('%s_slider_lab_%d.png' % (prefix, w))))
        # ⑦ 화면 전수 (390 만)
        if w == 390:
            pg.evaluate("() => { location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(600)
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
                pg.wait_for_timeout(wS if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else wS + 500)
                pg.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, st, w))))
        ctx.close()
    br.close()
    if MODE != 'before':
        srv.shutdown()
print('done', MODE)
