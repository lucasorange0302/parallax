#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 첫 화면 로딩 성능(전송량·FCP·DCL·긴 작업) 재기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

PROBE = r"""() => {
  const nav = performance.getEntriesByType('navigation')[0] || {};
  const paints = {};
  performance.getEntriesByType('paint').forEach(p => paints[p.name] = Math.round(p.startTime));
  const res = performance.getEntriesByType('resource').map(r => ({n: r.name.split('/').pop().slice(0, 40),
    b: r.transferSize, d: Math.round(r.duration)}));
  const total = res.reduce((a, r) => a + (r.b || 0), 0);
  const top = res.sort((a, b) => (b.b || 0) - (a.b || 0)).slice(0, 12);
  return JSON.stringify({ttfb: Math.round(nav.responseStart), dcl: Math.round(nav.domContentLoadedEventEnd),
    load: Math.round(nav.loadEventEnd), paints, n: res.length, total, top});
}"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
            pg.wait_for_timeout(2500)
            print('##', w, pg.evaluate(PROBE)[:1600])
            ctx.close()
        br.close()


if __name__ == '__main__':
    main()
