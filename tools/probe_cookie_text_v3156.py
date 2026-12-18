#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 진단 — 떠다니는 쿠키가 '지금 가리고 있는 글자'를 실측합니다.

  화면마다 읽을 글자(텍스트 노드)의 자리를 실제 글꼴 범위로 재고, 쿠키(40px)가
  움직일 수 있는 울타리 안의 격자 자리에서 그 글자를 얼마나 덮는지 셉니다.
    · covered  : 글자를 12% 이상 덮는 자리의 비율(쿠키가 흐려지지 않으면 가려 보이는 자리)
    · current  : 그중 지금 CF_TEXT_SEL 로 이미 비켜 가는 자리
    · added    : 후보 선택자(추가하면 비켜 갈 자리)
  실행: LD_LIBRARY_PATH=... python3 tools/probe_cookie_text_v3156.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan',
          'board', 'mysky', 'learn', 'guide', 'glossary', 'science',
          'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

PROBE = r"""(cand) => {
  const W = innerWidth, H = innerHeight, CW = 40, CH = 40;
  // 지금 보이는 화면 안의 글자 상자(텍스트 노드마다 실제 줄 상자)
  const panel = document.querySelector('section[data-view]:not([hidden])') || document.body;
  const walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT);
  const boxes = [];
  let n;
  while ((n = walker.nextNode())) {
    const s = (n.nodeValue || '').replace(/\s+/g, ' ').trim();
    if (s.length < 2) continue;
    const pe = n.parentElement;
    if (!pe) continue;
    const cs = getComputedStyle(pe);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
    if (pe.closest('[hidden], .cookie-float')) continue;
    const rng = document.createRange();
    rng.selectNodeContents(n);
    for (const r of rng.getClientRects()) {
      if (r.width < 3 || r.height < 3) continue;
      if (r.right <= 0 || r.left >= W || r.bottom <= 0 || r.top >= H) continue;
      // 글자 상자를 감싸는 '읽을 거리' 요소 — 지금 비켜 가는지, 후보에 드는지
      const cur = pe.closest('h1, .section-head h2, .panel-head, .hero-sub, .section-sub, .eyebrow, .cat-panel-lead, .uc-note, [data-cf-avoid]');
      const candHit = pe.closest(cand);
      boxes.push({l: r.left, t: r.top, r: r.right, b: r.bottom, cur: !!cur, cand: !!candHit});
    }
  }
  // 울타리(헤더 아래 ~ 탭바 위, 좌우 끝)
  let top = 8, bottom = H - CH - 8;
  const head = document.getElementById('siteHeader');
  if (head) { const hr = head.getBoundingClientRect(); if (hr.height && hr.top <= 2) top = Math.round(hr.height) + 8; }
  const tab = document.getElementById('tabBar');
  if (tab) { const tr = tab.getBoundingClientRect(); if (tr.height > 10 && tr.bottom >= H - 4) bottom = Math.round(tr.top) - CH - 8; }
  const full = CW * CH;
  let cells = 0, covered = 0, curN = 0, candN = 0, anyHit = 0;
  const worst = [];
  for (let y = top; y <= bottom; y += 10) {
    for (let x = 0; x <= W - CW; x += 10) {
      cells++;
      let a = 0, aCur = 0, aCand = 0, hitAny = 0;
      for (const bx of boxes) {
        const ix = Math.min(x + CW, bx.r) - Math.max(x, bx.l);
        const iy = Math.min(y + CH, bx.b) - Math.max(y, bx.t);
        if (ix > 0 && iy > 0) {
          const ar = ix * iy;
          a += ar; hitAny += ar;
          if (bx.cur) aCur += ar;
          if (bx.cand) aCand += ar;
        }
      }
      if (hitAny > 0) anyHit++;
      if (a > full * 0.12) { covered++; if (aCur <= full * 0.12) curN++; if (aCand <= full * 0.12) candN++; }
    }
  }
  return JSON.stringify({cells, anyHit, covered, uncoveredNow: curN, uncoveredAfter: candN,
    worst: boxes.length});
}"""

CAND = ('h1, .section-head h2, .panel-head, .hero-sub, .section-sub, .eyebrow, .cat-panel-lead, .uc-note, [data-cf-avoid], '
        '.rec-head, .rec-facts, .rec-doubt, .rec-see, .qa-q, .qa-a, .check-row, .checklist label, .log-item, .news-item-title')


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if w < 700 else 'desktop.html'
            ctx, pg, errs = T.open_page(br, T.local_server()[1], page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('[%dx%d]' % (w, h))
            for v in STATES:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1200)
                if v == 'live':
                    print('   %-12s (쿠키 숨김 화면)' % v)
                    continue
                r = json.loads(pg.evaluate(PROBE, CAND))
                if r['cells'] == 0:
                    print('   %-12s 셀 0' % v)
                    continue
                print('   %-12s 셀 %5d · 글자 덮는 자리 %5.1f%% (%d) · 지금 안 비킴 %5.1f%% (%d) · 후보 넣으면 안 비킴 %4.1f%% (%d)'
                      % (v, r['cells'], 100.0 * r['covered'] / r['cells'], r['covered'],
                         100.0 * r['uncoveredNow'] / r['cells'], r['uncoveredNow'],
                         100.0 * r['uncoveredAfter'] / r['cells'], r['uncoveredAfter']))
            print('   콘솔 오류', len(errs), errs[:2])
        br.close()


if __name__ == '__main__':
    main()
