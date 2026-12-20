#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 20화면 보이는 글 전부 덤프(390) + 조작 누름 면 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3203_probe'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, tag in [(390, 844, True, 'm'), (1280, 800, False, 'd')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            txt = pg.evaluate("""() => { const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
              if (!vis) return ''; const out = [];
              const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
              while ((n = w.nextNode())) { const t = (n.nodeValue || '').trim(); if (!t) continue;
                const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('script') || el.closest('style') || el.closest('svg')) continue;
                const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; out.push(t); }
              return out.join('\\n'); }""")
            (OUT / ('%s_%s.txt' % (tag, st))).write_text(txt, encoding='utf-8')
        ctx.close()
    br.close()
print('done')
