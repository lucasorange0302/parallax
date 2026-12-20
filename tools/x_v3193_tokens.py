#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 카드·패널·버튼의 반지름·안쪽 여백·전환 실측."""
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
  if (!vis) return '{}';
  const out = [];
  vis.querySelectorAll('*').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width < 120 || r.height < 30) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (cs.backgroundColor === 'rgba(0, 0, 0, 0)' && cs.borderTopWidth === '0px') return;
    const rad = cs.borderTopLeftRadius;
    if (parseFloat(rad) <= 2) return;
    const cls = (e.className || '').toString().split(' ').filter(x => x && !/^(is-|active|open)/.test(x)).slice(0, 2).join('.');
    out.push({c: cls || e.tagName.toLowerCase(), rad, pad: cs.padding, bg: cs.backgroundColor.slice(0, 22), bd: cs.borderTopColor.slice(0, 22), sh: cs.boxShadow === 'none' ? 0 : 1});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(800)
    from collections import Counter
    radc = Counter(); padc = Counter(); ex = {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700)
        for it in json.loads(pg.evaluate(JS)):
            radc[it['rad']] += 1
            padc[it['pad']] += 1
            ex.setdefault((it['rad'], it['pad']), set()).add(it['c'])
    print('radius:', radc.most_common(14))
    print('padding:', padc.most_common(14))
    print('combos:')
    for k, v in sorted(ex.items(), key=lambda kv: -len(kv[1]))[:30]:
        print(' ', k, len(v), list(v)[:8])
    ctx.close(); br.close(); srv.shutdown()
