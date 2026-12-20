#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 20화면 보이는 글 전수 덤프/패턴 스캔 (로컬·원격 둘 다)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/tmp/v3193/texts.json')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if not BASE:
        srv, base = T.local_server()
    else:
        base = BASE
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(800)
        out[st] = pg.evaluate("""() => { const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden);
          return v ? v.innerText : ''; }""")
    ctx.close()
    br.close()
    if srv:
        srv.shutdown()
OUT.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print('wrote', OUT, sum(len(v) for v in out.values()))
