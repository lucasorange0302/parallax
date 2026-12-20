#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 화면별 스크린샷(390·1280). 사용: python3 tools/x_1217_shots.py <out_dir> [url] [states...]"""
import functools, http.server, pathlib, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
BASE = (sys.argv[2] if len(sys.argv) > 2 and sys.argv[2].startswith('http') else '')
STATES = sys.argv[3:] if len(sys.argv) > 3 else ['today', 'live', 'skymap', 'catalog']
RED = [s for s in STATES if s.startswith('red:')]
RED = [s.split(':', 1)[1] for s in RED]
STATES = [s for s in STATES if not s.startswith('red:')]


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = None
port = None
if not BASE:
    h = functools.partial(Q, directory=str(ROOT))
    class S(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
    srv = S(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, page_name, tag) in [(390, 844, True, 'mobile.html', 'm390'), (1280, 800, False, 'desktop.html', 'd1280')]:
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                             device_scale_factor=2, user_agent=UA if mob else None)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        base = BASE or f'http://127.0.0.1:{port}'
        pg.goto(f'{base}/{page_name}', wait_until='load')
        pg.wait_for_timeout(2500)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            pg.evaluate("() => window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            p = OUT / f'{tag}_{st}.png'
            pg.screenshot(path=str(p), full_page=False)
            print(p)
        for st in RED:
            pg.evaluate("() => { document.body.classList.add('red'); }")
            pg.wait_for_timeout(300)
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            pg.evaluate("() => window.scrollTo(0, 0)")
            pg.wait_for_timeout(250)
            p = OUT / f'{tag}_red_{st}.png'
            pg.screenshot(path=str(p), full_page=False)
            print(p)
            pg.evaluate("() => { document.body.classList.remove('red'); }")
        ctx.close()
    br.close()
if srv:
    srv.shutdown()
