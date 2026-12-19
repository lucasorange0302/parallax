#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.180 → v3.181 — 「칸은 고르게, 표시는 한 번만」

  19시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는
  **줄바꿈 목록의 칸 폭**과 **한 줄에 같은 표시가 두 번 찍히던 자리**를 실측으로 골라 고쳤습니다.

    ① 학습관 탭 네 칸 — 390 폭 [236·262·226·223] 네 줄(끝이 32~39px 어긋남) → 같은 폭 362
                       768·1024 2×2 · 1280 한 줄 네 칸 233
    ② 실험실 탭 네 칸 — 390 3+1(합 406 > 362) → 2×2 같은 폭 179
    ③ 용어사전 89행 — 한 줄에 「＋」 두 번 → 왼쪽 하나 · 첫 줄 기준선(baseline)
                       두 줄로 접히던 행 390 11 → 6 · 320 50 → 38 · 768 20 → 10
    ④ 학습관 활성 탭 — 허브 탭과 같은 깊이(inset 하이라이트 + 은은한 빛)

  A 판·소스 계약   B 390 실측   C 폭별(360·402·768·1024·1280)   D 활성 탭 깊이   E 전수

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3181.py
  실서버: python3 tools/test_v3181.py https://parallax-kr.vercel.app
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

TABS = r"""() => {
  const el = document.querySelector('.learn-tabs');
  if (!el) return 'null';
  const ks = [...el.children].filter(k => k.getBoundingClientRect().width > 4);
  const rs = ks.map(k => k.getBoundingClientRect());
  const tops = [...new Set(rs.map(r => Math.round(r.top)))];
  const lines = ks.map(k => {
    const b = k.querySelector('b');
    const rg = document.createRange(); rg.selectNodeContents(b);
    return rg.getClientRects().length;
  });
  return JSON.stringify({n: ks.length, rows: tops.length,
    ws: rs.map(r => Math.round(r.width)), rights: rs.map(r => Math.round(r.right)),
    cw: Math.round(el.getBoundingClientRect().width),
    display: getComputedStyle(el).display, titleLines: lines});
}"""

LABTABS = r"""() => {
  const el = document.querySelector('.lab-tabs');
  if (!el) return 'null';
  const ks = [...el.children].filter(k => k.getBoundingClientRect().width > 4);
  const rs = ks.map(k => k.getBoundingClientRect());
  const tops = [...new Set(rs.map(r => Math.round(r.top)))];
  return JSON.stringify({n: ks.length, rows: tops.length, ws: rs.map(r => Math.round(r.width)),
    cw: Math.round(el.getBoundingClientRect().width), display: getComputedStyle(el).display});
}"""

GLOSS = r"""() => {
  const items = [...document.querySelectorAll('#glossaryList .gloss-item')];
  if (!items.length) return 'null';
  const s = items[0].querySelector('summary');
  const hs = items.map(i => i.getBoundingClientRect().height);
  return JSON.stringify({n: items.length, two: hs.filter(h => h > 50).length,
    after: getComputedStyle(s, '::after').content, before: getComputedStyle(s, '::before').content,
    align: getComputedStyle(s).alignItems});
}"""


def J(x):
    return json.loads(x) if isinstance(x, str) else x


