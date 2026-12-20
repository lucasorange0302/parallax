#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 20화면 렌더 텍스트를 뽑아 표기·문구 후보 찾기."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3204_probe'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

TXT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '';
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  const out = []; let n;
  while ((n = walk.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('script, style') || el.closest('svg')) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    out.push(t);
  }
  return out.join('\n');
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1400)
        res[st] = pg.evaluate(TXT)
    ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('text_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for st, t in res.items():
    print('%-12s %5d chars' % (st, len(t)))
print('WROTE', OUT / ('text_%s.json' % MODE))
