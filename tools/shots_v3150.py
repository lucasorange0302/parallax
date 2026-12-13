#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.150 화면 캡처 — 통합 허브(11화면) · 서브탭 · 더보기 메뉴

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
  python3 tools/shots_v3150.py
  → ../screenshots/v3150/*.png
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT.parent / 'screenshots' / 'v3150'


def shot(pg, name):
    pg.screenshot(path=str(OUT / name))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()

        # ── 폰 390 ────────────────────────────────────────────────
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        pg.wait_for_timeout(2300)
        shot(pg, 'm390_hub_plan.png')
        for key, name in [('sites', 'm390_hub_sites.png'), ('learn', 'm390_hub_learn.png'),
                          ('glossary', 'm390_glossary.png'), ('news', 'm390_hub_news.png'),
                          ('board', 'm390_hub_board.png')]:
            pg.evaluate("(h) => { location.hash = '#' + h; }", key)
            pg.wait_for_timeout(700)
            shot(pg, name)
        # 붙박이 서브탭(스크롤한 상태)
        pg.evaluate("(h) => { location.hash = '#' + h; }", 'sites')
        pg.wait_for_timeout(600)
        pg.evaluate("() => window.scrollTo(0, 1100)")
        pg.wait_for_timeout(500)
        shot(pg, 'm390_sticky_tabs.png')
        # 더보기 메뉴
        pg.evaluate("() => window.scrollTo(0, 0)")
        pg.click('#tabMore')
        pg.wait_for_timeout(500)
        shot(pg, 'm390_more_menu.png')
        # 레드라이트 모드
        pg.evaluate("() => { document.getElementById('btnRed').click(); }")
        pg.wait_for_timeout(450)
        shot(pg, 'm390_more_menu_red.png')
        T.ok('shots 390 콘솔 오류 0', not errs, errs[:2])
        ctx.close()

        # ── 폰 360 ────────────────────────────────────────────────
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(360, 800), mobile=True)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        pg.wait_for_timeout(2200)
        shot(pg, 'm360_hub_learn.png')
        pg.click('#tabMore')
        pg.wait_for_timeout(500)
        shot(pg, 'm360_more_menu.png')
        ctx.close()

        # ── 태블릿 768 ─────────────────────────────────────────────
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(768, 1024), mobile=True)
        pg.wait_for_timeout(2200)
        shot(pg, 't768_hub_sites.png')
        ctx.close()

        # ── 데스크톱 1280 ──────────────────────────────────────────
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1280, 800), mobile=False)
        pg.wait_for_timeout(2200)
        shot(pg, 'd1280_hub_plan.png')
        pg.evaluate("() => { location.hash = '#learn'; }")
        pg.wait_for_timeout(700)
        shot(pg, 'd1280_hub_learn.png')
        pg.click('#btnMore')
        pg.wait_for_timeout(500)
        shot(pg, 'd1280_more_menu.png')
        T.ok('shots 1280 콘솔 오류 0', not errs, errs[:2])
        ctx.close()

        br.close()
        srv.shutdown()
    print('saved →', OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
