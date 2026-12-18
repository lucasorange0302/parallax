#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뉴스 화면 눈으로 보기 — 카드 목록과 APOD 상세 창."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'now'
OUT = pathlib.Path('/workspace/screenshots/v3153')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if BASE:
        base = BASE
    else:
        srv, base = T.local_server()
    for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#news', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for _ in range(14):
            pg.wait_for_timeout(500)
            print(w, pg.evaluate("() => ((document.getElementById('newsStatus')||{}).textContent||'') + ' / ' + document.querySelectorAll('.news-card').length"))
        pg.screenshot(path=str(OUT / ('%s_news_%d.png' % (TAG, w))))
        # APOD 카드 상세 열기
        n = pg.evaluate("""() => {
          const cards = [...document.querySelectorAll('.news-card')];
          const i = cards.findIndex(c => /APOD/.test(c.textContent));
          if (i < 0) return -1;
          document.querySelectorAll('.news-card')[i].click();
          return i;
        }""")
        pg.wait_for_timeout(700)
        if n >= 0:
            pg.screenshot(path=str(OUT / ('%s_news_apod_%d.png' % (TAG, w))))
            txt = pg.evaluate("() => (document.getElementById('newsModalBody')||{}).innerText")
            print('MODAL %d:' % w, txt[:600].replace('\n', ' | '))
        print('errcount', len(errs), errs[:2])
        ctx.close()
    br.close()
    if not BASE:
        srv.shutdown()
