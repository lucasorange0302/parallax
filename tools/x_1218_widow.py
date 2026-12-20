#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 마지막 줄에 낱말 하나만 남는 자리(고아 줄) 실측."""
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
  const out = [];
  const els = [...SEC.querySelectorAll('*')].filter(el => {
    if (el.children.length) return false;
    const t = (el.textContent || '').trim();
    if (t.length < 8) return false;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return false;
    if (cs.whiteSpace === 'nowrap' || cs.whiteSpace === 'pre') return false;
    return true;
  });
  els.forEach(el => {
    const node = el.firstChild;
    if (!node || node.nodeType !== 3) return;
    const txt = node.nodeValue || '';
    if (txt.trim().length < 8) return;
    const r = document.createRange();
    r.selectNodeContents(node);
    const rects = [...r.getClientRects()].filter(x => x.width > 1 && x.height > 1);
    if (rects.length < 2) return;
    const box = el.getBoundingClientRect();
    const last = rects[rects.length - 1];
    const pct = Math.round(last.width / Math.max(1, box.width) * 100);
    // 마지막 줄의 글자 수 추정 — 줄 높이를 기준으로 마지막 줄에 든 글자
    const lines = rects.length;
    const per = Math.ceil(txt.length / lines);
    const lastText = txt.slice(txt.length - Math.max(1, Math.round(txt.length * last.width / (rects.reduce((a, x) => a + x.width, 0) || 1)))).trim();
    if (pct <= 26 && last.width <= 110) {
      out.push({pct, w: Math.round(box.width), last: last.width.toFixed(0), t: txt.slice(0, 46).replace(/\s+/g, ' '),
                cls: (el.className || '').toString().slice(0, 30), lines});
    }
  });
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
                for x in d[:6]:
                    print('   ', json.dumps(x, ensure_ascii=False)[:210])
                total += len(d)
        print('#### TOTAL %d = %d' % (w, total))
        br.close()
