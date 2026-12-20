#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 모드에 남은 푸른·초록 빛 찾기 — 계산된 색(글자·바탕·테두리) 전수."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const parse = s => {
    const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4]} : null;
  };
  const bad = c => {
    if (!c) return null;
    const mx = Math.max(c.r, c.g, c.b), mn = Math.min(c.r, c.g, c.b);
    if (mx < 40) return null;                       /* 너무 어두우면 눈에 띄지 않음 */
    const sat = (mx - mn) / mx;
    if (sat < 0.32) return null;
    if (c.b > c.r + 14) return 'blue';
    if (c.g > c.r + 14 && c.g >= c.b) return 'green';
    return null;
  };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (!e.offsetParent) return;
    if (/^(IMG|CANVAS|VIDEO|svg|SVG)$/.test(e.tagName)) return;
    const cs = getComputedStyle(e);
    const t = (e.innerText || '').trim().slice(0, 22);
    const items = [['color', cs.color, cs.opacity], ['bg', cs.backgroundColor, 1], ['bd', cs.borderTopColor, 1]];
    items.forEach(([k, v, op]) => {
      const c = parse(v);
      if (!c || (k === 'bg' && c.a < 0.12)) return;
      const kind = bad(c);
      if (kind) out.push({k, kind, v: v, c: (e.className || e.tagName).toString().slice(0, 34), t});
    });
  }));
  return JSON.stringify(out.slice(0, 400));
}"""


def main():
    agg = collections.Counter()
    seen = collections.defaultdict(set)
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob,
                                        init_extra="try{localStorage.setItem('ob.red','true');}catch(e){}")
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            print('red?', pg.evaluate("document.body.classList.contains('red')"))
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                rows = json.loads(pg.evaluate(JS))
                for r in rows:
                    key = (r['kind'], r['v'], r['c'])
                    agg[key] += 1
                    seen[key].add(st + '/' + str(w))
            errs.clear()
            ctx.close()
        br.close()
    print('푸른·초록 빛 %d종' % len(agg))
    for (kind, v, c), n in agg.most_common(40):
        print('  %-5s %-24s %-34s x%-3d %s' % (kind, v, c, n, sorted(seen[(kind, v, c)])[:4]))


main()
