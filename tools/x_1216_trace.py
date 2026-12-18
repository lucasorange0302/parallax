#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""쿠키 자리·속도 추적 — 글자 위에서 머무는지 확인."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEW = sys.argv[2] if len(sys.argv) > 2 else 'records'
PROBE = r"""() => {
  const cf = document.getElementById('cookieFloat');
  const b = cf.getBoundingClientRect();
  return JSON.stringify({x: Math.round(b.left), y: Math.round(b.top), cls: cf.className,
    op: getComputedStyle(cf).opacity, tx: (window.__cfdbg || null)});
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + VIEW, viewport=(390, 844), mobile=True)
            pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
            pg.wait_for_timeout(2500)
            for i in range(24):
                print(pg.evaluate(PROBE))
                pg.wait_for_timeout(500)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
