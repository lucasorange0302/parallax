#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.183 탐색용 — 화면에 이름 없이 찍힌 「—」·undefined·NaN 찾기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

SCAN = r"""() => {
  const out = {dash: [], bad: []};
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  const vis = el => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    const cs = getComputedStyle(el);
    return cs.visibility !== 'hidden' && cs.display !== 'none' && el.offsetParent !== null;
  };
  let n;
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').trim();
    if (!t) continue;
    const p = n.parentElement;
    if (!p || !vis(p)) continue;
    const chain = [];
    let q = p;
    for (let i = 0; i < 3 && q; i++) { chain.push(q.tagName.toLowerCase() + '.' + ((q.className || '').toString().split(' ')[0] || '')); q = q.parentElement; }
    const ptxt = (p.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 70);
    if (/^[—–-]$/.test(t)) out.dash.push({t: t, chain: chain.join(' < '), around: ptxt});
    if (/undefined|NaN|null|\[object/.test(t)) out.bad.push({t: t.slice(0, 40), chain: chain.join(' < '), around: ptxt});
  }
  return JSON.stringify(out);
}"""


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
    srv = None
    if not base:
        srv, base = T.local_server()
    with sync_playwright() as p:
        br = p.chromium.launch()
        for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            for st in STATES:
                pg.evaluate("location.hash = '#%s'" % st)
                pg.wait_for_timeout(1000)
                d = json.loads(pg.evaluate(SCAN))
                if d['dash'] or d['bad']:
                    print('\n== %s @%d ==' % (st, w))
                    seen = set()
                    for it in d['dash']:
                        k = it['chain'] + '|' + it['around']
                        if k in seen:
                            continue
                        seen.add(k)
                        print('  — %s   «%s»' % (it['chain'], it['around']))
                    for it in d['bad']:
                        print('  !! %s   «%s»' % (it['chain'], it['around']))
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
