#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""뉴스 목록 상태 — 분류별 건수·출처 수·제목 겹침."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(8000)
    st = pg.evaluate("() => JSON.stringify((window.NewsUI && 1) ? (function(){ const n=document.querySelectorAll('.news-card').length; const sites=[...document.querySelectorAll('#news .nc-meta span:not(.nc-cat)')].map(x=>x.textContent); return {n, sites}; })() : {})")
    print(st[:400])
    chips = pg.evaluate("""() => [...document.querySelectorAll('#newsChips .chip')].map(c => c.textContent.trim())""")
    print('chips', chips)
    for cat in ('', 'astro', 'space'):
        pg.evaluate("(c) => { const b=[...document.querySelectorAll('#newsChips .chip')].find(x => x.getAttribute('data-news-cat')===c); b && b.click(); }", cat)
        pg.wait_for_timeout(400)
        n = pg.evaluate("() => document.querySelectorAll('#news .news-card').length")
        print('cat', repr(cat), '->', n)
    print('errs', errs[:2])
    br.close()
    srv.shutdown()
