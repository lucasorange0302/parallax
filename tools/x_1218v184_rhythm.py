#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 20화면의 카드 여백·사이 간격·제목 타이포를 수치로 모읍니다.

  사용: python3 tools/x_1218v184_rhythm.py [base] [width]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
W = int(sys.argv[2] if len(sys.argv) > 2 else 390)

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return JSON.stringify({err: 'no section'});
  const de = document.documentElement;
  const cs = getComputedStyle(sec);
  const secBox = sec.getBoundingClientRect();

  // 화면 안의 '판' 후보 — 테두리/배경을 가진 블록
  const panels = [...sec.querySelectorAll('*')].filter(el => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (r.width < 120 || r.height < 40) return false;
    const bw = parseFloat(s.borderTopWidth) + parseFloat(s.borderBottomWidth);
    const bg = s.backgroundColor;
    const isPanel = bw >= 1 && bg !== 'rgba(0, 0, 0, 0)';
    return isPanel && el.children.length >= 1;
  }).slice(0, 40).map(el => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return {cls: (el.className || el.tagName).toString().slice(0, 40),
      x: Math.round(r.x), w: Math.round(r.width), h: Math.round(r.height),
      pad: [s.paddingTop, s.paddingRight, s.paddingBottom, s.paddingLeft].join(' '),
      rad: s.borderRadius, gap: s.rowGap + '/' + s.columnGap};
  });

  // 같은 부모 안 형제 블록 사이의 세로 간격
  const gaps = [];
  [...sec.querySelectorAll('*')].forEach(p => {
    const ch = [...p.children].filter(c => {
      const r = c.getBoundingClientRect();
      return r.width > 100 && r.height > 24 && getComputedStyle(c).position !== 'absolute';
    });
    for (let i = 1; i < ch.length; i++) {
      const a = ch[i - 1].getBoundingClientRect(), b = ch[i].getBoundingClientRect();
      const g = Math.round(b.top - a.bottom);
      if (g >= 0 && g < 80) gaps.push({g, p: (p.className || p.tagName).toString().slice(0, 28)});
    }
  });

  // 제목·본문 타이포
  const typo = {};
  [['h1', sec.querySelector('h1')], ['eyebrow', sec.querySelector('.eyebrow, .page-kicker, .hero-kicker')],
   ['h2', sec.querySelector('h2')], ['lead', sec.querySelector('.lead, .page-lead, .hero-sub')]].forEach(([k, el]) => {
    if (!el) { typo[k] = null; return; }
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    typo[k] = {fs: s.fontSize, lh: s.lineHeight, w: s.fontWeight, ls: s.letterSpacing, c: s.color,
      mt: s.marginTop, mb: s.marginBottom, y: Math.round(r.y), h: Math.round(r.height),
      t: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40)};
  });

  return JSON.stringify({sec: {cls: (sec.className || '').toString().slice(0, 40), pad: cs.padding,
    x: Math.round(secBox.x), w: Math.round(secBox.width), over: Math.max(0, de.scrollWidth - de.clientWidth)},
    panels, gaps, typo});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    mob = W <= 560
    page = 'mobile.html' if mob else 'desktop.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(W, 900 if mob else 900), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            d = json.loads(pg.evaluate(PROBE))
            print('\n=== %s (%d)' % (st, W))
            print(' sec', d['sec'])
            print(' typo', json.dumps(d['typo'], ensure_ascii=False))
            for p in d['panels'][:8]:
                print('  panel', json.dumps(p, ensure_ascii=False))
            from collections import Counter
            c = Counter(g['g'] for g in d['gaps'])
            print(' gaps', c.most_common(8))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
