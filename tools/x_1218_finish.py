#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 카드/버튼 마감(모서리 반지름·안여백·테두리) 분포."""
import json
import pathlib
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const out = [];
  document.querySelectorAll('section[data-view] *').forEach(el => {
    if (el.closest('[hidden]')) return;
    const sec = el.closest('section[data-view]');
    if (!sec || sec.hidden) return;
    const r = el.getBoundingClientRect();
    if (r.width < 90 || r.height < 30 || r.width > 1000) return;
    const cs = getComputedStyle(el);
    const rad = parseFloat(cs.borderTopLeftRadius) || 0;
    if (rad < 6) return;
    const bg = cs.backgroundColor;
    const hasBg = bg !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none';
    if (!hasBg) return;
    out.push({c: (el.className || el.tagName).toString().split(' ').slice(0, 2).join('.').slice(0, 40),
              rad: Math.round(rad), pad: (cs.paddingTop + '/' + cs.paddingLeft), bd: cs.borderTopWidth});
  });
  return JSON.stringify(out);
}"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            bag = Counter()
            for st in STATES:
                pg.evaluate("location.hash = '#%s'" % st)
                pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
                for d in json.loads(pg.evaluate(PROBE)):
                    bag[(d['rad'], d['pad'], d['bd'])] += 1
                    bag[('cls', d['c'], d['rad'])] += 0
            print('== %d 반지름/안여백/테두리 분포' % w)
            for (k, n) in bag.most_common(40):
                if k[0] == 'cls':
                    continue
                print('   radius %-4s pad %-10s border %-5s ×%d' % (k[0], k[1], k[2], n))
            ctx.close()
        br.close()


if __name__ == '__main__':
    main()
