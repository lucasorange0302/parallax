#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.194 — 화면별 버튼·링크 이름 전수 + 안내 문구 패턴."""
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
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a, [role=button], summary').forEach(e => {
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (e.closest('details:not([open])') && e.tagName !== 'SUMMARY' && !e.closest('summary')) return;
    const t = (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim();
    if (!t) return;
    out.push({t: t.slice(0, 48), tag: e.tagName.toLowerCase(), cls: (e.className || '').toString().slice(0, 36),
              w: Math.round(r.width), h: Math.round(r.height), href: e.getAttribute('href') || ''});
  });
  return JSON.stringify(out);
}"""

out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700)
        out[st] = json.loads(pg.evaluate(JS))
    ctx.close()
    br.close()
    srv.shutdown()
pathlib.Path('/workspace/tmp/v3194/labels.json').write_text(json.dumps(out, ensure_ascii=True, indent=0), encoding='utf-8')
for st, rows in out.items():
    print('==', st, len(rows))
    for r in rows:
        print('  [%s] %s %s' % (r['tag'], r['cls'][:22], r['t'][:44]))
