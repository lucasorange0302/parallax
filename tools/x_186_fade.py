#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""가로 스크롤 줄 전수 — 넘치는데 끝 페이드(mask)가 없는 줄을 찾습니다."""
import sys, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '[]';
  const out = [];
  sec.querySelectorAll('*').forEach(el => {
    const de = el.scrollWidth - el.clientWidth;
    if (de < 3) return;
    const s = getComputedStyle(el);
    if (!/auto|scroll|hidden/.test(s.overflowX)) return;
    const r = el.getBoundingClientRect();
    if (r.width < 60 || r.height < 12) return;
    out.push({cls: (el.className || el.tagName).toString().slice(0, 50), de,
      mask: (s.maskImage || s.webkitMaskImage || 'none').slice(0, 40),
      w: Math.round(r.width), n: el.children.length});
  });
  return JSON.stringify(out.slice(0, 14));
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1200)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700)
            rows = json.loads(pg.evaluate(JS))
            nofade = [r for r in rows if r['mask'] == 'none']
            if nofade:
                print('\n[%d %s] 스크롤 %d 줄, 페이드 없음 %d' % (w, st, len(rows), len(nofade)))
                for r in nofade:
                    print('   %-46s over=%3d w=%3d n=%2d' % (r['cls'], r['de'], r['w'], r['n']))
        ctx.close()
    br.close()
