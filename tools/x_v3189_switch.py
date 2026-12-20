#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면 전환 비용 — 탭을 누른 뒤 첫 그림까지 걸린 시간과 긴 작업(long task)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage', 'today']

SETUP = r"""() => {
  window.__lt = [];
  try {
    new PerformanceObserver(l => l.getEntries().forEach(e => window.__lt.push(Math.round(e.duration))))
      .observe({entryTypes: ['longtask']});
  } catch (e) {}
}"""

SWITCH = r"""async (s) => {
  window.__lt.length = 0;
  const t0 = performance.now();
  location.hash = '#' + s;
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const t1 = performance.now();
  return JSON.stringify({ms: Math.round(t1 - t0), long: window.__lt.slice(), max: Math.max(0, ...window.__lt)});
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.evaluate(SETUP)
        rows = []
        for st in STATES:
            d = json.loads(pg.evaluate(SWITCH, st))
            pg.wait_for_timeout(700)
            rows.append((st, d['ms'], d['long'], d['max']))
            print('%-13s %5d ms  long=%s' % (st, d['ms'], d['long']), flush=True)
        print('\n합계 %d ms · 300ms 넘는 화면 %d' % (sum(r[1] for r in rows), sum(1 for r in rows if r[1] > 300)))
        errs.clear()
        ctx.close()
        br.close()


main()
