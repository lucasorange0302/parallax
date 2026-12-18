#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 탐색 — 흐름 눌러 보기(오늘 칩·내 위치·이번 주말·기능 찾기·더보기 메뉴)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3173_explore')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2000)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(500)

            def state(tag):
                s = pg.evaluate("""() => ({
                  date: (document.getElementById('dateInput')||{}).value,
                  time: (document.getElementById('timeInput')||{}).value,
                  sid: (document.getElementById('sidoSelect')||{}).value,
                  sig: (document.getElementById('sigunguSelect')||{}).value,
                  hash: location.hash,
                  body: document.querySelector('#today .today-title, #today h2') ? document.querySelector('#today .today-title, #today h2').textContent.slice(0,40) : ''
                })""")
                print(tag, json.dumps(s, ensure_ascii=False))

            state('initial')
            # 칩 목록
            chips = pg.evaluate("[...document.querySelectorAll('#quickChips button, .quick-chips button, [class*=chip]')].filter(b=>b.offsetParent).map(b=>b.id+'|'+b.textContent.trim().slice(0,24))")
            print('chips', chips[:20])

            # 이번 주말 칩
            for label in ['이번 주말', '별 보기 좋은 날', '작은곰자리', '보름달', '오늘 밤']:
                el = pg.locator("#today button", has_text=label).first
                if el.count() == 0:
                    print('no chip', label); continue
                el.click()
                pg.wait_for_timeout(900)
                state('chip:' + label)

            # 내 위치
            el = pg.locator("#today button", has_text='내 위치').first
            if el.count():
                el.click()
                pg.wait_for_timeout(1500)
                state('내위치(거부)')

            # 더보기 메뉴
            pg.click('#tabMore')
            pg.wait_for_timeout(500)
            menu = pg.evaluate("""() => {
              const m = document.getElementById('moreMenu');
              return [...m.querySelectorAll('a,button')].filter(b=>b.offsetParent).map(b=> (b.id||b.className||'') + '|' + (b.textContent||'').replace(/\\s+/g,' ').trim().slice(0,40));
            }""")
            print('MORE MENU:')
            for m in menu:
                print('  ', m)
            pg.screenshot(path=str(OUT / 'more_menu_open.png'))
            pg.keyboard.press('Escape')
            print('errs', errs)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
