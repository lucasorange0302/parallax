#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""쿠키 판정(글자 줄 재기)이 프레임을 얼마나 먹는지 — 3초 rAF 프레임 수."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

FPS = r"""() => new Promise(res => {
  let n = 0; const t0 = performance.now();
  function step() { n++; if (performance.now() - t0 < 3000) requestAnimationFrame(step); else res(JSON.stringify({frames: n, ms: Math.round(performance.now() - t0)})); }
  requestAnimationFrame(step);
})"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
            pg.wait_for_timeout(2500)
            print('catalog on ', pg.evaluate(FPS))
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','1');}catch(e){}")
            pg.evaluate("document.getElementById('cookieFloat').classList.add('is-hidden')")
            pg.wait_for_timeout(600)
            print('catalog off', pg.evaluate(FPS))
            print('errs', errs[:3])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
