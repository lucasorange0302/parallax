#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""작은 글자 대비(WCAG AA) — 일반/레드라이트, 390·1280."""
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
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const ratio = (a, b) => { const l1 = lum(a), l2 = lum(b); return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05); };
  const mix = (fg, bg) => ({r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a),
                            b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1});
  const bgOf = el => {
    let n = el, cur = {r: 0, g: 0, b: 0, a: 1};
    const stack = [];
    while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.02) stack.push(c);
      if (c && c.a >= 0.99) break;
      n = n.parentElement;
    }
    stack.reverse();
    let base = {r: 6, g: 8, b: 14, a: 1};          /* body 바탕 */
    stack.forEach(c => { base = mix(c, base); });
    return base;
  };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t || t.length > 90) return;
    const rect = e.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.opacity === '0') return;
    const fs = parseFloat(cs.fontSize);
    const fw = +cs.fontWeight || 400;
    const col = parse(cs.color);
    if (!col) return;
    const bg = bgOf(e);
    const fgc = col.a < 1 ? mix(col, bg) : col;
    const cr = ratio(fgc, bg);
    const large = fs >= 18.66 || (fs >= 14 && fw >= 700);
    const need = large ? 3 : 4.5;
    if (cr < need - 0.02)
      out.push({c: (e.className || e.tagName).toString().slice(0, 40), t: t.slice(0, 28), fs: +fs.toFixed(1),
                cr: +cr.toFixed(2), need});
  }));
  return JSON.stringify(out.slice(0, 300));
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for red in ['0', '1']:
            for w, h, mob in [(390, 844, True), (1280, 800, False)]:
                agg = collections.Counter()
                sample = {}
                ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                            viewport=(w, h), mobile=mob,
                                            init_extra=("try{localStorage.setItem('ob.red','%s');}catch(e){}" % red))
                pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
                for st in STATES:
                    pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                    pg.wait_for_timeout(700)
                    for r in json.loads(pg.evaluate(JS)):
                        key = (r['c'], r['cr'], r['fs'])
                        agg[key] += 1
                        sample.setdefault(key, (st, r['t']))
                print('== red=%s %dx%d — AA 미달 %d종' % (red, w, h, len(agg)))
                for (c, cr, fs), n in agg.most_common(14):
                    st, t = sample[(c, cr, fs)]
                    print('   %-40s %5.2f (%4.1fpx) x%-3d %-12s %s' % (c, cr, fs, n, st, t))
                errs.clear()
                ctx.close()
        br.close()


main()