# ------------------------------------------------------------------ A 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = re.search(r"const APP_RELEASE = '(\d+)'", app)
    pat = re.search(r"const APP_PATCH = '(\d+)'", app)
    n, p = int(rel.group(1)), int(pat.group(1))
    label = 'PARALLAX v%d.%d' % (n // 10, (n % 10) * 10 + p)
    T.ok('A1 app.js 판 상수 → v3.181 이상', (n // 10, (n % 10) * 10 + p) >= (3, 181), label)
    T.ok('A2 sw.js 캐시 2026-12-17.5 이상',
         bool(re.search(r"var VERSION = '(2026-12-17\.(?:[5-9]|1\d)|2026-12-1[89]\.\d+|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 학습관 탭 4열 격자 규칙',
         bool(re.search(r'\.learn-tabs \{\s*display: grid;\s*grid-template-columns: repeat\(4, minmax\(0, 1fr\)\);', css)))
    T.ok('A4 1099 이하 2열 · 640 이하 1열',
         bool(re.search(r'@media \(max-width: 1099px\) \{\s*\.learn-tabs \{ grid-template-columns: repeat\(2, minmax\(0, 1fr\)\); \}', css))
         and bool(re.search(r'@media \(max-width: 640px\) \{\s*\.learn-tabs \{ grid-template-columns: minmax\(0, 1fr\)', css)))
    T.ok('A5 실험실 탭 520 이하 2열',
         bool(re.search(r'@media \(max-width: 520px\) \{\s*\.lab-tabs \{ display: grid; grid-template-columns: repeat\(2, minmax\(0, 1fr\)\);', css)))
    T.ok('A6 용어사전 — 뒤쪽 ＋ 제거 · 첫 줄 기준선',
         '.gloss-item summary { align-items: baseline; }' in css
         and '.gloss-item summary::after { content: none; }' in css)
    T.ok('A7 학습관 활성 탭 깊이(허브 탭과 같은 결)',
         bool(re.search(r'\.learn-tab\.is-active \{\s*box-shadow: 0 10px 22px -16px rgba\(255, 212, 121, \.95\)', css))
         and 'body.red .learn-tab.is-active {' in css)
    T.ok('A8 단일 파일판 인라인 CSS 에도 같은 규칙',
         'grid-template-columns: repeat(4, minmax(0, 1fr))' in single
         and '.gloss-item summary::after { content: none; }' in single)

    # 문구 계약 — 괄호 조사가 사라지고 받침 조사를 쓴다
    files = {f: (ROOT / f).read_text(encoding='utf-8') for f in
             ('app.js', 'favorites.js', 'live-fav.js', 'dev.js')}
    left = []
    # 문구 안에서 이름 뒤에 붙던 괄호 조사 — ' 은(는) ' · ' 을(를) ' 꼴만 봅니다.
    # (josa() 를 못 쓸 때의 예비값 ': \'을(를)\'' 은 남겨 둡니다)
    for f, src in files.items():
        for m in re.finditer(r"' [은을]\([는를]\) ", src):
            line = src[max(0, src.rfind('\n', 0, m.start()) + 1):src.find('\n', m.end())]
            left.append((f, line.strip()[:60]))
    T.ok('A9 「은(는)·을(를)」 괄호 조사가 사용자 문구에서 사라졌다', not left, left)
    T.ok('A10 app.js 가 josa 를 내보낸다', '    josa: josa,' in app)
    # v3.183 — 맨 위 회차는 새 판이 차지하므로, 이 판의 기록이 문서 어딘가에 남아 있는지만 봅니다.
    T.ok('A11 README 에 v3.181 회차 기록이 남아 있음',
         '## 2026-12-17 19시' in readme and '「v3.181」' in readme, readme[:60])
    T.ok('A12 공지에 3.181 이 실려 있음', '"v": "3.181"' in notices)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A13 %s 표기 v3.181' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.181|3\.18[2-9]|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 390 실측
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(600)
    d = J(pg.evaluate(TABS))
    T.ok('B0 390 콘솔 오류 0', not errs, errs[:2])
    T.ok('B1 학습관 탭 네 칸이 같은 폭(362)', d['n'] == 4 and max(d['ws']) - min(d['ws']) <= 1 and d['ws'][0] == 362, d)
    T.ok('B2 390 은 한 줄에 하나(4줄)', d['rows'] == 4, d['rows'])
    T.ok('B3 네 칸 제목이 모두 한 줄', all(x == 1 for x in d['titleLines']), d['titleLines'])
    T.ok('B4 네 칸 오른쪽 끝이 같다', len(set(d['rights'])) == 1, d['rights'])
    pg.evaluate("location.hash = '#lab'")
    pg.wait_for_timeout(700)
    L = J(pg.evaluate(LABTABS))
    T.ok('B5 실험실 탭 2×2 같은 폭(179)', L['n'] == 4 and L['rows'] == 2
         and max(L['ws']) - min(L['ws']) <= 1 and abs(L['ws'][0] - 179) <= 2, L)
    pg.evaluate("location.hash = '#glossary'")
    pg.wait_for_timeout(800)
    G = J(pg.evaluate(GLOSS))
    T.ok('B6 용어사전 89행 — 표시는 왼쪽 하나(::after none · ::before ＋)',
         G['n'] == 89 and G['after'] == 'none' and G['before'] == '"＋"', G)
    T.ok('B7 용어사전 첫 줄 기준선 정렬', G['align'] == 'baseline', G['align'])
    T.ok('B8 390 두 줄로 접히는 행 6 이하(수정 전 11)', G['two'] <= 6, G['two'])
    over = J(pg.evaluate("() => JSON.stringify(Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth))"))
    T.ok('B9 390 가로 넘침 0', over == 0, over)
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    want_rows = {360: 4, 390: 4, 402: 4, 768: 2, 1024: 2, 1280: 1}
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#learn', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(600)
        d = J(pg.evaluate(TABS))
        over = J(pg.evaluate("() => JSON.stringify(Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth))"))
        T.ok('C%d 콘솔 오류 0' % w, not errs, errs[:2])
        T.ok('C%d 학습관 네 칸 같은 폭' % w, d['n'] == 4 and max(d['ws']) - min(d['ws']) <= 1, d['ws'])
        T.ok('C%d %d줄 배치' % (w, want_rows[w]), d['rows'] == want_rows[w], (d['rows'], d['ws'][0]))
        T.ok('C%d 가로 넘침 0' % w, over == 0, over)
        if w >= 1100:
            T.ok('C%d 네 칸 제목이 한 줄' % w, all(x == 1 for x in d['titleLines']), d['titleLines'])
        ctx.close()
    # 용어사전은 768 에서도 두 줄 행이 줄었는지
    ctx, pg, errs = T.open_page(br, BASE or '', 'desktop.html', '#glossary', viewport=(768, 1024), mobile=False)
    pg.wait_for_timeout(800)
    G = J(pg.evaluate(GLOSS))
    T.ok('C768 용어사전 두 줄 행 10 이하(수정 전 20)', G['two'] <= 10, G['two'])
    ctx.close()


# ------------------------------------------------------------------ D 활성 탭 깊이
def part_d(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(500)
    d = J(pg.evaluate("""() => {
      const on = document.querySelector('.learn-tab.is-active');
      const off = [...document.querySelectorAll('.learn-tab:not(.is-active)')][0];
      return JSON.stringify({on: getComputedStyle(on).boxShadow, off: getComputedStyle(off).boxShadow,
                             hub: getComputedStyle(document.querySelector('.hub-tab.is-active')).boxShadow});
    }"""))
    T.ok('D1 활성 탭에 깊이(inset + 은은한 빛)', 'inset' in d['on'] and d['on'] != 'none', d['on'][:60])
    T.ok('D2 비활성 탭에는 그림자 없음', d['off'] == 'none', d['off'])
    T.ok('D3 허브 탭과 같은 결(inset 포함)', 'inset' in d['hub'], d['hub'][:60])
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
            d = J(pg.evaluate("""() => {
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
