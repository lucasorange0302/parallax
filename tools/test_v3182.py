#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.181 → v3.182 — 「밤에, 손끝으로」 — 작은 조작을 손가락 크기로

  21시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는
  **손가락이 닿는 면적**을 하나씩 재어 24px 미만이던 조작과, 화면마다 달랐던 같은 버튼의
  높이를 한 눈금으로 맞췄습니다.

    ① 라이브 하늘 HUD 상태 칩 25 → 30 · 딥스카이 칩 22 → 30 · 시야 중앙 이름 20 → 24
    ② 라이브 하늘 확대·찾기 버튼 36 → 40 (데스크톱) — 폰은 이미 44
    ③ 「🎯 라이브뷰에서 찾기」 28 → 32 · 「🌐 번역」 26 → 32 · 「자세히」 31 → 34
    ④ 기록관·공지 필터 칩 38 → 40 (다른 화면 칩과 같은 높이)
    ⑤ 별점 눈금 17 → 24 · 글자 크기 버튼 26 → 30 · Q&A 펼침 23 → 29 · 원리 펼침 20 → 26
    ⑥ 「🗺️ 전국 관측 지수 지도」 34 → 40 (나란한 「위경도 직접 입력」과 같은 높이)
    ⑦ 작은 알약 셋에 카드와 같은 누름 깊이(scale .97)

  A 판·소스 계약   B 390 실측   C 폭별(360·402·768·1024·1280)   D 누름 피드백   E 전수

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3182.py
  실서버: python3 tools/test_v3182.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (402, 874, True),
           (768, 1024, False), (1024, 768, False), (1280, 800, False)]

H = r"""(sel) => {
  const hs = [];
  document.querySelectorAll(sel).forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    hs.push([Math.round(r.height), Math.round(r.width)]);
  });
  return JSON.stringify(hs);
}"""


def hs(pg, sel):
    return json.loads(pg.evaluate(H, sel))


def heights(pg, sel):
    return sorted({h for h, w in hs(pg, sel)})


