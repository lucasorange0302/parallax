#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.166 전후 비교 스크린샷 — 더보기 공유 줄 · QR 카드 · 자료 출처 창

  before: deploy/astronomy--pickle (v3.165, 배포본 그대로) 를 로컬로 띄워 찍습니다.
  after : astronomy-site (v3.166)
"""
import functools
import http.server
import pathlib
import socketserver
import sys
import threading

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEFORE = ROOT.parent / 'deploy' / 'astronomy--pickle'
OUT = pathlib.Path('/workspace/screenshots/v3166')
OUT.mkdir(parents=True, exist_ok=True)


def serve(directory):
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    handler = functools.partial(Q, directory=str(directory))

    class S(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True
    srv = S(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, 'http://127.0.0.1:%d' % srv.server_address[1]


def menu_shot(br, base, path, name):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', (390, 844), True)
    pg.click('#tabMore')
    pg.wait_for_timeout(500)
    pg.evaluate("() => { const m = document.getElementById('moreMenu'); m.scrollTop = m.scrollHeight; }")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / name))
    ctx.close()


def main():
    srv_b, bb = serve(BEFORE)
    srv_a, base = T.local_server()      # astronomy-site
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        menu_shot(br, bb, 'mobile.html', 'before_more_menu_390.png')
        menu_shot(br, base, 'mobile.html', 'after_more_menu_390.png')

        # QR 공유 카드 (일반 · 레드라이트)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', (390, 844), True)
        pg.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / 'after_share_card_390.png'))
        pg.evaluate("() => { document.body.classList.add('red'); }")
        pg.wait_for_timeout(250)
        pg.evaluate("() => { const c = document.querySelector('.bwshare [data-share-close]'); if (c) c.click(); }")
        pg.wait_for_timeout(250)
        pg.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / 'after_share_card_red_390.png'))
        pg.evaluate("() => { const c = document.querySelector('.bwshare [data-share-close]'); if (c) c.click(); document.body.classList.remove('red'); }")
        pg.wait_for_timeout(250)

        # 자료 출처 창 — 위쪽(비상업 선언) · 가운데(하늘 자료) · 레드라이트
        pg.evaluate("() => window.Licenses.open()")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / 'after_license_390_top.png'))
        pg.evaluate("() => { const c = document.querySelector('.lic-card'); c.scrollTop = 700; }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / 'after_license_390_sky.png'))
        pg.evaluate("() => { const b = document.querySelector('[data-lic-jump=\"lic-photo\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(1100)
        pg.screenshot(path=str(OUT / 'after_license_390_photo.png'))
        pg.evaluate("() => { document.body.classList.add('red'); const c = document.querySelector('.lic-card'); c.scrollTop = 900; }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / 'after_license_390_red.png'))
        pg.evaluate("() => { window.Licenses.close(); document.body.classList.remove('red'); }")
        pg.wait_for_timeout(300)

        # 설명서 5번 · 달력 자료 출처 판 · 도감 출처 줄 · 뉴스 발치 · 자료관 발치
        pg.evaluate("() => { location.hash = '#manual'; }")
        pg.wait_for_timeout(700)
        pg.evaluate("() => { const b = document.getElementById('mnLicense'); b.scrollIntoView({block:'start'}); }")
        pg.wait_for_timeout(1400)
        pg.screenshot(path=str(OUT / 'after_manual_license_390.png'))
        pg.evaluate("() => { location.hash = '#calendar'; }")
        pg.wait_for_timeout(900)
        pg.evaluate("() => { const p = document.querySelector('#calendar .source-panel'); p.scrollIntoView({block:'start'}); }")
        pg.wait_for_timeout(1200)
        pg.screenshot(path=str(OUT / 'after_calendar_source_390.png'))
        pg.evaluate("() => { location.hash = '#catalog'; }")
        pg.wait_for_timeout(900)
        pg.evaluate("() => { const p = document.querySelector('.cat2-src'); p.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(1100)
        pg.screenshot(path=str(OUT / 'after_catalog_source_390.png'))
        ctx.close()

        # 데스크톱 — 자료 출처 창 · 더보기
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', (1280, 900), False)
        pg.evaluate("() => window.Licenses.open()")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / 'after_license_1280.png'))
        pg.evaluate("() => window.Licenses.close()")
        pg.wait_for_timeout(300)
        pg.click('#btnMore')
        pg.wait_for_timeout(500)
        pg.evaluate("() => { const m = document.getElementById('moreMenu'); m.scrollTop = m.scrollHeight; }")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / 'after_more_menu_1280.png'))
        ctx.close()
        br.close()
    srv_a.shutdown()
    srv_b.shutdown()
    print('shots ->', OUT)


if __name__ == '__main__':
    main()
