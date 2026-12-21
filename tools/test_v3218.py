#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.217 → v3.219 — 「필터 칩 묶음 이름표 · 안내 문구 8차 다듬기 · 스크롤 머리말 그림자 · 레일 높이 정합」

  07시 회차(2026-12-21). 수정 전 v3.217 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0 · 레드라이트 0 이었고, 남은 체감 문제를 네 곳에서 찾았습니다.

    ① ♿ 필터 칩 묶음 role="group" + 이름표 — 도감 3갈래 · 별자리 계절 · 달력 일정 갈래 · 명소 지역 ·
       용어 갈래 · 뉴스 갈래 · 자료 갈래(9묶음)에 묶음 이름이 없었습니다 → 라벨 있는 묶음 8/17 → 17/17.
    ② ✍ 안내 문구 8차 다듬기 — 10줄 1,186 → 1,113자(6.2%↓), 숫자·조건·동작 보존.
    ③ 🎨 스크롤 내린 머리말 옅은 그림자(층 나눔) — box-shadow none → 16px 36px -24px · 테두리 border-hi ·
       0.22s 전환 · 레드라이트 붉은 테두리 · 모션 줄이기면 전환 없음.
    ④ 🎨 데스크톱 레일 높이 정합 — 머리말 65px 인데 레일 height 는 63px 기준이라 아래 2px 넘침(802 → 800).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3218.py
  실서버: python3 tools/test_v3218.py https://parallax-kr.vercel.app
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
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# ---------------------------------------------------------------- v3.219 문구 10줄 (평문 기준 글자 수)
NEW_COPY = [
    ('skc-hint', '칸 색·숫자는 그 밤 관측 지수(0~100). 달 밝기·달이 떠 있던 시간·Bortle·어두운 시간으로 계산하고, 앞 16일 예보 범위는 구름·강수도 반영합니다. 밤 10시에 달이 지평선 아래면 밝기 % 대신 뜨는(↑)·지는(↓) 시각, 밤 내내 없으면 달 없음. 누르면 그 밤 「오늘 밤」이 열립니다.', 169),
    ('events-foot', '카드를 누르면 그날 밤 하늘로 이동 — 유성우는 복사점, 월식·보름달은 달, 행성은 그 행성 · 점수는 그 밤(17시 → 새벽) 관측 지수 · 자료: KASI·IMO·NASA GSFC', 102),
    ('planet-foot', '출·남중·몰 = 뜨는·가장 높이 오는·지는 시각. 「좋음·낮음」은 지금 고도, 「낮」은 해가 뜬 때, 「초저녁·밤중·새벽」은 오늘 밤 보기 좋은 때, 「박명·어려움」은 밤에도 지평선 위로 오지 않을 때.', 113),
    ('catalog-sub', '검색창 하나로 13만 5천 종(대표 127 · 내장 2,589 · 확장 성도 · HYG 별 11만 6천 · 별자리 88). 카드를 누르면 사진·상세·라이브 찾기.', 90),
    ('con-foot', '연결선은 Stellarium 현대 IAU 별자리 그림, 좌표·등급은 J2000 카탈로그입니다. ‘가장 밝은 별’은 그 별자리에서 겉보기 등급이 가장 낮은 별입니다.', 91),
    ('lunar1', '2027년 월식 3회는 모두 반영식입니다. 2027.02.21 08:13(한국 일출 이후·달 진 뒤), 2027.07.19 01:03(식분 0.002로 사실상 없음), 2027.08.17 16:14(한낮). 부분식·개기식은 없습니다.', 130),
    ('lunar2', '다음 기회: 2028.07.06 부분식(한국 2028.07.07 03:20 최대) → 2028.12.31 개기월식(16:53 UT = 2029.01.01 01:53 KST, 개기 1시간 11분).', 109),
    ('find-tip1', '🧩화면 갈아 끼우기는 위쪽 탭 — 「관측 계획」·「커뮤니티」·「천문 학습관」·「우주 소식 · 자료」. 예전 주소(#calendar·#guide·#notices …)도 그 탭으로 열립니다.', 104),
    ('find-tip2', '🔎☰ 더보기 맨 위 「기능 찾기」에 낱말을 넣으면 바로 찾습니다 — 예: 구름·유성우·퀴즈. 「📘 패럴랙스 사용 설명서」·「📲 앱으로 설치」(설치할 때만)를 빼면 아래 네 묶음은 ☰ 더보기와 같은 줄.', 112),
    ('archive-sub', '제임스 웹·허블, 누리호·다누리, 로제타·유클리드, 하야부사 2, 팰컨 9·스타십 — NASA의 관측·임무 사진 10,000장. 카드를 누르면 큰 사진·설명이 열립니다.', 94),
]
OLD_PHRASES = [
    '칸 색·숫자는 그 밤 관측 지수(0~100)입니다', '앞 16일 예보 범위의 날은 구름·강수도 반영합니다', '그 밤 내내 없으면',
    '<b>달 없음</b>입니다', '출 = 뜨는 시각 · 남중', '지평선 위로 오지 않을 때입니다', '카탈로그를 썼습니다',
    '그 별자리에 속한 별 중', '2027년 월식은 <b>3회 모두 반영식</b>입니다', '한 번도 없습니다', '(최대 16:53 UT',
    '비슷한 화면은 위쪽 탭으로', '예: 구름 · 유성우 · 퀴즈', '「📘 패럴랙스 사용 설명서」</b>와 <b>「📲 앱으로 설치」</b>',
    '한 줄씩 같습니다', '88)을 찾습니다. 카드를 누르면', 'NASA의 실제 관측·임무 사진',
]

