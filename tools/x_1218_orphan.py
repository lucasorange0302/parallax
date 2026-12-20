#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 숫자와 단위가 줄에서 갈라지는 자리 실측(Range.getClientRects)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
DEV = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

JS = r"""() => {
  const SEC = document.querySelector('section[data-view]:not([hidden])');
  if (!SEC) return '[]';
  const re = /\d[\d.,]*\s*(?:시간|분|초|km|m(?![a-z가-힣])|cm|mm|개|곳|명|일|년|월|%|°C|°|등급|등|점|배|AU|ly|억|만)/g;
  const out = [];
  const walker = document.createTreeWalker(SEC, NodeFilter.SHOW_TEXT, null);
  let node;
  while ((node = walker.nextNode())) {
    const p = node.parentElement;
    if (!p) continue;
    const cs = getComputedStyle(p);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const txt = node.nodeValue || '';
    if (txt.length < 2)
      continue;
    let m;
    re.lastIndex = 0;
    while ((m = re.exec(txt))) {
      if (m.index + m[0].length > txt.length) break;
      const r = document.createRange();
      r.setStart(node, m.index); r.setEnd(node, m.index + m[0].length);
      const rects = r.getClientRects();
      const ys = new Set([...rects].map(x => Math.round(x.top)));
      if (ys.size > 1) {
        out.push({t: m[0], line: txt.slice(Math.max(0, m.index - 12), m.index + m[0].length + 10).replace(/\s+/g, ' '),
                  cls: (p.className || '').toString().slice(0, 34), w: Math.round(p.getBoundingClientRect().width)});
      }
    }
  }
  return JSON.stringify(out);
}"""

for (w, h, mob) in DEV:
    page = 'mobile.html' if mob else 'desktop.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1800)
        total = 0
        for v in VIEWS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(JS))
            if d:
                print('#### %d %s — %d' % (w, v, len(d)))
                for x in d[:8]:
                    print('   ', json.dumps(x, ensure_ascii=False)[:200])
                total += len(d)
        print('#### TOTAL %d = %d' % (w, total))
        br.close()
