#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.171 탐색 — 화면별 구성·겹침·긴 문구 훑기(고치지 않음)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3171_explore')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

DUMP = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const head = [];
  sec.querySelectorAll('h1,h2,h3,h4').forEach(h => { const t=(h.textContent||'').replace(/\s+/g,' ').trim(); if (t) head.push(t.slice(0,70)); });
  const btns = [];
  sec.querySelectorAll('button, a.btn, [role=button]').forEach(b => {
    if (b.offsetParent === null) return;
    const t = (b.textContent||'').replace(/\s+/g,' ').trim(); if (t) btns.push(t.slice(0,40));
  });
  // 긴 안내문: 40자 이상 p/li
  const longs = [];
  sec.querySelectorAll('p,li,.note,.hint,.sub,.desc').forEach(p => {
    if (p.offsetParent === null) return;
    const t = (p.textContent||'').replace(/\s+/g,' ').trim();
    if (t.length >= 60 && p.children.length === 0) longs.push(t.length + ':' + t.slice(0,150));
  });
  return JSON.stringify({heads: head, btns: btns, longs: longs.slice(0,8)});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(900 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1800)
                    d = json.loads(pg.evaluate(DUMP))
                    print('=== %dx%d #%s' % (w, h, v))
                    print('  H:', ' | '.join(d['heads'][:8]))
                    print('  B:', ' / '.join(d['btns'][:14]))
                    for l in d['longs']:
                        print('  L:', l)
                    pg.screenshot(path=str(OUT / ('%d_%s.png' % (w, v))), full_page=False)
                print('console errors:', errs)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
