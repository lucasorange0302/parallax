#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 화면별 버튼·링크·제목·머리글 실측 덤프."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return JSON.stringify({});
  const rows = [];
  vis.querySelectorAll('button, a, summary, [role=button]').forEach(e => {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const t = (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60);
    const aria = (e.getAttribute('aria-label') || '').trim();
    const title = (e.getAttribute('title') || '').trim();
    rows.push({tag: e.tagName, t, aria: aria.slice(0,50), title: title.slice(0,50), w: Math.round(r.width), h: Math.round(r.height), cls: (e.className||'').toString().slice(0,40)});
  });
  const heads = [...vis.querySelectorAll('h1,h2,h3,h4')].map(h => ({tag: h.tagName, t: h.innerText.replace(/\s+/g,' ').trim().slice(0,70), fs: getComputedStyle(h).fontSize, fw: getComputedStyle(h).fontWeight}));
  return JSON.stringify({rows, heads});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    out = {}
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900)
        out[st] = json.loads(pg.evaluate(JS))
    ctx.close()
    br.close()
    srv.shutdown()
pathlib.Path('/workspace/tmp/v3192_buttons.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
print('saved')
