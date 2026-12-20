#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.182 — 전·후 대조 스크린샷(요소 단위 클립).  before 는 실서버(v3.181), after 는 로컬."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'      # before | after
OUT = pathlib.Path('/workspace/screenshots/v3182' if MODE == 'after' else '/workspace/tmp/v3182_before')
OUT.mkdir(parents=True, exist_ok=True)

SHOTS = [
    ('live390', 'mobile.html', 390, True, '#live', '#live .live-stage'),
    ('today390_hours', 'mobile.html', 390, True, '#today', '#today .hourly-plan'),
    ('today390_ctrl', 'mobile.html', 390, True, '#today', '#today .control-panel'),
    ('catalog390_card', 'mobile.html', 390, True, '#catalog', '#catalog .obj-card'),
    ('notices390', 'mobile.html', 390, True, '#notices', '#notices .nt-list'),
    ('records390', 'mobile.html', 390, True, '#records', '#records .rec-top'),
    ('news390', 'mobile.html', 390, True, '#news', '#news .news-card'),
    ('plan390', 'mobile.html', 390, True, '#plan', '#plan .lf-scale'),
    ('learn390', 'mobile.html', 390, True, '#learn', '#learn .lu-fonts'),
    ('live1280', 'desktop.html', 1280, False, '#live', '#live .live-stage'),
    ('catalog1280_card', 'desktop.html', 1280, False, '#catalog', '#catalog .obj-card'),
]


def main():
    srv, base = (None, T.VERCEL) if MODE == 'before' else (None, None)
    if MODE == 'after':
        srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        cache = {}
        for (name, page, w, mob, view, sel) in SHOTS:
            key = (page, w)
            if key not in cache:
                ctx, pg, errs = T.open_page(br, base, page, view, viewport=(w, 844 if mob else 800), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                cache[key] = (ctx, pg)
            ctx, pg = cache[key]
            pg.evaluate("v => { location.hash = v; }", view)
            pg.wait_for_timeout(900)
            try:
                pg.locator(sel).first.screenshot(path=str(OUT / ('%s_%s.png' % (MODE, name))))
            except Exception as e:
                print('skip', name, str(e)[:60])
        for ctx, _ in cache.values():
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    print('saved', OUT)


if __name__ == '__main__':
    main()
