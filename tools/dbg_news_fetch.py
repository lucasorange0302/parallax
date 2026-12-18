#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뉴스 보충 요청이 모바일에서 왜 안 오는지 — fetch 기록."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

INIT = """
window.__FL = [];
try {
  const of = window.fetch;
  window.fetch = function (u, o) {
    const url = String(u);
    if (url.indexOf('spaceflightnewsapi') >= 0) window.__FL.push('start ' + url);
    let p;
    try { p = of.apply(window, arguments); } catch (e) { window.__FL.push('throw ' + e.message); throw e; }
    return p.then(r => { if (url.indexOf('spaceflightnewsapi') >= 0) window.__FL.push('ok ' + r.status + ' ' + url); return r; },
                  e => { if (url.indexOf('spaceflightnewsapi') >= 0) window.__FL.push('fail ' + (e && e.name) + ' ' + url); throw e; });
  };
} catch (e) { window.__FL.push('wrapfail ' + e.message); }
"""

for mob in (True, False):
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#news',
                                   viewport=(390, 844) if mob else (1280, 800), mobile=mob, init_extra=INIT)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        fails = []
        pg.on('requestfailed', lambda r: fails.append((r.url[:100], r.failure)))
        pg.wait_for_timeout(9000)
        print('mobile' if mob else 'desktop', pg.evaluate("() => document.querySelectorAll('.news-card').length"))
        print(' fetch log:', pg.evaluate("() => window.__FL"))
        print(' requestfailed:', fails[:6])
        print(' errs:', errs[:3])
        br.close()
        srv.shutdown()
