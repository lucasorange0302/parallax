#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.169 — 허브 서브탭·카드 상세 살펴보기 (후보 화면 탐색)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3169')
OUT.mkdir(parents=True, exist_ok=True)


def run(pg, name, hash_=None, wait=1200, click=None, full=False):
    if hash_:
        pg.evaluate("location.hash = '#%s'" % hash_)
    pg.wait_for_timeout(wait)
    if click:
        pg.evaluate(click)
        pg.wait_for_timeout(wait)
    pg.screenshot(path=str(OUT / (name + '.png')), full_page=full)
    print(name, 'ok')


def main():
    srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(2500)
            pg.screenshot(path=str(OUT / 'x_sites_map_390.png'))
            # scroll down to the site list
            pg.evaluate("""() => { const s = document.getElementById('sites');
              const h = s.querySelector('.sites-list, #siteList, [data-sites]');
              if (h) h.scrollIntoView(); else window.scrollBy(0, 900); }""")
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(OUT / 'x_sites_list_390.png'))
            info = pg.evaluate("""() => {
              const s = document.getElementById('sites');
              return {sub: (s.querySelector('.section-sub')||{}).textContent,
                ids: [...s.querySelectorAll('[id]')].map(e=>e.id).slice(0,40),
                cards: s.querySelectorAll('.site-card, .sites-card, article').length};
            }""")
            print(json.dumps(info, ensure_ascii=False)[:900])
            # learn hub tabs
            for tab in ['guide', 'glossary', 'science', 'records']:
                run(pg, 'x_learn_%s_390' % tab, tab, 1100)
            # catalog quiz tab
            pg.evaluate("location.hash = '#catalog'")
            pg.wait_for_timeout(1000)
            pg.evaluate("() => { const b = document.getElementById('tabQuiz'); if (b) b.click(); }")
            pg.wait_for_timeout(1400)
            pg.screenshot(path=str(OUT / 'x_quiz_390.png'))
            print('errors', errs[:3])
            ctx.close()
            br.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()
