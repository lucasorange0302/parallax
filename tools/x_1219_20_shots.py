#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 before/after 스크린샷 — before=v3.202 실서버 · after=v3.203 로컬."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3203'); SHOT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

if MODE == 'before':
    base = 'https://parallax-kr.vercel.app'; prefix = 'before'
else:
    srv, base = T.local_server(); prefix = 'after'


def scroll_el(pg, sel):
    pg.evaluate("""(sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""", sel)
    pg.wait_for_timeout(350)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    w0 = 2300 if MODE == 'before' else 1700
    wS = 800 if MODE == 'before' else 620
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(w0)
        # ① today top3 (+ focus)
        scroll_el(pg, '#heroTop3')
        pg.screenshot(path=str(SHOT / ('%s_today_top3_%d.png' % (prefix, w))))
        pg.evaluate("""() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.focus(); }""")
        pg.wait_for_timeout(250)
        pg.screenshot(path=str(SHOT / ('%s_today_top3_focus_%d.png' % (prefix, w))))
        # ⑤ hour-now badge
        if w == 390:
            pg.evaluate("""() => { const e = document.querySelector('.hour-now'); if (e) e.scrollIntoView({block: 'center', behavior: 'instant'}); }""")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(SHOT / ('%s_today_hournow_%d.png' % (prefix, w))))
        # ③ placeholder shots
        pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(wS + 200)
        scroll_el(pg, '#searchInput')
        pg.screenshot(path=str(SHOT / ('%s_catalog_ph_%d.png' % (prefix, w))))
        pg.evaluate("() => { location.hash = '#glossary'; }"); pg.wait_for_timeout(wS + 200)
        scroll_el(pg, '#glossSearch')
        pg.screenshot(path=str(SHOT / ('%s_glossary_ph_%d.png' % (prefix, w))))
        pg.evaluate("() => { location.hash = '#plan'; }"); pg.wait_for_timeout(wS + 200)
        scroll_el(pg, '#logPlace')
        pg.screenshot(path=str(SHOT / ('%s_plan_ph_%d.png' % (prefix, w))))
        # ④ science title
        pg.evaluate("() => { location.hash = '#science'; }"); pg.wait_for_timeout(wS + 300)
        pg.evaluate("""() => { const hs = [...document.querySelectorAll('#science .q, #science summary, #science h3, #science [class*=prin]')];
          const t = hs.find(x => (x.innerText || '').includes('반짝이고')) || hs[hs.length - 1];
          if (t) t.scrollIntoView({block: 'center', behavior: 'instant'}); }""")
        pg.wait_for_timeout(350)
        pg.screenshot(path=str(SHOT / ('%s_science_title_%d.png' % (prefix, w))))
        # ② live in view (1280)
        if w == 1280:
            pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(1900)
            scroll_el(pg, '#liveInView')
            pg.screenshot(path=str(SHOT / ('%s_live_iv_%d.png' % (prefix, w))))
        # full 20-screen sweep (390 only to keep count modest: 390 all + 1280 all)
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
