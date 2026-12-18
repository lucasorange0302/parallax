#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 낮 12시 탐색 — 화면별 구성·문구·겹침 훑기(고치지 않음)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3173_explore')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

DUMP = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const vis = el => { const r = el.getBoundingClientRect(); return el.offsetParent !== null && r.width > 1 && r.height > 1; };
  const heads = [];
  sec.querySelectorAll('h1,h2,h3,h4').forEach(h => { if (!vis(h)) return; const t=(h.textContent||'').replace(/\s+/g,' ').trim(); if (t) heads.push(t.slice(0,80)); });
  const btns = [];
  sec.querySelectorAll('button, a.btn, [role=button]').forEach(b => {
    if (!vis(b)) return;
    const t = (b.textContent||'').replace(/\s+/g,' ').trim(); if (t) btns.push(t.slice(0,36));
  });
  const longs = [];
  sec.querySelectorAll('p,li,.note,.hint,.sub,.desc,small').forEach(p => {
    if (!vis(p)) return;
    const t = (p.textContent||'').replace(/\s+/g,' ').trim();
    if (t.length >= 55 && p.children.length === 0) longs.push(t.length + ':' + t.slice(0,160));
  });
  // 화면 밖으로 나간(가로 넘침) 요소, 작은 터치(높이 < 28) 버튼
  const small = [];
  sec.querySelectorAll('button, a.btn, [role=button]').forEach(b => {
    if (!vis(b)) return;
    const r = b.getBoundingClientRect();
    if (r.height < 26 && r.width > 1) small.push(((b.textContent||'').trim().slice(0,18)) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
  });
  return JSON.stringify({heads: heads, btns: btns, longs: longs.slice(0,10), small: small.slice(0,10),
    scrollH: sec.scrollHeight});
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
                    print('=== %dx%d #%s  (h=%d)' % (w, h, v, d['scrollH']))
                    print('  H:', ' | '.join(d['heads'][:8]))
                    print('  B:', ' / '.join(d['btns'][:16]))
                    if d['small']:
                        print('  S:', ' / '.join(d['small']))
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
