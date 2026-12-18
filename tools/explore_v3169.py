#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.169 — 회차 후보 화면 살펴보기용 스냅샷

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
    python3 tools/explore_v3169.py [view ...]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3169')
OUT.mkdir(parents=True, exist_ok=True)
VIEWS = sys.argv[1:] or ['skymap', 'live', 'catalog', 'sites', 'learn', 'records', 'glossary', 'science']
WAIT = {'live': 2200, 'skymap': 2500, 'sites': 2500, 'records': 1500, 'catalog': 1500}


def main():
    srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(WAIT.get(v, 900))
                    tag = 'x_%s_%d' % (v, w)
                    pg.screenshot(path=str(OUT / (tag + '.png')), full_page=False)
                    info = pg.evaluate("""() => {
                      const sec = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
                      const sub = sec ? sec.querySelector('.section-sub') : null;
                      return {view: sec ? sec.dataset.view : null,
                              sub: sub ? sub.textContent.replace(/\\s+/g,' ').trim() : null,
                              heads: sec ? [...sec.querySelectorAll('h2,h3')].slice(0,4).map(e=>e.textContent.replace(/\\s+/g,' ').trim()) : []};
                    }""")
                    print(tag, json.dumps(info, ensure_ascii=False)[:300], errs[:1])
                ctx.close()
            br.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()
