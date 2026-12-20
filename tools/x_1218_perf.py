#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 화면 전환 비용(탭 → 첫 페인트) 실측."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

JS = r"""async (v) => {
  const t0 = performance.now();
  let long = 0;
  const po = new PerformanceObserver(l => { l.getEntries().forEach(e => { long += e.duration; }); });
  try { po.observe({entryTypes: ['longtask']}); } catch (e) {}
  location.hash = '#' + v;
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const t1 = performance.now();
  await new Promise(r => setTimeout(r, 350));
  po.disconnect();
  const sec = document.querySelector('section[data-view]:not([hidden])');
  return JSON.stringify({paint: Math.round(t1 - t0), long: Math.round(long),
    nodes: sec ? sec.querySelectorAll('*').length : 0,
    text: sec ? sec.innerText.length : 0});
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(2000)
        print('#### %d' % w)
        for v in VIEWS:
            d = json.loads(pg.evaluate(JS, v))
            print('  %-12s paint %4dms  long %4dms  nodes %6d  text %6d' % (v, d['paint'], d['long'], d['nodes'], d['text']))
        ctx.close()
    br.close()
