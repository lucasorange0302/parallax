#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""카드 여백·모서리·테두리 값 분포 — 같은 카드인데 값이 다른 곳을 찾습니다."""
import sys, json, collections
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
    const r = el.getBoundingClientRect();
    if (r.width < 120 || r.height < 40) return;
    const s = getComputedStyle(el);
    const bg = s.backgroundColor, bi = s.backgroundImage;
    const isCard = (bg && bg !== 'rgba(0, 0, 0, 0)') || (bi && bi !== 'none') || parseFloat(s.borderTopWidth) > 0;
    if (!isCard) return;
    if (/^(IMG|CANVAS|SVG|PATH)$/.test(el.tagName)) return;
    out.push({cls: (el.className || el.tagName).toString().split(' ').slice(0, 2).join('.').slice(0, 40),
      pad: [s.paddingTop, s.paddingRight, s.paddingBottom, s.paddingLeft].join(' '),
      rad: [s.borderTopLeftRadius, s.borderTopRightRadius, s.borderBottomRightRadius, s.borderBottomLeftRadius].join(' '),
      bw: s.borderTopWidth, w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out.slice(0, 120));
}"""

res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1000)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            res['%d/%s' % (w, st)] = json.loads(pg.evaluate(JS))
        ctx.close()
    br.close()

pads = collections.Counter(); rads = collections.Counter()
for k, v in res.items():
    for r in v:
        pads[(r['cls'], r['pad'])] += 1
        rads[(r['cls'], r['rad'])] += 1
print('=== 같은 클래스인데 여백이 여러 가지 ===')
bycls = collections.defaultdict(set)
for (cls, pad), n in pads.items():
    bycls[cls].add(pad)
for cls, s in sorted(bycls.items(), key=lambda x: -len(x[1])):
    if len(s) > 1:
        print('%-42s %s' % (cls, ' | '.join(sorted(s))))
print('\n=== 모서리 값 분포 ===')
c = collections.Counter()
for (cls, rad), n in rads.items():
    c[rad] += n
for rad, n in c.most_common(12):
    print('%3d  %s' % (n, rad))