# ------------------------------------------------------------------ A 판·소스
def part_a():
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.182 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 182), label)
    T.ok('A2 sw.js 캐시 2026-12-17.6 이상',
         bool(re.search(r"var VERSION = '(2026-12-17\.(?:[6-9]|1\d)|2026-12-1[89]\.\d+|2026-12-2\d\.\d+|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 라이브 HUD 칩 min-height 30', 'align-items: center; min-height: 30px;' in css
         and re.search(r'\.live-chip \{[^}]*min-height: 30px', css, re.S) is not None)
    T.ok('A4 딥스카이 칩 min-height 30', re.search(r'\.live-deep-chip \{[^}]*min-height: 30px', css, re.S) is not None)
    T.ok('A5 시야 중앙 이름 min-height 30', re.search(r'\.lc-name \{[^}]*min-height: 30px', css, re.S) is not None)
    T.ok('A6 aim-btn min-height 32 · 표 안도 32',
         re.search(r'\.aim-btn \{[^}]*min-height: 32px', css, re.S) is not None
         and '#planetTable .aim-btn { min-height: 32px' in css)
    T.ok('A7 nc-tr 32 · nt-more 34', re.search(r'\.nc-tr \{[^}]*min-height: 32px', css, re.S) is not None
         and re.search(r'\.nt-more \{[^}]*min-height: 34px', css, re.S) is not None)
    T.ok('A8 칩 40 — rec-chip · rec-lucky · nt-chip(≤480)',
         re.search(r'\.rec-chip \{[^}]*min-height: 40px', css, re.S) is not None
         and re.search(r'\.rec-lucky \{[^}]*min-height: 40px', css, re.S) is not None
         and '.nt-chip { padding: 7px 12px; min-height: 40px;' in css)
    T.ok('A9 별점 눈금 32 · 글자 크기 버튼 30',
         re.search(r'\.lf-scale-ticks \{[^}]*height: 32px', css, re.S) is not None
         and re.search(r'\.lu-fonts button \{[^}]*min-height: 30px', css, re.S) is not None)
    T.ok('A10 Q&A 펼침 32 · 원리 펼침 32 (v3.200 — 29·26 → 32)',
         re.search(r'\.rec-qa summary \{[^}]*min-height: 32px', css, re.S) is not None
         and re.search(r'\.explain summary \{[^}]*min-height: 32px', css, re.S) is not None)
    T.ok('A11 지도 버튼 40 · 확대 버튼 40',
         re.search(r'\.krmap-jump \{[^}]*min-height: 40px', css, re.S) is not None
         and re.search(r'\.live-zbtn \{\s*width: 40px; height: 40px;', css) is not None)
    T.ok('A12 작은 알약 셋에 누름 깊이(scale .97)',
         '.aim-btn:active, .nc-tr:active, .nt-more:active { transform: scale(.97); }' in css)
    T.ok('A13 단일 파일판 인라인 CSS 에도 같은 규칙',
         'min-height: 30px' in single and '.aim-btn:active, .nc-tr:active, .nt-more:active { transform: scale(.97); }' in single
         and re.search(r'\.nc-tr \{[^}]*min-height: 32px', single, re.S) is not None)
    # v3.183 — 맨 위 회차는 새 판이 차지하므로, 이 판의 기록이 문서 어딘가에 남아 있는지만 봅니다.
    T.ok('A14 README 에 v3.182 회차 기록이 남아 있음',
         '## 2026-12-17 21시' in readme and '「v3.182」' in readme, readme[:48])
    T.ok('A15 공지에 3.182 가 실려 있음', '"v": "3.182"' in notices)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A16 %s 표기 v3.182' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.182|3\.18[3-9]|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 390 실측
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(900)
    T.ok('B0 390 콘솔 오류 0', not errs, errs[:2])
    T.ok('B1 라이브 HUD 상태 칩 30', heights(pg, '#live .live-chip') == [30], hs(pg, '#live .live-chip'))
    T.ok('B2 딥스카이 칩 30', heights(pg, '#live .live-deep-chip') == [30], hs(pg, '#live .live-deep-chip'))
    T.ok('B3 시야 중앙 천체 이름 30 (v3.199 — 24 → 30)', heights(pg, '#live .lc-name') == [30], hs(pg, '#live .lc-name'))
    off = json.loads(pg.evaluate("""() => {
      const de = document.documentElement;
      return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth)});
    }"""))
    T.ok('B4 라이브 390 가로 넘침 0', off['over'] == 0, off)

    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(700)
    T.ok('B5 시간대 계획 천체 30 (v3.199 — 24 → 30)', heights(pg, '#today .hour-obj') == [30], hs(pg, '#today .hour-obj'))
    T.ok('B6 관측 지수 지도 버튼 40', heights(pg, '#today .krmap-jump') == [40], hs(pg, '#today .krmap-jump'))

    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(800)
    A = hs(pg, '#catalog .aim-btn')
    T.ok('B7 「라이브뷰에서 찾기」 32 (도감 카드 전부)', heights(pg, '#catalog .aim-btn') == [32], A[:4])
    T.ok('B8 도감 「라이브뷰에서 찾기」 24개', len(A) == 24, len(A))

    pg.evaluate("location.hash = '#records'")
    pg.wait_for_timeout(800)
    T.ok('B9 기록관 필터 칩 40', heights(pg, '#records .rec-chip') == [40], hs(pg, '#records .rec-chip'))
    T.ok('B10 기록관 Q&A 펼침 32 (v3.200 — 29 → 32)', heights(pg, '#records .rec-qa summary') == [32], hs(pg, '#records .rec-qa summary'))

    pg.evaluate("location.hash = '#notices'")
    pg.wait_for_timeout(800)
    T.ok('B11 공지 필터 칩 40', heights(pg, '#notices .nt-chip') == [40], hs(pg, '#notices .nt-chip'))
    N = hs(pg, '#notices .nt-more')
    T.ok('B12 「자세히」 34 · 115개 이상', heights(pg, '#notices .nt-more') == [34] and len(N) >= 115, (len(N), heights(pg, '#notices .nt-more')))

    pg.evaluate("location.hash = '#news'")
    pg.wait_for_timeout(900)
    T.ok('B13 「🌐 번역」 32 (소식 카드 전부)', heights(pg, '#news .nc-tr') == [32], hs(pg, '#news .nc-tr')[:3])

    pg.evaluate("location.hash = '#plan'")
    pg.wait_for_timeout(800)
    T.ok('B14 별점 눈금 32 (10개 · v3.199 — 24 → 32)', heights(pg, '#plan .lf-tick') == [32] and len(hs(pg, '#plan .lf-tick')) == 10,
         hs(pg, '#plan .lf-tick'))

    pg.evaluate("location.hash = '#learn'")
    pg.wait_for_timeout(900)
    T.ok('B15 글자 크기 버튼 30', heights(pg, '#learn .lu-fonts button') == [30], hs(pg, '#learn .lu-fonts button'))

    pg.evaluate("location.hash = '#guide'")
    pg.wait_for_timeout(700)
    G = heights(pg, '#guide .explain summary')
    T.ok('B16 원리 펼침 줄 32 이상(두 줄이면 47 · v3.200 — 26 → 32)', G and min(G) >= 32, hs(pg, '#guide .explain summary'))
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#catalog', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(700)
        T.ok('C%d 콘솔 오류 0' % w, not errs, errs[:2])
        T.ok('C%d 「라이브뷰에서 찾기」 32' % w, heights(pg, '#catalog .aim-btn') == [32], hs(pg, '#catalog .aim-btn'))
        pg.evaluate("location.hash = '#live'")
        pg.wait_for_timeout(800)
        T.ok('C%d HUD 칩 30 · 딥스카이 30' % w,
             heights(pg, '#live .live-chip') == [30] and heights(pg, '#live .live-deep-chip') == [30],
             (hs(pg, '#live .live-chip'), hs(pg, '#live .live-deep-chip')))
        z = heights(pg, '#live .live-zbtn')
        T.ok('C%d 확대·찾기 버튼 %s' % (w, '44' if w <= 768 else '40'), z == ([44] if w <= 768 else [40]), z)
        over = json.loads(pg.evaluate("() => JSON.stringify(Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth))"))
        T.ok('C%d 가로 넘침 0' % w, over == 0, over)
        ctx.close()


# ------------------------------------------------------------------ D 누름 피드백
def part_d(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(900)
    b = pg.locator('#notices .nt-more').first
    b.scroll_into_view_if_needed()
    box = b.bounding_box()
    pg.mouse.move(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
    pg.mouse.down()
    pg.wait_for_timeout(200)
    tf = pg.evaluate("() => getComputedStyle(document.querySelector('#notices .nt-more')).transform")
    pg.mouse.up()
    T.ok('D1 「자세히」를 누르면 카드처럼 눌린다(scale .97)', tf.startswith('matrix(0.97'), tf)

    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(900)
    a = pg.locator('#catalog .aim-btn').first
    a.scroll_into_view_if_needed()
    pg.wait_for_timeout(200)
    box = a.bounding_box()
    pg.mouse.move(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
    pg.mouse.down()
    pg.wait_for_timeout(200)
    tf = pg.evaluate("() => getComputedStyle(document.querySelector('#catalog .aim-btn')).transform")
    pg.mouse.up()
    T.ok('D2 「라이브뷰에서 찾기」를 누르면 눌린다', tf.startswith('matrix(0.97'), tf)
    T.ok('D3 누름 전이는 0.12s (--ease-flow)',
         'transform .12s var(--ease-flow)' in (ROOT / 'styles.css').read_text(encoding='utf-8'))
    ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br):
    problems = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(430)
            d = json.loads(pg.evaluate("""() => {
              const de = document.documentElement;
              const broken = [];
              document.querySelectorAll('img').forEach(im => {
                const r = im.getBoundingClientRect();
                if (r.width < 2 || r.height < 2) return;
                if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 60));
              });
              return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), broken});
            }"""))
            if d['over'] > 0 or d['broken']:
                problems.append((w, st, d['over'], d['broken'][:1]))
        if errs:
            problems.append((w, 'console', 0, errs[:1]))
        ctx.close()
    T.ok('E1 20화면 × 5기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not problems, problems[:4])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    globals()['BASE'] = base
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br)
            part_c(br)
            part_d(br)
            part_e(br)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n=== %d/%d 통과%s' % (good, len(T.RES), ' (실서버 %s)' % BASE if REMOTE else ''))
    for r in T.RES:
        if not r['ok']:
            print(' FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:400])
    return 0 if good == len(T.RES) else 1


if __name__ == '__main__':
    sys.exit(main())
