#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""이름 없는 아이콘 버튼 — 글자도 aria-label 도 title 도 없는 조작을 셉니다."""
import sys, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else ''
srv, base = (None, BASE) if BASE else T.local_server()
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '[]';
  const out = [];
  sec.querySelectorAll('button, [role="button"], a[href], summary').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < .05) return;
    const txt = (el.innerText || '').trim();
    const aria = (el.getAttribute('aria-label') || '').trim();
    const title = (el.getAttribute('title') || '').trim();
    const labelled = (el.getAttribute('aria-labelledby') || '').trim();
    const img = el.querySelector('img[alt]:not([alt=""])');
    if (txt || aria || title || labelled || img) return;
    out.push({cls: (el.className || el.tagName).toString().slice(0, 40), tag: el.tagName,
      txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 16),
      w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out.slice(0, 20));
}"""

tot = 0
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1200)
    for st in STATES:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(700)
        rows = json.loads(pg.evaluate(JS))
        if rows:
            print('[%s] %d' % (st, len(rows)))
            for r in rows[:8]:
                print('   ', r)
            tot += len(rows)
    ctx.close()
    br.close()
print('합계', tot)
if srv: srv.shutdown()
