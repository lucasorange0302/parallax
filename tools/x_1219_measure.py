#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.182 — 손끝 목표 실측표: (선택자 · 개수 · 높이).  before: 실서버(v3.181) / after: 로컬."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
BASE = T.VERCEL if MODE == 'before' else None

TARGETS = [
    ('#live .live-chip', 'live', 'HUD 상태 칩'),
    ('#live .live-deep-chip', 'live', '딥스카이 칩'),
    ('#live .lc-name', 'live', '시야 중앙 천체 이름'),
    ('#live .live-zbtn', 'live', '확대·찾기 버튼'),
    ('#today .hour-obj', 'today', '시간대 계획 천체'),
    ('#today .krmap-jump', 'today', '관측 지수 지도 버튼'),
    ('#catalog .aim-btn', 'catalog', '라이브뷰에서 찾기'),
    ('#records .rec-chip', 'records', '기록관 필터 칩'),
    ('#notices .nt-chip', 'notices', '공지 필터 칩'),
    ('#plan .lf-tick', 'plan', '별점 눈금'),
    ('#learn .lu-fonts button', 'learn', '글자 크기 버튼'),
    ('#records .rec-qa summary', 'records', '기록관 Q&A 펼침'),
]

PROBE = r"""() => {
  const res = {};
  document.querySelectorAll('__SEL__').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    (res.h = res.h || []).push(Math.round(r.height));
  });
  return JSON.stringify(res.h || []);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        cache = {}
        rows = []
        for (sel, view, label) in TARGETS:
            if view not in cache:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + view, viewport=(390, 844), mobile=True)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(800)
                cache[view] = (ctx, pg)
            ctx, pg = cache[view]
            hs = json.loads(pg.evaluate(PROBE.replace('__SEL__', sel)))
            rows.append((label, sel, len(hs), sorted(set(hs))))
        for ctx, _ in cache.values():
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    print(MODE)
    for r in rows:
        print('  %-16s %-28s n=%-3d height=%s' % (r[0], r[1].split(' ', 1)[-1], r[2], r[3]))
    return rows


if __name__ == '__main__':
    main()
