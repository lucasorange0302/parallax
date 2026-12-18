#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APOD 카드 본문 실측 — 뉴스 화면에서 APOD 기사 카드의 제목·요약을 그대로 덤프."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

DUMP = r"""() => {
  const out = [];
  document.querySelectorAll('.news-card').forEach(c => {
    out.push({t: (c.querySelector('.nc-title')||{}).textContent,
              m: (c.querySelector('.nc-meta')||{}).textContent,
              s: (c.querySelector('.nc-sum')||{}).textContent});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if BASE:
        base = BASE
    else:
        srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(9000)
    st = pg.evaluate("() => (document.getElementById('newsStatus')||{}).textContent")
    print('STATUS:', st)
    items = json.loads(pg.evaluate(DUMP))
    print('CARDS:', len(items))
    for i, it in enumerate(items):
        print('---', i, it['m'])
        print('  T:', it['t'])
        print('  S:', it['s'])
    print('ERRS:', errs[:5])
    br.close()
    if not BASE:
        srv.shutdown()
