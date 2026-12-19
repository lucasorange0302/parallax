#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.179 → v3.180 — 「한 번에 읽히는 첫 문단」

  17시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는 **소개 문단**을
  한 줄씩 재어 ① 같은 말을 두 번 하던 문장을 덜고 ② 줄이 마지막 낱말만 남기던 자리를 없앴습니다.

    ① ✂️ 소개 문단 18곳 — 390 1,590자 → 1,370자 · 60줄 → 51줄 · 1,456px → 1,235px
                       (1280 1,672 → 1,444자 · 47 → 39줄) · 숫자·조건·동작은 그대로
    ② 📐 text-wrap: balance(문단) · pretty(제목) — 외톨이 줄 14곳 → 0곳
    ③ 🗺️ 폰 지도 범례 4+1 → 3+2 (430px 이하에서만 3열)

  A 판·소스 계약   B 390 실측   C 폭별(360·402·768·1280)   D 범례   E 전수

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3180.py
  실서버: python3 tools/test_v3180.py https://parallax-kr.vercel.app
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

PROBE = r"""() => {
  function lineRows(el) {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const rows = []; let node;
    while ((node = walker.nextNode())) {
      const t = node.textContent; if (!t) continue;
      for (let i = 0; i < t.length; i++) {
        if (/\s/.test(t[i])) continue;
        const rg = document.createRange(); rg.setStart(node, i); rg.setEnd(node, i + 1);
        const r = rg.getBoundingClientRect(); if (r.width <= 0) continue;
        let row = rows.find(x => Math.abs(x.y - r.top) < 6);
        if (!row) { row = {y: r.top, l: r.left, rr: r.right, s: ''}; rows.push(row); }
        row.s += t[i]; row.l = Math.min(row.l, r.left); row.rr = Math.max(row.rr, r.right);
      }
    }
    rows.sort((a, b) => a.y - b.y);
    const w = el.getBoundingClientRect().width;
    const widths = rows.map(r => r.rr - r.l);
    return {n: rows.length, w: Math.round(w),
            ratio: rows.length ? Math.round(100 * widths[widths.length - 1] / Math.max(1, w)) : 100,
            lead: rows.map(r => r.s.slice(0, 2)), txt: rows.map(r => r.s).join(' ')};
  }
  const out = { leads: [], over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
                errs: 0 };
  document.querySelectorAll('.section-sub, .hero-sub, .cat-panel-lead').forEach(el => {
    if (el.closest('[hidden]')) return;
    const sec = el.closest('section[data-view]');
    if (sec && sec.hidden) return;
    if (el.getBoundingClientRect().width < 60) return;
    const L = lineRows(el); if (!L.n) return;
    L.view = sec ? sec.id : '';
    L.c = el.className;
    L.h = Math.round(el.getBoundingClientRect().height);
    L.chars = (el.textContent || '').trim().length;
    out.leads.push(L);
  });
  const lg = document.querySelector('.krmap-legend');
  if (lg && !lg.hidden) {
    const ks = [...lg.querySelectorAll('.krl-key')].map(e => Math.round(e.getBoundingClientRect().top));
    out.legend = { rows: new Set(ks).size, ys: ks, n: ks.length,
                   x: [...lg.querySelectorAll('.krl-key')].map(e => Math.round(e.getBoundingClientRect().left)) };
  }
  return JSON.stringify(out);
}"""


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def scan(br, width, height, mobile, page, hash_='#today'):
    ctx, pg, errs = T.open_page(br, BASE or BASE, page, hash_, viewport=(width, height), mobile=mobile,
                                url=None if BASE else None)
    return ctx, pg, errs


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
    T.ok('A1 app.js 판 상수 → v3.180 이상', (n // 10, (n % 10) * 10 + p) >= (3, 180), label)
    T.ok('A2 sw.js 캐시 2026-12-17.4 이상',
         bool(re.search(r"var VERSION = '(2026-12-17\.(?:[4-9]|1\d)|2026-12-1[89]\.\d+|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 문단 balance 규칙', '.section-sub, .hero-sub, .cat-panel-lead, .fv-txt span { text-wrap: balance; }' in css)
    T.ok('A4 제목 pretty 규칙', 'h1, h2, .section-head h2 { text-wrap: pretty; }' in css)
    T.ok('A5 폰 범례 3열 규칙(430px 이하)',
         bool(re.search(r'@media \(max-width: 430px\) \{\s*\.krmap-legend \{ display: grid; grid-template-columns: repeat\(3, max-content\)',
                        css)))
    T.ok('A6 단일 파일판에도 같은 규칙(인라인 CSS)', 'text-wrap: balance' in single and 'repeat(3, max-content)' in single)

    # 문구 계약 — 새 문장이 있고, 덜어낸 옛 문장이 없다
    new_bits = ['지역과 날짜만 고르면 달 위상, 어두운 시간, 촬영 설정을 계산합니다.',
                '34곳의 Bortle, 해발, 운영시간, 요금, 예약, 주차를 공식 안내로 정리했습니다.',
                '촬영지, 시각, 장비를 적으면 다음 사람에게 길잡이가 됩니다.',
                '암순응, 노출 법칙, 구경과 분해능, 스태킹, 시상, 달빛.',
                '로그인, 닉네임, 이메일을 관리하고']
    old_bits = ['화장실·계절 요령', '제일 큰 블랙홀, 제일 큰 별, 제일 밝은 별',
                '카드를 누르면 사진 · 상세 · 라이브뷰 찾기가 열립니다.',
                '각 항목은 접혀 있으니 필요한 것만 펼쳐 보세요.',
                '고른 지역은 이 기기에만 남습니다..']
    T.ok('A7 새 문장 5개가 index.html 에 있다', all(b in idx for b in new_bits),
         [b for b in new_bits if b not in idx])
    T.ok('A8 덜어낸 옛 문장이 없다', all(b not in idx for b in old_bits[:4]),
         [b for b in old_bits[:4] if b in idx])
    T.ok('A9 숫자·조건은 그대로 — 13만 5천 종 · Bortle 추정값 · KST · 이메일 로그인 후',
         '13만 5천 종(대표 52 · 내장 2,589 · 확장 성도 · HYG 별 11만 6천 · 별자리 88)' in idx
         and '<b>Bortle은 추정값</b>입니다.' in idx
         and '시각은 한국 표준시(KST)' in idx
         and '올리기는 이메일 로그인 후.' in idx)
    # v3.181 — 이 회차가 지나 README·공지의 맨 위는 다음 판이 됩니다. 고정을 풀고 「기록에 남아 있다」로.
    T.ok('A10 README 에 v3.180 회차가 남아 있다',
         re.search(r'## 2026-12-17 17시 야간 대규모 업데이트 \(44\.32\)', readme) and '「v3.180」' in readme,
         readme[:60])
    T.ok('A11 공지에 3.180 이 남아 있다', '"v": "3.180"' in notices)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A12 %s 표기 v3.180' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.180|3\.1[89]\d|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 390 실측
def collect(br, width, height, mobile, page='mobile.html'):
    ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(width, height), mobile=mobile)
    leads, legend, overs = [], None, []
    for st in STATES:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520)
        d = J(pg.evaluate(PROBE))
        overs.append(d['over'])
        for L in d['leads']:
            L['state'] = st
            leads.append(L)
        if st == 'sites':
            legend = d.get('legend')
    ctx.close()
    return leads, legend, overs, errs


def part_b(br):
    leads, legend, overs, errs = collect(br, 390, 844, True)
    T.ok('B0 390 콘솔 오류 0', not errs, errs[:2])
    T.ok('B1 소개 문단 18곳 이상 측정', len(leads) >= 18, len(leads))
    chars = sum(L['chars'] for L in leads)
    height = sum(L['h'] for L in leads)
    lines = sum(L['n'] for L in leads)
    T.ok('B2 390 글자 합 1,450 이하', chars <= 1450, chars)
    T.ok('B3 390 높이 합 1,300px 이하', height <= 1300, height)
    T.ok('B4 390 줄 합 54 이하', lines <= 54, lines)
    widows = ['%s %d줄 %d%%' % (L['state'], L['n'], L['ratio'])
              for L in leads if L['n'] >= 2 and L['ratio'] < 30]
    T.ok('B5 외톨이 줄 0곳', not widows, widows)
    dots = ['%s 「%s」' % (L['state'], L['lead'][i])
            for L in leads for i in range(1, len(L['lead'])) if L['lead'][i][:1] in '·・']
    T.ok('B6 「·」로 시작하는 줄 0곳', not dots, dots)
    longest = sorted(leads, key=lambda L: -L['n'])[:3]
    T.ok('B7 390 최장 문단 4줄 이하', longest[0]['n'] <= 4,
         [(L['state'], L['n'], L['txt'][:24]) for L in longest])

    def find(state, sub):
        key = sub.replace(' ', '')
        for L in leads:
            if L['state'] == state and key in L['txt'].replace(' ', ''):
                return L
        return None
    want = [('mysky', '내가 직접 찍은 사진', 3), ('records', '숫자만으로는', 3),
            ('board', '관측 후기', 3), ('news', '천문학 발견', 3),
            ('glossary', '천문학 용어 89개', 2), ('sites', '34곳의 Bortle', 2),
            ('lab', '별 점상 노출', 3)]
    bad = []
    for st, sub, n in want:
        L = find(st, sub)
        if not L or L['n'] > n:
            bad.append((st, L['n'] if L else None, n))
    T.ok('B8 화면별 줄 수 — 내가 찍은 하늘 3 · 우주 기록 3 · 게시판 3 · 소식 3 · 용어 2 · 명소 2 · 실험실 3',
         not bad, bad)
    T.ok('B9 390 가로 넘침 0', max(overs) == 0, overs)
    T.ok('B10 390 범례 2줄 3+2', legend and legend['rows'] == 2 and legend['n'] == 5
         and legend['ys'][0] == legend['ys'][2] and legend['ys'][3] == legend['ys'][4], legend)


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in [(360, 800, True), (402, 874, True), (768, 1024, False), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        leads, legend, overs, errs = collect(br, w, h, mob, page)
        T.ok('C%dx%d 콘솔 오류 0' % (w, h), not errs, errs[:2])
        widows = ['%s %d%%' % (L['state'], L['ratio']) for L in leads if L['n'] >= 2 and L['ratio'] < 30]
        T.ok('C%d 외톨이 줄 0곳' % w, not widows, widows)
        dots = ['%s 「%s」' % (L['state'], L['lead'][i])
                for L in leads for i in range(1, len(L['lead'])) if L['lead'][i][:1] in '·・']
        T.ok('C%d 「·」로 시작하는 줄 0곳' % w, not dots, dots)
        T.ok('C%d 가로 넘침 0' % w, max(overs) == 0, overs)
        if mob:
            T.ok('C%d 범례 3+2 (2줄)' % w, legend and legend['rows'] == 2, legend and legend['rows'])
        else:
            T.ok('C%d 범례 한 줄' % w, legend and legend['rows'] == 1, legend and legend['rows'])
        longest = max(leads, key=lambda L: L['n'])
        T.ok('C%d 최장 문단 %d줄' % (w, longest['n']), longest['n'] <= (5 if w <= 360 else 4),
             (longest['state'], longest['txt'][:22]))


# ------------------------------------------------------------------ D 범례 색·자리
def part_d(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    d = J(pg.evaluate("""() => {
      const ks = [...document.querySelectorAll('#krMapLegend .krl-key')];
      return JSON.stringify(ks.map(e => {
        const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
        return {t: e.textContent.trim(), x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width),
                c: cs.color, fs: cs.fontSize};
      }));
    }"""))
    T.ok('D1 범례 5항목', len(d) == 5, [k['t'] for k in d])
    T.ok('D2 첫 줄 셋(어려움·보통·양호)', [k['t'] for k in d[:3]] == ['~39 어려움', '40~59 보통', '60~79 양호'],
         [k['t'] for k in d[:3]])
    T.ok('D3 둘째 줄 둘(최상·정보 없음)', [k['t'] for k in d[3:]] == ['80+ 최상', '정보 없음'], [k['t'] for k in d[3:]])
    T.ok('D4 항목 폭이 칸을 넘지 않는다', all(k['w'] < 100 for k in d), [k['w'] for k in d])
    ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br):
    problems = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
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