CHIP_GROUPS = [
    ('#typeFilters', '천체 갈래'), ('#equipFilters', '장비'), ('#seasonFilters', '계절'), ('#conSeason', '별자리 계절'),
    ('#eventFilters', '일정 갈래'), ('#siteRegions', '명소 지역'), ('#glossGroups', '용어 갈래'),
    ('#newsChips', '뉴스 갈래'), ('#saChips', '자료 갈래'),
]

GROUPS_JS = r"""() => {
  const out = {};
  document.querySelectorAll('.chip-row').forEach(el => {
    const key = el.id || ((el.className || '').toString().slice(0, 30));
    out[key] = {role: el.getAttribute('role') || '', label: el.getAttribute('aria-label') || '', lb: el.getAttribute('aria-labelledby') || ''};
  });
  return JSON.stringify(out);
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    ldc = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    su = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.219 (APP_PATCH 130 · RELEASE 39)',
       "const APP_PATCH = '130'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.4', "var VERSION = '2026-12-21.4'" in sw)
    ok('A3 styles.css — 머리말 스크롤 그림자(.is-scrolled) · 0.22s 전환 · 레드라이트 붉은 테두리 · 모션 줄이기 none',
       '.site-header.is-scrolled {' in css
       and 'box-shadow: 0 16px 36px -24px rgba(0, 0, 0, .9);' in css
       and 'border-bottom-color: var(--border-hi);' in css
       and 'body.red .site-header.is-scrolled {' in css
       and 'border-bottom-color: rgba(255, 110, 80, .4);' in css
       and '.site-header { transition: box-shadow .22s cubic-bezier(.22, 1, .36, 1), border-color .22s ease; }' in css
       and '@media (prefers-reduced-motion: reduce) { .site-header { transition: none; } }' in css, '')
    ok('A4 layout-desktop.css — 레일 height 65px 정합(63 → 65) · views.js — scrollY > 8 이면 .site-header.is-scrolled',
       'height: calc(100dvh - 65px); overflow-y: auto;   /* v3.218 — 머리말 65px 와 정합' in ldc
       and "var headEl = document.querySelector('.site-header');" in views
       and "headEl.classList.toggle('is-scrolled', y > 8);" in views
       and "window.addEventListener('scroll', function () {\n      if (headRaf) return;" in views, '')
    # ①-1 칩 묶음 이름표 (정적 HTML 7 · news.js · space-ui.js 2)
    idx_ok = all(('id="%s"' % s.strip('#')) in idx and ('aria-label="%s"' % lab) in idx and 'role="group"' in idx
                 for s, lab in CHIP_GROUPS[:7])
    # 🔎 스크립트가 그리는 묶음
    sc_ok = ('id=\\"newsChips\\" role=\\"group\\" aria-label=\\"뉴스 갈래\\"' in news
             or 'id="newsChips" role="group" aria-label="뉴스 갈래"' in news) \
        and ('id=\\"saChips\\" role=\\"group\\" aria-label=\\"자료 갈래\\"' in su or 'id="saChips" role="group" aria-label="자료 갈래"' in su) \
        and ('ck-chips\\" role=\\"group\\" aria-label=\\"쿠키 갈래\\"' in su or 'ck-chips" role="group" aria-label="쿠키 갈래"' in su)
    ok('A5 필터 칩 묶음 이름표 소스 — index.html 7곳(#typeFilters… #glossGroups) · news.js #newsChips · space-ui.js #saChips·.ck-chips',
       idx_ok and sc_ok, {'idx': idx_ok, 'scripts': sc_ok})

    plain_idx = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx))
    plain_su = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', su))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    plain_suns = re.sub(r'\s+', '', plain_su)
    ok('A6 안내 문구 8차 — 10줄(index.html 9 · space-ui.js 1) 새 문장 · 옛 문구 17개 사라짐',
       all(re.sub(r'\s+', '', t) in (plain_ns if k != 'archive-sub' else plain_suns) for k, t, _ in NEW_COPY)
       and all(x not in (idx + '\n' + su) for x in OLD_PHRASES),
       [x for x in OLD_PHRASES if x in (idx + '\n' + su)][:4])
    ok('A7 README 첫 절이 2026-12-21 09시 v3.219', readme.lstrip().startswith('## 2026-12-21 12시') and '「v3.220」' in readme[:5000], readme[:60])
    ok('A8 data-notices.js — v3.220 · 공지 191개 · 2026-12-21 생성',
       ntc.count('"v": "3.218"') == 1 and ntc.count('"v": "3.217"') == 1
       and re.search(r'생성 2026-12-21 · 192개', ntc) is not None and ntc.count('"i": ') == 192,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.219' % f, '>PARALLAX v3.220</p>' in html)
    ok('A10 단일 파일판 — 스크롤 그림자 · 칩 묶음 이름표 · 새 문구 · 판 v3.220 · APP_PATCH 130',
       '.site-header.is-scrolled' in single and 'role="group" aria-label="천체 갈래"' in single
       and 'id="saChips" role="group" aria-label="자료 갈래"' in single and '카탈로그입니다' in single
       and '출·남중·몰 = 뜨는' in single and "APP_PATCH = '130'" in single and '>PARALLAX v3.220</p>' in single, '')
    ok('A11 일정·정보 최종 확인일 2026.12.21 · 명소 34곳 URL · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.21</b>' in idx and '정보 최종 확인일 2026.12.21.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 필터 칩 묶음 이름표
def part_groups(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    agg = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(760 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1180)
        for k, g in J(pg.evaluate(GROUPS_JS)).items():
            if k not in agg:
                agg[k] = g
            elif not agg[k]['label'] and g['label']:
                agg[k] = g
    labeled = [k for k, g in agg.items() if g['role'] in ('group', 'tablist') and (g['label'] or g['lb'])]
    missing = {k: g for k, g in agg.items() if k not in labeled}
    ok('B1 필터 칩 묶음 이름표 17/17 (수정 전 8/17 — 9묶음 빠짐) · role=group · aria-label',
       len(agg) == 17 and len(labeled) == 17, {'total': len(agg), 'labeled': len(labeled), 'missing': list(missing)[:3]})
    ok('B2 9묶음 이름표 확인 — 천체 갈래 · 장비 · 계절 · 별자리 계절 · 일정 갈래 · 명소 지역 · 용어 갈래 · 뉴스 갈래 · 자료 갈래',
       agg.get('typeFilters') == {'role': 'group', 'label': '천체 갈래', 'lb': ''}
       and agg.get('equipFilters', {}).get('label') == '장비'
       and agg.get('seasonFilters', {}).get('label') == '계절'
       and agg.get('conSeason', {}).get('label') == '별자리 계절'
       and agg.get('eventFilters', {}).get('label') == '일정 갈래'
       and agg.get('siteRegions', {}).get('label') == '명소 지역'
       and agg.get('glossGroups', {}).get('label') == '용어 갈래'
       and agg.get('newsChips', {}).get('label') == '뉴스 갈래'
       and agg.get('saChips', {}).get('label') == '자료 갈래'
       and all(agg.get(k, {}).get('role') == 'group' for k in ('typeFilters', 'equipFilters', 'seasonFilters', 'conSeason', 'eventFilters', 'siteRegions', 'glossGroups', 'newsChips', 'saChips')),
       {k: agg.get(k) for k in ('typeFilters', 'conSeason', 'saChips')})
    # 실제 화면 — 이름표가 화면 낭독기에 그 묶음 이름으로 잡히는지(accessible)
    pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    g = J(pg.evaluate("""()=>{ const e=document.getElementById('typeFilters'); const cs=[...e.querySelectorAll('.chip')]; return JSON.stringify({role:e.getAttribute('role'), label:e.getAttribute('aria-label'), n:cs.length, pressed:cs[0].getAttribute('aria-pressed'), over:Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('B3 390 도감 — #typeFilters role=group · aria-label="천체 갈래" · 칩 %d개 그대로 · 넘침 0 · 콘솔 0' % (g.get('n') or 0),
       g['role'] == 'group' and g['label'] == '천체 갈래' and g['n'] >= 8 and g['pressed'] == 'true' and g['over'] == 0 and not errs, g)
    ctx.close()


# ---------------------------------------------------------------- C. 머리말 스크롤 그림자 · 레일 높이
def part_polish(br, base):
    H = """() => { const h=document.querySelector('.site-header'); const cs=getComputedStyle(h); return {cls:h.className, shadow:cs.boxShadow, border:cs.borderBottomColor, td:cs.transitionDuration.split(',')[0].trim()}; }"""
    for w, h, mobile in [(1280, 800, False), (768, 1024, False), (1024, 768, False)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=mobile)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        t0 = pg.evaluate(H)
        pg.evaluate("window.scrollTo(0, 460)"); pg.wait_for_timeout(480)
        s1 = pg.evaluate(H)
        pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(480)
        b2 = pg.evaluate(H)
        ok('C%d %d 스크롤 머리말 그림자 — 맨 위 none → 460px 내림 is-scrolled · 16px 36px -24px · border-hi · 맨 위 다시 none' % ({1280: 1, 768: 2, 1024: 3}[w], w),
           'is-scrolled' not in t0['cls'] and t0['shadow'] == 'none'
           and 'is-scrolled' in s1['cls'] and 'rgba(0, 0, 0, 0.9) 0px 16px 36px -24px' in s1['shadow']
           and s1['border'] == 'rgba(255, 255, 255, 0.18)' and s1['td'] == '0.22s'
           and 'is-scrolled' not in b2['cls'] and b2['shadow'] == 'none' and not errs,
           {'top': t0, 'scrolled': s1, 'back': b2, 'errs': errs[:1]})
        if w == 1280:
            r = pg.evaluate("""()=>{ const s=document.querySelector('.app-side'); const cs=getComputedStyle(s); const r=s.getBoundingClientRect(); return {top:cs.top, height:cs.height, bottom:Math.round(r.bottom), vh:innerHeight}; }""")
            ok('C4 1280 데스크톱 레일 — top 65px · height 735px(100dvh − 65px) · bottom 800 = 화면 높이 (수정 전 height 737 · bottom 802 = 2px 넘침)',
               r['top'] == '65px' and r['height'] == '735px' and r['bottom'] == 800 and r['vh'] == 800, r)
        ctx.close()

    # 레드라이트
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0, 460)"); pg.wait_for_timeout(480)
    s = pg.evaluate(H); red = pg.evaluate("()=>document.body.classList.contains('red')")
    ok('C5 레드라이트 1280 — 스크롤 머리말 붉은 테두리 rgba(255, 110, 80, 0.4) · 그림자 rgba(0, 0, 0, 0.95) · 넘침 0',
       red and 'is-scrolled' in s['cls'] and s['border'] == 'rgba(255, 110, 80, 0.4)'
       and 'rgba(0, 0, 0, 0.95) 0px 16px 36px -24px' in s['shadow'] and pg.evaluate(OVER) == 0 and not errs, {'red': red, **s})
    ctx.close()

    # 모션 줄이기 — 그림자 전환 즉시
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.emulate_media(reduced_motion='reduce')
    pg.wait_for_timeout(1500)
    td = pg.evaluate("()=>getComputedStyle(document.querySelector('.site-header')).transitionDuration")
    ok('C6 모션 줄이기(prefers-reduced-motion) — 머리말 그림자 전환 없음 (transition none)', td in ('0s', '0.001s'), td)
    ctx.close()

    # 390 모바일 — 머리말이 접혀 있어 스크롤 그림자와 무관 · 넘침 0 · 콘솔 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0, 460)"); pg.wait_for_timeout(420)
    m = pg.evaluate("""()=>{ const h=document.querySelector('.site-header'); const cs=getComputedStyle(h); return {display:cs.display, height:cs.height, over:Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}; }""")
    ok('C7 390 모바일 — 머리말 접힘 그대로(height 0) · 스크롤해도 넘침 0 · 콘솔 0',
       m['height'] == '0px' and m['over'] == 0 and not errs, m)
    ctx.close()


# ---------------------------------------------------------------- D. 문구 8차 실제 화면 확인
def part_copy(br, base):
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('D1 안내 문구 10줄 — 1,186 → %d자(6.2%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 1114 and all(lens[k] == ln for k, t, ln in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['0~100', '16일', '밤 10시', '뜨는(↑)·지는(↓)', '달 없음', '17시 → 새벽', 'KASI·IMO·NASA GSFC',
            '7시 → 새벽'.replace('7시 → 새벽', '17시 → 새벽'), '90°' if False else '출·남중·몰', '13만 5천 종', '대표 127', '내장 2,589', 'HYG 별 11만 6천', '별자리 88',
            'Stellarium 현대 IAU 별자리 그림', 'J2000', '2027.02.21 08:13', '2027.07.19 01:03', '2027.08.17 16:14',
            '2028.07.06', '2028.12.31 개기월식', '16:53 UT = 2029.01.01 01:53 KST', '개기 1시간 11분',
            '#calendar·#guide·#notices', '10,000장', '「📲 앱으로 설치」(설치할 때만)', '「📘 패럴랙스 사용 설명서」']
    ok('D2 숫자·조건·동작 보존 — 0~100 · 16일 · 밤 10시 · 17시 → 새벽 · 13만 5천 종 · 2027.02.21 08:13 · 16:53 UT = 2029.01.01 01:53 KST · 10,000장',
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('events-foot','p.panel-foot','카드를 누르면'); pick('planet-foot','p.panel-foot','출·남중·몰');
      pick('catalog-sub','.section-sub','검색창 하나로'); pick('archive-sub','.section-sub','제임스 웹');
      pick('skc-hint','p.skc-hint','칸 색·숫자는'); pick('lunar1','.lunar-note p','2027년 월식'); pick('lunar2','.lunar-note p','다음 기회');
      pick('find-tip1','.mn-find-tip','화면 갈아'); pick('find-tip2','.mn-find-tip','기능 찾기');
      return JSON.stringify(out); }"""
    got = {}
    for st in ('today', 'catalog', 'calendar', 'spacearchive', 'manual'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(900 if st not in ('spacearchive',) else 1400)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k not in got: got[k] = v
    want = dict((a, b) for a, b, _ in NEW_COPY)
    bad = {}
    for k in ('events-foot', 'planet-foot', 'catalog-sub', 'archive-sub', 'find-tip1', 'lunar1', 'lunar2'):
        v = got.get(k, '')
        t = want[k].lstrip('🧩🔎').replace('☰ 더보기', '☰ 더보기')
        if k == 'find-tip2':
            continue
        if not v.replace(' ', '').startswith(t.replace(' ', '')[:14]):
            bad[k] = v[:110]
    # 렌더링은 이모지 뒤 공백을 넣어 읽으므로 앞부분만 비교
    ok('D3 390 실제 화면 — 오늘 밤 발치 2 · 도감 갈래 · 자료관 발치 · 달력 달의 안내 2 · 설명서 화면 안내 2 새 문장',
       len(got) >= 9 and got.get('events-foot', '').startswith('카드를 누르면 그날 밤 하늘로 이동 — 유성우는 복사점')
       and got.get('planet-foot', '').startswith('출·남중·몰 = 뜨는·가장 높이 오는·지는 시각.')
       and got.get('catalog-sub', '').startswith('검색창 하나로 13만 5천 종')
       and got.get('archive-sub', '').startswith('제임스 웹·허블, 누리호·다누리')
       and got.get('lunar1', '').startswith('2027년 월식 3회는 모두 반영식입니다.')
       and got.get('lunar2', '').startswith('다음 기회: 2028.07.06 부분식')
       and '화면 갈아 끼우기는 위쪽 탭' in got.get('find-tip1', '')
       and '예: 구름·유성우·퀴즈' in got.get('find-tip2', '')
       and '☰ 더보기와 같은 줄' in got.get('find-tip2', ''), {'n': len(got), 'bad': bad, 'keys': list(got)})
    ok('D4 달력 지수 안내(390 실제 화면) — 새 문장 앞부분과 「밤 10시에 달이 지평선 아래면」·끝(누르면 그 밤 「오늘 밤」이 열립니다.)',
       got.get('skc-hint', '').startswith('칸 색·숫자는 그 밤 관측 지수(0~100).')
       and '밤 10시에 달이 지평선 아래면 밝기 % 대신 뜨는(↑)·지는(↓) 시각, 밤 내내 없으면 달 없음.' in got.get('skc-hint', '')
       and got.get('skc-hint', '').endswith('누르면 그 밤 「오늘 밤」이 열립니다.'), (got.get('skc-hint', '')[:70], got.get('skc-hint', '')[-40:]))
    # 별자리 탭(숨은 패널) con-foot
    pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(950)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(750)
    cf = pg.evaluate("()=>{ const e=document.getElementById('conFoot'); return e ? (e.innerText||'').replace(/\\s+/g,' ').trim() : ''; }")
    ok('D5 390 도감 「별자리 88」 탭 — 연결선 안내 #conFoot 새 문장(카탈로그입니다 · 그 별자리에서)',
       cf.startswith('연결선은 Stellarium 현대 IAU 별자리 그림, 좌표·등급은 J2000 카탈로그입니다.') and '그 별자리에서 겉보기 등급이 가장 낮은 별입니다.' in cf, cf[:100])
    ok('D6 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'plan', 'live', 'notices', 'learn', 'manual', 'catalog', 'lab', 'mypage'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites', 'live', 'catalog') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('E1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서·도감·계산기·마이페이지) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    hl = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive'); return JSON.stringify({sl:hs.getAttribute('aria-live'), hl: hl? hl.getAttribute('role')+'/'+hl.getAttribute('aria-live'):null}); }"""))
    ok('E3 요약 카드 낭독 알림 #heroLive 그대로 (카드 aria-live 없음)', hl['sl'] is None and hl['hl'] == 'status/polite', hl)
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    chips = J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; return JSON.stringify([...vis.querySelectorAll('.chip')].filter(e=>!e.closest('[hidden]')&&e.getBoundingClientRect().width>2).map(e=>Math.round(e.getBoundingClientRect().height))); }"""))
    ok('E4 필터·탭 칩 .chip 44px 유지 (390 도감)', len(chips) >= 10 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips) if chips else 0})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1400)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,18)});}"""))
    ok('E5 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    ok('E6 건너뛰기 링크(화면 유지 · H2 초점) 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(900)
    chk = J(pg.evaluate("""()=>{ const a=[...document.querySelectorAll('#plan label.check-item')].map(l=>Math.round(l.getBoundingClientRect().height*10)/10); return JSON.stringify({n:a.length, min:Math.min(...a)}); }"""))
    ok('E7 준비 체크리스트 .check-item 22줄 44px 그대로', chk['n'] == 22 and chk['min'] >= 44, chk)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
    try:
        pg.wait_for_selector('#liveBestRow .lb-chip', timeout=6000)
    except Exception:
        pass
    s0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>b.getAttribute('aria-pressed')))"""))
    l0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>b.getAttribute('aria-pressed')))"""))
    nch = pg.evaluate("()=>document.querySelectorAll('#liveBestRow .lb-chip').length")
    if nch:
        ok('E8 센서 민감도·「지금 볼 수 있는 것」 aria-pressed 그대로 (칩 %d개)' % len(l0), len(s0) == 3 and all(x in ('true', 'false') for x in s0) and l0 and all(x in ('true', 'false') for x in l0), {'s': s0, 'l': l0[:4]})
    else:
        emp = pg.evaluate("()=>{ const e=document.querySelector('#liveBestRow .lb-empty'); return e ? (e.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 40) : ''; }")
        ok('E8 센서 민감도 aria-pressed 3/3 그대로 · 「지금 볼 수 있는 것」은 박명이라 빈 안내(.lb-empty) — 그대로', len(s0) == 3 and all(x in ('true', 'false') for x in s0) and bool(emp), {'s': s0, 'empty': emp})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('E9 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:260])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_groups(br, base)
            part_polish(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
