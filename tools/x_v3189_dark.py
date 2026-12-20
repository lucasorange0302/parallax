#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""print 미디어에서 어두운 바탕 상자 — 20화면 전수 목록(클래스별)."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const out = [];
  [...document.querySelectorAll('*')].forEach(e => {
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = e.getBoundingClientRect();
    if (r.width * r.height < 3000) return;
    const bg = parse(cs.backgroundColor);
    let dark = bg && bg[3] > 0.35 && lum(bg) < 0.28;
    if (!dark && cs.backgroundImage !== 'none') {
      const m = cs.backgroundImage.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/g) || [];
      if (m.some(c => { const p = parse(c); return p[3] > 0.3 && lum(p) < 0.28; })) dark = true;
    }
    if (dark) out.push({tag: e.tagName, c: (e.className || '').toString().slice(0, 40)});
  });
  return JSON.stringify(out);
}"""


def main():
    agg = collections.Counter()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1000)
        pg.emulate_media(media='print')
        pg.wait_for_timeout(300)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            for r in json.loads(pg.evaluate(JS)):
                agg[(r['tag'], r['c'])] += 1
        srv.shutdown()
        ctx.close()
        br.close()
    for (tag, c), n in agg.most_common(40):
        print('%-8s %-40s x%d' % (tag, c, n))


main()
