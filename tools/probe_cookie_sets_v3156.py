#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 후보 비교 — 떠다니는 쿠키가 글자를 덮는 자리(문제)와 흐려지는 자리(대가)를
   후보 선택자 묶음마다 실측해 가장 나은 묶음을 고릅니다."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive',
          'notices', 'lab', 'manual', 'mypage']

BASE_SEL = ('h1, .section-head h2, .panel-head, .hero-sub, .section-sub, .eyebrow, .cat-panel-lead, .uc-note, [data-cf-avoid]')
SETS = {
    'now': BASE_SEL,
    'new': BASE_SEL + ', p, li, dd, dt, summary, label, figcaption, blockquote, td, th, .rec-lead, .rec-src, .rec-facts span, .rec-body, .glossary-item, .checklist, .news-lead',
    'v156': BASE_SEL + ', p, li, dd, dt, summary, label, figcaption, blockquote, td, th, .rec-lead, .rec-src, .rec-facts span, .rec-body, .glossary-item, .checklist, .news-lead, .lu-title, .lx-txt, .lx-go, .learn-level-note, .nc-title, .nc-sum, .nc-cat, .dd-title, .t-sub, .ms-meta, .ms-nick, .bd-ttl, .mn-desc, .mn-h, .op-legend-item',
}

PROBE = r"""(cand) => {
  const W = innerWidth, H = innerHeight, CW = 40, CH = 40;
  const panel = document.querySelector('section[data-view]:not([hidden])') || document.body;
  const walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT);
  const boxes = []; let n;
  while ((n = walker.nextNode())) {
    const s = (n.nodeValue || '').replace(/\s+/g, ' ').trim();
    if (s.length < 2) continue;
    const pe = n.parentElement; if (!pe) continue;
    const cs = getComputedStyle(pe);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
    if (pe.closest('[hidden], .cookie-float')) continue;
    const rng = document.createRange(); rng.selectNodeContents(n);
    for (const r of rng.getClientRects()) {
      if (r.width < 3 || r.height < 3) continue;
      if (r.right <= 0 || r.left >= W || r.bottom <= 0 || r.top >= H) continue;
      const candHit = pe.closest(cand);
      boxes.push({l: r.left, t: r.top, r: r.right, b: r.bottom, cand: !!candHit});
    }
  }
  let top = 8, bottom = H - CH - 8;
  const head = document.getElementById('siteHeader');
  if (head) { const hr = head.getBoundingClientRect(); if (hr.height && hr.top <= 2) top = Math.round(hr.height) + 8; }
  const tab = document.getElementById('tabBar');
  if (tab) { const tr = tab.getBoundingClientRect(); if (tr.height > 10 && tr.bottom >= H - 4) bottom = Math.round(tr.top) - CH - 8; }
  const full = CW * CH;
  let cells = 0, covered = 0, problem = 0;
  for (let y = top; y <= bottom; y += 10) {
    for (let x = 0; x <= W - CW; x += 10) {
      cells++;
      let a = 0, aCand = 0;
      for (const bx of boxes) {
        const ix = Math.min(x + CW, bx.r) - Math.max(x, bx.l);
        const iy = Math.min(y + CH, bx.b) - Math.max(y, bx.t);
        if (ix > 0 && iy > 0) { const ar = ix * iy; a += ar; if (bx.cand) aCand += ar; }
      }
      if (a > full * 0.12) { covered++; if (aCand <= full * 0.12) problem++; }
    }
  }
  return [cells, covered, problem];
}"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(390, 844, True)]:
            page = 'mobile.html' if w < 700 else 'desktop.html'
            srv, base = T.local_server()
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('%-12s %s' % ('화면', ' '.join('%-22s' % k for k in SETS)))
            for v in STATES:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(600 if v not in ('skymap', 'sites', 'spacearchive') else 1200)
                row = []
                for k, sel in SETS.items():
                    cells, cov, prob = pg.evaluate(PROBE, sel)
                    if not cells:
                        row.append('%-22s' % '-')
                        continue
                    row.append('%-22s' % ('덮음 %4.1f%% 문제 %4.1f%% 흐림 %4.1f%%'
                                          % (100.0 * cov / cells, 100.0 * prob / cells,
                                             100.0 * (cov - prob) / cells)))
                print('%-12s %s' % (v, ' '.join(row)))
            ctx.close()
            srv.shutdown()
        br.close()


if __name__ == '__main__':
    main()
