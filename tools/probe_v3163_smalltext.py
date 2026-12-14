#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 — 11px 미만 글자를 클래스별로 모읍니다(전 화면)."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
STATES = (sys.argv[3].split(',') if len(sys.argv) > 3 else
          ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
           'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
           'lab', 'manual', 'mypage'])

PROBE = r"""() => {
  const out = [];
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (!view) return out;
  view.querySelectorAll('*').forEach(el => {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const r = el.getBoundingClientRect();
    if (r.width < 2) return;
    const fs = Math.round(parseFloat(cs.fontSize) * 100) / 100;
    if (fs >= 11) return;
    out.push({cls: (el.className || '').toString(), fs: fs, w: cs.fontWeight, t: txt.slice(0, 26)});
  });
  return out;
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        agg = collections.Counter()
        sizes = collections.defaultdict(collections.Counter)
        samples = collections.defaultdict(list)
        per = {}
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1400 if v in ('live', 'skymap', 'sites', 'spacearchive') else 700)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(200)
            d = pg.evaluate(PROBE)
            per[v] = len(d)
            for it in d:
                k = it['cls'] or '(none)'
                agg[k] += 1
                sizes[k][it['fs']] += 1
                if len(samples[k]) < 3:
                    samples[k].append(it['t'])
        print('per-state', json.dumps(per, ensure_ascii=False))
        print('total', sum(agg.values()), 'classes', len(agg))
        for k, n in agg.most_common(60):
            print(n, '|', k[:60], '|', dict(sizes[k]), '|', ' / '.join(samples[k])[:90])
        if errs:
            print('ERR', errs[:2])
        br.close()
finally:
    if srv:
        srv.shutdown()
