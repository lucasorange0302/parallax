#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""세로 여백 리듬 — 패널·카드 사이 실제 간격의 분포(390·1280)."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = ''
STATES = ['today', 'calendar', 'sites', 'records', 'news', 'learn', 'board', 'mysky', 'manual']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  vis.forEach(s => {
    const kids = [...s.children].filter(e => e.getBoundingClientRect().height > 4 && getComputedStyle(e).position !== 'fixed');
    for (let i = 1; i < kids.length; i++) {
      const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
      const g = Math.round(b.top - a.bottom);
      out.push({g, a: (kids[i-1].className || kids[i-1].tagName).toString().slice(0, 24),
                b: (kids[i].className || kids[i].tagName).toString().slice(0, 24)});
    }
    /* 패널 안쪽: 제목과 본문 사이 */
    s.querySelectorAll('.panel, .card, .hub-panel').forEach(p => {
      const ks = [...p.children].filter(e => e.getBoundingClientRect().height > 2);
      for (let i = 1; i < ks.length; i++) {
        const a = ks[i - 1].getBoundingClientRect(), b = ks[i].getBoundingClientRect();
        out.push({g: Math.round(b.top - a.bottom), a: (ks[i-1].className || ks[i-1].tagName).toString().slice(0, 20),
                  b: (ks[i].className || ks[i].tagName).toString().slice(0, 20), inner: 1});
      }
    });
  });
  return JSON.stringify(out);
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        _srv, BASE = T.local_server()
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            agg = collections.Counter()
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(800)
                for r in json.loads(pg.evaluate(JS)):
                    agg[r['g']] += 1
            print('== %dx%d 간격 분포(위→아래 순)' % (w, h))
            for g, n in sorted(agg.items()):
                print('   %4dpx  x%d' % (g, n))
            errs.clear()
            ctx.close()
        br.close()
        _srv.shutdown()


main()
