#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 잔여 빛 — 글자·바탕·그라디언트·그림자·SVG 채움/선까지."""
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
  const cols = s => (s || '').match(/rgba?\([\d.]+,\s*[\d.]+,\s*[\d.]+(?:,\s*[\d.]+)?\)/g) || [];
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const bad = c => {
    if (!c) return null;
    const mx = Math.max(c.r, c.g, c.b), mn = Math.min(c.r, c.g, c.b);
    if (mx < 40) return null;
    if ((mx - mn) / mx < 0.32) return null;
    if (c.b > c.r + 14) return 'blue';
    if (c.g > c.r + 14 && c.g >= c.b) return 'green';
    return null;
  };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (!e.getClientRects().length) return;
    const cs0 = getComputedStyle(e);
    if (cs0.visibility === 'hidden' || cs0.display === 'none' || cs0.opacity === '0') return;
    const tag = e.tagName.toUpperCase();
    if (tag === 'IMG' || tag === 'CANVAS' || tag === 'VIDEO') return;
    const cs = getComputedStyle(e);
    const t = (e.innerText || '').trim().slice(0, 20);
    const cls = (e.className || tag).toString().slice(0, 34);
    const push = (k, v) => {
      const kind = bad(parse(v));
      if (kind) out.push({k, kind, v, c: cls, t});
    };
    push('color', cs.color);
    if (parse(cs.backgroundColor) && parse(cs.backgroundColor).a >= 0.12) push('bg', cs.backgroundColor);
    push('bd', cs.borderTopColor);
    push('bdL', cs.borderLeftColor);
    push('fill', cs.fill);
    push('stroke', cs.stroke);
    cols(cs.backgroundImage).forEach(v => push('bgimg', v));
    cols(cs.boxShadow).forEach(v => push('shadow', v));
  }));
  return JSON.stringify(out.slice(0, 500));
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
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                for r in json.loads(pg.evaluate(JS)):
                    key = (r['k'], r['kind'], r['v'], r['c'])
                    agg[key] += 1
                    if r['t']:
                        seen[key].add(r['t'])
            errs.clear()
            ctx.close()
        br.close()
    print('잔여 %d종' % len(agg))
    for (k, kind, v, c), n in agg.most_common(50):
        print('  %-6s %-5s %-30s %-34s x%-3d %s' % (k, kind, v, c, n, sorted(seen[(k, kind, v, c)])[:3]))


main()
