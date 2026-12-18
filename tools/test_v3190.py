#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.189 → v3.190 — 「한 값에 한 이름, 낯선 낱말에는 뜻」

  12시 회차. 수정 전 v3.189 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · `audit_v3152` 0) 남현님 요청 ②(안내·문구·정보 위계)를
  **오늘 밤 · 달력에 남아 있던 낯선 낱말과 두 이름**에서 찾았습니다.

    ① 달력 칸 「없음」 → 「달 없음」 (12월 2칸 · 툴팁엔 이미 「이 밤 달 없음」) + 안내문에 뜻
    ② 점수 제목이 배지와 다른 눈금(80·65·45·25) → 배지와 같은 네 단계 경계(80·60·40)
       (40~44 「아쉬운 밤」·60~64 「볼 만한 밤」 두 이름 → 0)
    ③ 「오늘 밤 행성」의 「출·남중·몰」과 관측 배지에 뜻 — 표 머리글 점선 낱말 + 발치 설명
    ④ 달력 안내문 「앞 16일」을 예보 범위로 밝힘
    · 값·계산·배치·나머지 문구는 그대로

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3190.py
  실서버: python3 tools/test_v3190.py https://parallax-kr.vercel.app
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
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.194', "const APP_PATCH = '104'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-18.11', "var VERSION = '2026-12-18.11'" in sw)
    # ① 달력 칸 「달 없음」
    ok('A3 달력 칸이 「달 없음」으로 적음', "status = '달 없음'; sCls = ' is-none';" in app
       and "status = '없음'" not in app)
    ok('A4 달력 안내문에 「달 없음」 뜻', '그 밤 내내 달이 없으면 <b>달 없음</b>을 적습니다' in idx)
    ok('A5 달력 안내문이 예보 범위를 밝힘', '예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다' in idx
       and '앞 16일은 구름·강수 예보까지 반영합니다' not in idx)
    # ② 점수 제목 ↔ 배지 눈금
    ok('A6 점수 제목이 배지(tier)와 같은 눈금', 'tier.key === \'t4\' ? \'최고의 밤\'' in app
       and 'tier.key === \'t3\' ? \'아주 좋은 밤\'' in app
       and 'tier.key === \'t2\' ? \'볼 만한 밤\'' in app
       and "score >= 65 ? '아주 좋은 밤'" not in app and "score >= 45 ? '볼 만한 밤'" not in app
       and "score >= 25 ? '아쉬운 밤'" not in app)
    # ③ 행성 출·남중·몰 + 관측 배지 설명
    ok('A7 행성 표 머리글 세 낱말이 점선 낱말(.term)', idx.count('<th><span class="term" data-tip="그 행성이') == 3
       and '>출</span>' in idx and '>남중</span>' in idx and '>몰</span>' in idx)
    ok('A8 행성 패널 발치 설명', 'class="panel-foot">출 = 뜨는 시각 · 남중 = 남쪽 하늘에서 가장 높이 오는 시각 · 몰 = 지는 시각.' in idx
       and '「초저녁·밤중·새벽」은 오늘 밤 어두운 시간 중 가장 보기 좋은 때' in idx)
    ok('A9 단일 파일판에도 같은 내용', "status = '달 없음'; sCls = ' is-none';" in single
       and 'class="panel-foot">출 = 뜨는 시각' in single
       and '예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다' in single
       and "APP_PATCH = '104'" in single)
    ok('A10 README 첫 절이 v3.194', readme.lstrip().startswith('## 2026-12-18 20시') and '「v3.194」' in readme[:2500],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.194' % f, '>PARALLAX v3.194</p>' in html)


# ---------------------------------------------------------------- B. 달력 실측(390·360)
CAL_JS = r"""() => {
  const cells = [...document.querySelectorAll('.skc-day')];
  const none = cells.filter(c => c.querySelector('.skc-pct.is-none'));
  const rows = none.map(c => { const p = c.querySelector('.skc-pct'), r = c.getBoundingClientRect(), pr = p.getBoundingClientRect();
    return {d: c.getAttribute('data-skc'), t: p.innerText, cw: Math.round(r.width), pw: Math.round(pr.width),
            sw: p.scrollWidth, ch: Math.round(r.height), title: c.getAttribute('title') || '', aria: c.getAttribute('aria-label') || ''}; });
  const bare = cells.filter(c => { const p = c.querySelector('.skc-pct'); return p && p.innerText.trim() === '없음'; }).length;
  const hint = (document.querySelector('.skc-hint') || {}).innerText || '';
  const de = document.documentElement;
  return JSON.stringify({rows, bare, hint, over: Math.max(0, de.scrollWidth - de.clientWidth),
    n: cells.filter(c => !c.classList.contains('is-out')).length});
}"""


def part_cal(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    d = json.loads(pg.evaluate(CAL_JS))
    rows = d['rows']
    ok('B1 12월 「달 없음」 칸 2개 (12/7·12/8)', len(rows) == 2
       and sorted(r['d'][-2:] for r in rows) == ['07', '08']
       and all(r['t'] == '달 없음' for r in rows), rows)
    ok('B2 맨몸 「없음」 칸 0', d['bare'] == 0, d['bare'])
    ok('B3 「달 없음」 글자가 칸 안(넘침 0)', all(r['sw'] <= r['cw'] and r['pw'] <= r['cw'] for r in rows),
       [(r['pw'], r['cw'], r['sw']) for r in rows])
    ok('B4 툴팁·읽어주기에 「이 밤 달 없음」 그대로', all('이 밤 달 없음' in r['title'] and '이 밤 달 없음' in r['aria'] for r in rows),
       rows[0]['title'][-40:] if rows else '')
    ok('B5 안내문에 「달 없음」·「예보 범위(앞 16일)」', '그 밤 내내 달이 없으면 달 없음을 적습니다' in d['hint']
       and '예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다' in d['hint'], d['hint'][-80:])
    ok('B6 달력 390 넘침 0 · 콘솔 오류 0', d['over'] == 0 and errs == [], {'over': d['over'], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    # 360 — 가장 좁은 칸(40px)에서도 「달 없음」이 잘리지 않음
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    d = json.loads(pg.evaluate(CAL_JS))
    ok('B7 360 좁은 칸에서도 「달 없음」 잘림 0 · 칸 높이 그대로(54)',
       len(d['rows']) == 2 and all(r['sw'] <= r['cw'] and r['t'] == '달 없음' for r in d['rows'])
       and all(r['ch'] <= 56 for r in d['rows']) and d['over'] == 0, [(r['pw'], r['cw'], r['ch']) for r in d['rows']])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 오늘 밤 행성 설명
PL_JS = r"""() => {
  const panel = document.querySelector('.panel[data-dash="planet"]');
  const foot = panel ? panel.querySelector('.panel-foot') : null;
  const f = foot ? foot.innerText.trim() : '';
  const ths = [...document.querySelectorAll('#planetTable thead th')];
  const terms = ths.map(t => { const x = t.querySelector('.term'); return x ? {t: x.innerText.trim(), tip: x.getAttribute('data-tip') || '', brd: getComputedStyle(x).borderBottomStyle} : null; })
    .filter(Boolean);
  const de = document.documentElement;
  return JSON.stringify({foot: f, footH: foot ? Math.round(foot.getBoundingClientRect().height) : 0,
    footVisible: !!(foot && foot.getClientRects().length), terms,
    head: ths.map(t => t.innerText.trim()),
    over: Math.max(0, de.scrollWidth - de.clientWidth)});
}"""


def part_planet(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(PL_JS))
    ok('C1 390 행성 패널 발치 설명 보임', d['footVisible'] and '출 = 뜨는 시각' in d['foot']
       and '남중 = 남쪽 하늘에서 가장 높이 오는 시각' in d['foot'] and '몰 = 지는 시각' in d['foot'], d['foot'][:60])
    ok('C2 관측 배지 뜻도 발치에', '「좋음·낮음」은 지금 고도' in d['foot'] and '「낮」은 지금 해가 떠 있을 때' in d['foot']
       and '「초저녁·밤중·새벽」은 오늘 밤 어두운 시간 중 가장 보기 좋은 때' in d['foot']
       and '「박명·어려움」은 오늘 밤 어두워진 뒤 지평선 위로 오지 않는다' in d['foot'], d['foot'][-60:])
    ok('C3 390 넘침 0 · 콘솔 오류 0', d['over'] == 0 and errs == [], {'over': d['over'], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    d = json.loads(pg.evaluate(PL_JS))
    ok('C4 1280 표 머리글 「출·남중·몰」이 점선 낱말', len(d['terms']) == 3
       and [x['t'] for x in d['terms']] == ['출', '남중', '몰']
       and all(x['brd'] == 'dotted' and len(x['tip']) > 8 for x in d['terms']), d['terms'])
    ok('C5 1280 머리글 이름·정렬 그대로', d['head'] == ['행성', '등급', '고도', '방위', '시지름', '출', '남중', '몰', '관측', '찾기'], d['head'])
    ok('C6 1280 발치 한 줄(≤48px) · 넘침 0 · 콘솔 오류 0', d['footVisible'] and 0 < d['footH'] <= 48
       and d['over'] == 0 and errs == [], {'h': d['footH'], 'over': d['over']})
    # 점선 낱말을 누르면 툴팁이 열림
    pg.evaluate("() => document.querySelector('#planetTable thead .term').click()")
    pg.wait_for_timeout(300)
    tip = pg.evaluate("() => { const t = document.querySelector('.term-tip'); return t ? t.innerText : ''; }")
    ok('C7 점선 낱말을 누르면 뜻 툴팁', '뜨는 시각' in tip, tip)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 점수 이름 ↔ 배지
SC_JS = r"""() => {
  const num = document.getElementById('heroScoreNum'), tier = document.getElementById('heroScoreTier');
  return JSON.stringify({score: num ? num.innerText.trim() : '', title: num ? num.title : '',
    tier: tier ? tier.innerText.trim() : '', tierTitle: tier ? tier.title : ''});
}"""

# 옛 눈금(80·65·45·25)과 새 눈금(80·60·40)을 소스 로직 그대로 재현해 어긋나는 점수를 셈
def boundary_mismatch():
    def tier_of(s):
        return 't4' if s >= 80 else 't3' if s >= 60 else 't2' if s >= 40 else 't1'
    def old_label(s):
        return ('최고의 밤' if s >= 80 else '아주 좋은 밤' if s >= 65 else '볼 만한 밤' if s >= 45
                else '아쉬운 밤' if s >= 25 else '관측 불리')
    def new_label(s):
        return {'t4': '최고의 밤', 't3': '아주 좋은 밤', 't2': '볼 만한 밤', 't1': '아쉬운 밤'}[tier_of(s)]
    # 낱말이 가리키는 등급 — 「아주 좋은 밤」은 양호, 「볼 만한 밤」은 보통, 「아쉬운 밤/관측 불리」는 어려움.
    imply = {'최고의 밤': 't4', '아주 좋은 밤': 't3', '볼 만한 밤': 't2', '아쉬운 밤': 't1', '관측 불리': 't1'}
    old_bad = [s for s in range(101) if imply[old_label(s)] != tier_of(s)]
    new_bad = [s for s in range(101) if imply[new_label(s)] != tier_of(s)]
    return old_bad, new_bad


def part_score(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    d = json.loads(pg.evaluate(SC_JS))
    ok('D1 오늘 밤 점수 제목과 배지가 같은 이름', d['tier'] in ('최상', '양호', '보통', '어려움')
       and d['title'] in ('최고의 밤', '아주 좋은 밤', '볼 만한 밤', '아쉬운 밤', '구름 많아 관측 어려움', '비·눈 예보로 관측 어려움')
       and ('점수 ' + d['score'] + '점 — ' + d['title']) in d['tierTitle'], d)
    old_bad, new_bad = boundary_mismatch()
    ok('D2 옛 눈금에서 배지와 다른 이름이 붙던 점수 10개(40~44·60~64)', len(old_bad) == 10
       and min(old_bad) == 40 and max(old_bad) == 64, old_bad)
    ok('D3 새 눈금 — 어긋나는 점수 0', not new_bad, new_bad)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- E. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, **d})
        ok('E %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- F. 요약
def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_cal(br, base)
            part_planet(br, base)
            part_score(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
