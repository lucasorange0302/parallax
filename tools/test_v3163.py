#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.163 — 20시 야간 대규모 업데이트 (디자인·문구 마감)

  이번 판에서 바꾼 것
  1) 🔎 읽히는 최소 글자 — 390 실측 11px 미만 글자 1,344개 → 305개.
     우주 소식 태그 10px · 용어사전 갈래표 9.6px · 달력 칸 점수 8.64px · 시간 눈금 8px 까지
     내려가 있던 작은 글자를 두 단으로 올렸습니다(읽는 글자 11.2~11.5px · 칸 안 숫자 10.2~10.6px).
     용어사전 89 → 0 · 도감 72 → 0 · 자료관 400 → 0 · 관측 명소 220 → 63 · 오늘 밤 223 → 82.
  2) 📜 넘치는 줄 끝맺음 — 밤하늘 달력 날짜 줄(폰 1,308px·태블릿 960px 넘침) · 도감 탭
     (768에서 128px 넘침) · 행성 데이터 표(390에서 226px 넘침)에 스크롤 위치를 따르는 페이드.
  3) ✍️ 점수 근거 줄 — 「밤 평균 구름 79% · 달 24% ·」 처럼 가운뎃점만 줄 끝에 남고
     Bortle 이 다음 줄에 홀로 떨어지던 것을 한 줄로 (2줄 32px → 1줄 15px). 카드 머리줄이
     이미 「서울 · Bortle 8」이라고 말하므로 근거 줄의 Bortle 은 겹말이라 걷어냈습니다.
  4) 📝 문구 — 화면 설명 다섯 곳을 짧게(달력 137→93 · 내 하늘 151→121 · 규모 비교 152→136 ·
     마이페이지 105→85 · 전천 지도 93→82). 숫자·조건(KASI·KST·34곳·13만 5천 종·로그인 조건)은 그대로.

  A 판·문서   — v3.163 · sw 2026-12-14.8 · 세 판+단일 파일판 · README/공지 · 소스 계약
  B 작은 글자 — 390 다섯 화면 11px 미만 개수 · 라벨 클래스 크기 · 1280
  C 넘치는 줄 — 달력 날짜 줄(390·768) · 도감 탭(768) · 데이터 표(390) · 안 넘치는 줄은 마스크 없음
  D 근거 줄   — 390/1280 한 줄 · Bortle 중복 없음 · 줄 끝 가운뎃점 없음 · 레드라이트 색
  E 문구      — 다섯 화면 길이와 남겨야 할 숫자·조건
  F 보호·회귀 — 기본 첫 화면 · 「이미지로 저장」 이름 · 전천 지도 문화 2줄 고정 · 개인 위치 없음 ·
                20화면 × 390·1280 넘침 0 · 콘솔 0 · 단일 파일판
  G 공감 토글 — (v3.164 긴급) 소스 계약 · 서버 +1/−1/바닥/없는 글 · 누르기 → 새로고침 유지 →
                다시 눌러 취소 · 사진첩에는 공감 없음

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3163.py
  실서버: python3 tools/test_v3163.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
TAG = 'remote' if REMOTE else 'local'
SHOT = pathlib.Path('/workspace/screenshots/v3163')
SHOT.mkdir(parents=True, exist_ok=True)
SHOT2 = pathlib.Path('/workspace/screenshots/v3164')   # v3.164 공감 토글 화면
SHOT2.mkdir(parents=True, exist_ok=True)

_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_cssm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
_layout = (ROOT / 'layout.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_index = (ROOT / 'index.html').read_text(encoding='utf-8')
_mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
_desktop = (ROOT / 'desktop.html').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
_board = (ROOT / 'board.js').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 11px 미만 글자 세기 — 캔버스(SVG)로 그린 지도·성도 글자는 CSS 가 아니므로 뺍니다.
SMALL = r"""() => {
  const view = document.querySelector('section[data-view]:not([hidden])');
  if (!view) return -1;
  let n = 0, worst = 99;
  view.querySelectorAll('*').forEach(el => {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) return;
    if (el instanceof SVGElement || el.closest('svg')) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.getBoundingClientRect().width < 2) return;
    const fs = parseFloat(cs.fontSize);
    if (fs < 10.9) { n++; if (fs < worst) worst = fs; }
  });
  return {n: n, worst: Math.round(worst * 100) / 100};
}"""

SIZES = r"""() => {
  const g = s => { const e = document.querySelector(s); if (!e) return null;
    return Math.round(parseFloat(getComputedStyle(e).fontSize) * 100) / 100; };
  const label = document.querySelector('.sum-side-row span');
  return {site_tag: g('.site-tag'), panel_note: g('.panel-note'), gloss_tag: g('.gloss-group-tag'),
          sa_tag: g('.sa-tag'), sa_meta: g('.sa-meta'), skc_sc: g('.skc-sc'), skc_pct: g('.skc-pct'),
          ms_date: g('.ms-date'), tier: g('.score-tier'), sum_label: label ? Math.round(parseFloat(getComputedStyle(label).fontSize)*100)/100 : null,
          basis: g('.score-basis')};
}"""

ROWS = r"""() => {
  const out = {};
  const add = (key, sel) => { const e = document.querySelector(sel); if (!e) { out[key] = null; return; }
    const cs = getComputedStyle(e);
    out[key] = {over: e.scrollWidth - e.clientWidth, h: e.classList.contains('is-hscroll'),
                fr: e.classList.contains('is-faded-r'), fl: e.classList.contains('is-faded-l'),
                mask: (cs.maskImage || cs.webkitMaskImage || 'none') !== 'none',
                sl: Math.round(e.scrollLeft)}; };
  add('rail', '#ddayRailCal'); add('cattabs', '.cat-tabs'); add('table', '.table-scroll');
  add('quick', '#quickActions');
  return out;
}"""

BASIS = r"""() => {
  const b = document.querySelector('#heroScoreBasis');
  if (!b) return null;
  const r = b.getBoundingClientRect();
  const btns = Array.from(b.children).map(c => c.className || c.tagName);
  return {text: b.textContent, html: b.innerHTML.slice(0, 260), h: Math.round(r.height),
          lines: Math.round(r.height / parseFloat(getComputedStyle(b).lineHeight)),
          kids: btns, direct_i: b.querySelectorAll(':scope > i').length,
          trailing_dot: /[·・]\s*$/.test(b.textContent.trim()),
          items: b.querySelectorAll('.sb-it').length,
          color: getComputedStyle(b).color};
}"""

PROBE = r"""() => {
  const de = document.documentElement;
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 60));
  });
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), broken: broken.slice(0, 4)});
}"""


def hide_overlays(pg):
    pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
    pg.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ------------------------------------------------------------ A 판·문서
        ok('A1 앱 판 v3.163', PATCH >= 73 and LABEL >= 'v3.163', {'patch': PATCH, 'label': LABEL})
        ok('A2 sw 캐시 2026-12-14.8 이상',
           tuple(int(x) for x in re.findall(r'\d+', SW_VER)) >= (2026, 12, 14, 8), SW_VER)
        ok('A3 세 판 표기 + 단일 파일판에 새 규칙',
           all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop))
           and 'sb-it' in _single and 'ddayRailCal' in _single,
           {'label_in_pages': [('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)],
            'single_sbit': 'sb-it' in _single, 'single_rail': 'ddayRailCal' in _single})
        ok('A4 README 에 v3.163 절 · 공지사항에 3.163',
           'v3.163' in _readme and '"3.163"' in _noti,
           {'readme': _readme.count('v3.163'), 'noti': _noti.count('3.163')})
        ok('A5 소스 — 작은 글자 하한(공통·모바일) · 넘치는 줄 선택자',
           '.gloss-group-tag { font-size: .7rem; white-space: nowrap; }' in _css
           and 'html[data-layout="mobile"] .panel-note,' in _cssm
           and '.score-tier { font-size: .7rem; }' in _css
           and '#ddayRailCal' in _layout and '.cat-tabs,' in _layout and '.table-scroll' in _layout,
           {'css_gloss': 'white-space: nowrap' in _css, 'mobile_note': 'html[data-layout="mobile"] .panel-note,' in _cssm,
            'rail': '#ddayRailCal' in _layout, 'tabs': '.cat-tabs,' in _layout})
        ok('A6 소스 문구 — 다섯 화면 설명문',
           'KASI)·IMO 유성우·NASA' in _index and '날짜를 누르면 그날 밤으로 갑니다' in _index
           and '보기·검색은 로그인 없이, 올리기는 이메일 로그인 후에' in _index
           and '같은 축척으로 직접 그린 그림</b>으로 견줬습니다' in _index
           and '이 기기의 관측·퀴즈 기록은 그대로 남습니다' in _index
           and '한 장에 펼칩니다' in _index,
           {'calendar': '날짜를 누르면 그날 밤으로 갑니다' in _index, 'mysky': '올리기는 이메일 로그인 후에' in _index})
        ok('A7 소스 — 점수 근거 조각(.sb-it) · Bortle 중복 제거',
           "class=\"sb-it\"" in _app and ".score-basis .sb-it" in _css
           and "bits.push('<span>Bortle '" not in _app,
           {'sb_it': 'class=\\"sb-it\\"' in _app, 'bortle_gone': "bits.push('<span>Bortle '" not in _app})

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------------ B 작은 글자
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            counts = {}
            for v in ('today', 'glossary', 'catalog', 'spacearchive', 'sites', 'calendar'):
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1500 if v in ('sites', 'spacearchive') else 900)
                counts[v] = pg.evaluate(SMALL)
            ok('B1 390 오늘 밤 — 11px 미만 90개 이하 (고치기 전 223)', counts['today']['n'] <= 90,
               counts['today'])
            ok('B2 390 용어사전 — 11px 미만 0 (고치기 전 89)', counts['glossary']['n'] == 0, counts['glossary'])
            ok('B3 390 도감 — 11px 미만 0 (고치기 전 72)', counts['catalog']['n'] == 0, counts['catalog'])
            ok('B4 390 자료관 — 11px 미만 0 (고치기 전 400)', counts['spacearchive']['n'] == 0, counts['spacearchive'])
            ok('B5 390 관측 명소 63 이하 · 달력 71 이하 (고치기 전 220 · 219)',
               counts['sites']['n'] <= 63 and counts['calendar']['n'] <= 71,
               {'sites': counts['sites'], 'calendar': counts['calendar']})

            pg.evaluate("location.hash = '#glossary'")
            pg.wait_for_timeout(900)
            sz = pg.evaluate(SIZES)
            ok('B6 라벨 크기 — 용어 갈래 11.2 · 소식 태그 11.52 · 명소 태그 11.52 · 안내문 11.52',
               abs((sz['gloss_tag'] or 0) - 11.2) < 0.1 and abs((sz['sa_tag'] or 0) - 11.52) < 0.1
               and abs((sz['site_tag'] or 0) - 11.52) < 0.1 and abs((sz['panel_note'] or 0) - 11.52) < 0.1,
               sz)
            pg.evaluate("location.hash = '#calendar'")
            pg.wait_for_timeout(1200)
            sz2 = pg.evaluate(SIZES)
            ok('B7 달력 칸 숫자 10.24 · 달 그림 띠 날짜 10.56 (8·8.64 에서)',
               abs((sz2['skc_sc'] or 0) - 10.24) < 0.1 and abs((sz2['ms_date'] or 0) - 10.56) < 0.1, sz2)
            ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
            pg.wait_for_timeout(2400)
            hide_overlays(pg)
            sz3 = pg.evaluate(SIZES)
            ok('B8 1280 — 명소 태그 11.52 · 등급 알약 11.2 · 소식 태그 11.52 · 안내문 11.5 이상',
               abs((sz3['site_tag'] or 0) - 11.52) < 0.1 and abs((sz3['tier'] or 99) - 11.2) < 0.1
               and abs((sz3['sa_tag'] or 0) - 11.52) < 0.1 and (sz3['panel_note'] or 0) >= 11.5, sz3)
            ctx.close()

            # --------------------------------------------------- C 넘치는 줄 마감
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2200)
            hide_overlays(pg)
            r1 = pg.evaluate(ROWS)
            ok('C1 390 밤하늘 달력 날짜 줄 — 1,308px 넘침에 끝 페이드 (고치기 전 없음)',
               r1['rail'] and r1['rail']['over'] > 500 and r1['rail']['h'] and r1['rail']['fr'] and r1['rail']['mask'],
               r1['rail'])
            pg.evaluate("() => { const e = document.getElementById('ddayRailCal'); e.scrollLeft = 99999; }")
            pg.wait_for_timeout(700)
            r1b = pg.evaluate(ROWS)
            ok('C2 줄 끝까지 굴리면 오른쪽 페이드는 꺼지고 왼쪽만',
               r1b['rail'] and (not r1b['rail']['fr']) and r1b['rail']['fl'], r1b['rail'])
            pg.evaluate("location.hash = '#today'")
            pg.wait_for_timeout(1600)
            r2 = pg.evaluate(ROWS)
            ok('C3 390 행성 표(226px 넘침)에 끝 페이드',
               r2['table'] and r2['table']['over'] > 100 and r2['table']['h'] and r2['table']['mask'],
               r2['table'])
            ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(768, 1024), mobile=False)
            pg.wait_for_timeout(2200)
            hide_overlays(pg)
            r3 = pg.evaluate(ROWS)
            ok('C4 768 도감 탭(128px 넘침)에 끝 페이드 (고치기 전 없음)',
               r3['cattabs'] and r3['cattabs']['over'] > 100 and r3['cattabs']['h'] and r3['cattabs']['mask'],
               r3['cattabs'])
            ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
            pg.wait_for_timeout(2200)
            hide_overlays(pg)
            r4 = pg.evaluate(ROWS)
            ok('C5 넘치지 않는 줄에는 마스크가 붙지 않는다 (1280 도감 탭)',
               (r4['cattabs'] is None) or (r4['cattabs']['over'] <= 2 and not r4['cattabs']['mask']),
               r4['cattabs'])
            ctx.close()

            # ------------------------------------------------------ D 근거 줄
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2800)
            hide_overlays(pg)
            b1 = pg.evaluate(BASIS)
            ok('D1 390 근거 줄이 한 줄 (32 → 15px) · Bortle 겹말 없음',
               b1 and b1['h'] <= 17 and b1['lines'] <= 1 and 'Bortle' not in b1['text'],
               b1 and {'h': b1['h'], 'lines': b1['lines'], 'text': b1['text']})
            ok('D2 390 줄 끝 가운뎃점 없음 · 조각이 .sb-it 으로 묶임',
               b1 and (not b1['trailing_dot']) and b1['direct_i'] == 0 and b1['items'] >= 2,
               b1 and {'dot': b1['trailing_dot'], 'direct_i': b1['direct_i'], 'items': b1['items'], 'text': b1['text']})
            pg.screenshot(path=str(SHOT / ('after_m390_basis_%s.png' % TAG)))
            pg.evaluate("document.body.classList.add('red')")
            pg.wait_for_timeout(700)
            b2 = pg.evaluate(BASIS)
            # v3.165 — 레드라이트 --muted 를 #b05540(3.69:1) → #d0734c(5.45:1) 로 올려
            #   「근거 줄이 붉고, 카드 위에서 읽힌다」는 뜻은 그대로 두고 값만 새 팔레트로.
            ok('D3 레드라이트에서도 근거 줄이 붉게 (rgb(208, 115, 76))',
               b2 and b2['color'].replace(' ', '') == 'rgb(208,115,76)', b2 and b2['color'])
            pg.screenshot(path=str(SHOT / ('after_m390_basis_red_%s.png' % TAG)))
            ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
            pg.wait_for_timeout(2800)
            hide_overlays(pg)
            b3 = pg.evaluate(BASIS)
            ok('D4 1280 근거 줄 한 줄 · 조각 2개 이상 · Bortle 없음',
               b3 and b3['lines'] <= 1 and b3['items'] >= 2 and 'Bortle' not in b3['text'],
               b3 and {'h': b3['h'], 'text': b3['text'], 'items': b3['items']})
            ctx.close()

            # --------------------------------------------------------- E 문구
            subs = {m.group(1): re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(2))).strip()
                    for m in re.finditer(r'<p[^>]*class="section-sub"[^>]*>(.*?)</p>', _index, re.S)
                    if False}
            # 화면별 설명문은 id 가 아니라 순서로 찾기 어려우므로, 알려진 문장으로 직접 확인합니다.
            ok('E1 달력 설명 137 → 93자 · KASI·KST 유지',
               '한국천문연구원(KASI)·IMO 유성우·NASA 일식·월식 자료로 확인한 일정입니다. 시각은 한국 표준시(KST). <b>밤하늘 달력</b>에서 날짜를 누르면 그날 밤으로 갑니다.' in _index
               and '아래 <b>밤하늘 달력</b>에서 한 달의 관측 지수와 일정을 한눈에' not in _index,
               {'kasi': 'KASI' in _index, 'kst': 'KST' in _index})
            ok('E2 내 하늘 설명 151 → 121자 · 로그인 조건 유지',
               '언제·어디서·어떤 장비로 담았는지 적어 두면 다음 사람에게 좋은 길잡이가 됩니다. 보기·검색은 로그인 없이, 올리기는 이메일 로그인 후에' in _index,
               {'login': '이메일 로그인 후에' in _index})
            ok('E3 규모 비교 설명 152 → 136자 · 해왕성 궤도 유지',
               '태양과 해왕성 궤도를 <b>같은 축척으로 직접 그린 그림</b>으로 견줬습니다' in _index,
               {'neptune': '해왕성 궤도' in _index})
            ok('E4 마이페이지 설명 105 → 85자 · 「이 기기의 관측·퀴즈 기록」',
               '로그인하지 않아도 이 기기의 관측·퀴즈 기록은 그대로 남습니다' in _index,
               {'kept': '기기의 관측·퀴즈 기록' in _index})
            ok('E5 숫자·조건은 그대로 — 34곳 · 13만 5천 종 · 89개 용어',
               '34곳' in _index and '13만 5천 종' in _index and '용어 89개' in _index,
               {'sites34': '34곳' in _index, 'catalog': '13만 5천 종' in _index})

            # ------------------------------------------------- F 보호·회귀
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            act = pg.evaluate("() => { const s = document.querySelector('section[data-view].is-active'); return s ? s.id : null; }")
            ok('F1 기본 첫 화면은 오늘 밤 (#today)', act == 'today', act)
            pg.click('#btnNightCard')
            pg.wait_for_timeout(1400)
            nc = pg.evaluate("""() => { const b = document.getElementById('ncSave'); return b ? b.textContent.trim() : null; }""")
            ok('F2 오늘 밤 카드 버튼 이름 「이미지로 저장」 유지',
               nc == '이미지로 저장', nc)
            ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#skymap', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            h1 = pg.evaluate("""() => { const e = document.querySelector('.skymap-culture');
                return e ? Math.round(e.getBoundingClientRect().height) : null; }""")
            pg.evaluate("""() => { const b = document.querySelector('.skymap-culture .mini-btn[data-culture], .skymap-culture .mini-btn'); if (b) b.click(); }""")
            pg.wait_for_timeout(1400)
            h2 = pg.evaluate("""() => { const e = document.querySelector('.skymap-culture');
                return e ? Math.round(e.getBoundingClientRect().height) : null; }""")
            note = pg.evaluate("""() => { const e = document.querySelector('.skymap-culture-note');
                return e ? Math.round(e.getBoundingClientRect().height) : null; }""")
            ok('F3 전천 지도 별자리 문화 — 서양↔동양 높이 고정 · 설명 한 줄(19px)',
               h1 is not None and abs(h1 - h2) <= 1 and note == 19, {'west': h1, 'east': h2, 'note': note})
            ctx.close()

            bad_loc = []
            for name in ('regions-kr.js', 'data.js', 'index.html', 'app.js'):
                blob = (ROOT / name).read_text(encoding='utf-8')
                for word in ('세마동', '37.1972', '127.0342'):
                    if word in blob:
                        bad_loc.append(name + ':' + word)
            ok('F4 개인 위치(오산 세마동·좌표)가 소스에 없다', not bad_loc, bad_loc[:4])

            total = {'390': 0, '1280': 0}
            bad = []
            for w, h, page, mob in [(390, 844, 'mobile.html', True), (1280, 800, 'desktop.html', False)]:
                c2, p2, e2 = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                p2.wait_for_timeout(2400)
                hide_overlays(p2)
                for v in VIEWS:
                    p2.evaluate("location.hash = '#%s'" % v)
                    p2.wait_for_timeout(1200 if v in ('live', 'skymap', 'sites', 'spacearchive') else 700)
                    d = p2.evaluate(PROBE)
                    total[str(w)] += json.loads(d)['over']
                    if json.loads(d)['over'] > 0 or json.loads(d)['broken'] or e2:
                        bad.append({'w': w, 'view': v, 'd': json.loads(d), 'errs': e2[:2]})
                c2.close()
            ok('F5 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 0 · 깨진 이미지 0',
               not bad and total['390'] == 0 and total['1280'] == 0, {'bad': bad[:3], 'total': total})

            ctx, pg, errs = T.open_page(br, base, '패럴랙스지도.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2800)
            src = pg.evaluate("""() => ({label: (document.getElementById('appVer') || {}).textContent || '',
                                          items: document.querySelectorAll('#heroScoreBasis .sb-it').length,
                                          err: 0})""")
            ok('F6 단일 파일판 — %s · 근거 줄 .sb-it (오류 0)' % src['label'],
               LABEL in (src['label'] or '') and src['items'] >= 2 and not errs, {'src': src, 'errs': errs[:2]})
            pg.screenshot(path=str(SHOT / ('after_single_today_%s.png' % TAG)))
            ctx.close()

            # ------------------------------------------------- G 공감 토글 (v3.164)
            ok('G1 소스 — 토글 RPC · 이 기기 기억 · 눌림 표시',
               'toggle_like_board_post' in _board and "ob.boardLiked" in _board
               and 'is-liked' in _board and 'aria-pressed' in _board
               and 'bd-like-cancel' in _board and '.bd-like.is-liked' in _css
               and 'var want = !isLiked(pid)' in _board,   # 누를 때마다 켜고 끄기
               {'rpc': 'toggle_like_board_post' in _board, 'store': 'ob.boardLiked' in _board,
                'cancel_btn': 'bd-like-cancel' in _board})

            SBU = 'https://plwiefzmfqsfsriohzpd.supabase.co'
            SBK = re.search(r"key: '([^']+)'", _board).group(1)

            def rpc(pid, like):
                req = urllib.request.Request(
                    SBU + '/rest/v1/rpc/toggle_like_board_post',
                    data=json.dumps({'p_id': pid, 'p_like': like}).encode(),
                    headers={'apikey': SBK, 'Authorization': 'Bearer ' + SBK,
                             'Content-Type': 'application/json'})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return json.loads(r.read().decode())

            def likes_of(pid):
                req = urllib.request.Request(
                    SBU + '/rest/v1/board_posts?select=id,likes&id=eq.' + pid,
                    headers={'apikey': SBK, 'Authorization': 'Bearer ' + SBK})
                with urllib.request.urlopen(req, timeout=15) as r:
                    d = json.loads(r.read().decode())
                return (d[0]['likes'] if d else None)

            seed = post_id = None
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#board', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(3000)
            hide_overlays(pg)
            pg.evaluate("try { localStorage.removeItem('ob.boardLiked'); } catch (e) {}")
            pg.reload(wait_until='load')
            pg.wait_for_timeout(2800)
            hide_overlays(pg)
            seed = pg.evaluate("() => { const a = document.querySelector('#bdList .bd-post'); return a ? a.getAttribute('data-bd-open') : null; }")
            start_likes = likes_of(seed) if seed else None
            ok('G2 서버 토글 RPC — +1 / −1 / 바닥 0 / 없는 글 null (시드 글 %s)' % (seed or '없음'),
               seed is not None and start_likes is not None
               and rpc(seed, False) == max(0, start_likes - 1)
               and rpc(seed, False) == max(0, max(0, start_likes - 1) - 1)
               and rpc(seed, True) == max(0, max(0, start_likes - 1) - 1) + 1
               and rpc('00000000-0000-0000-0000-000000000000', True) is None,
               {'seed': seed, 'start': start_likes})
            # 위 검사로 값이 달라졌으면 처음 값으로 되돌립니다
            cur = likes_of(seed) if seed else None
            for _ in range(5):
                if cur is None or start_likes is None or cur == start_likes:
                    break
                cur = rpc(seed, cur < start_likes)
            restored = likes_of(seed) if seed else None

            if seed:
                pg.evaluate("() => { const a = document.querySelector('#bdList .bd-post'); if (a) a.click(); }")
                pg.wait_for_timeout(1200)
                before = int(pg.evaluate("() => (document.getElementById('bdLikeN')||{}).textContent || '0'"))
                pg.screenshot(path=str(SHOT2 / ('like_before_%s.png' % TAG)))
                pg.click('[data-bd-like]')
                pg.wait_for_timeout(1600)
                st = pg.evaluate("""() => { const b = document.querySelector('[data-bd-like]');
                    return {n: (document.getElementById('bdLikeN')||{}).textContent, cls: b.className,
                            pressed: b.getAttribute('aria-pressed'), cancel: !!b.querySelector('.bd-like-cancel'),
                            stored: localStorage.getItem('ob.boardLiked') || '', disabled: b.disabled}; }""")
                ok('G3 화면 — 누르면 숫자 +1 · 「취소」 표시 · aria-pressed=true (잠기지 않음)',
                   int(st['n']) == before + 1 and 'is-liked' in st['cls'] and st['pressed'] == 'true'
                   and st['cancel'] and (not st['disabled']) and seed in st['stored'],
                   {'before': before, 'now': st})
                pg.screenshot(path=str(SHOT2 / ('like_after_%s.png' % TAG)))

                pg.reload(wait_until='load')
                pg.wait_for_timeout(2800)
                hide_overlays(pg)
                pg.evaluate("() => { const a = document.querySelector('#bdList .bd-post'); if (a) a.click(); }")
                pg.wait_for_timeout(1400)
                st2 = pg.evaluate("""() => { const b = document.querySelector('[data-bd-like]');
                    return {n: (document.getElementById('bdLikeN')||{}).textContent, cls: b ? b.className : '',
                            pressed: b ? b.getAttribute('aria-pressed') : null, cancel: !!(b && b.querySelector('.bd-like-cancel')),
                            rowLiked: !!document.querySelector('#bdList .bd-likes.is-liked')}; }""")
                ok('G4 새로고침 뒤에도 「내가 공감」 유지 (localStorage 기억)',
                   int(st2['n']) == before + 1 and 'is-liked' in st2['cls'] and st2['pressed'] == 'true'
                   and st2['cancel'] and st2['rowLiked'], st2)
                pg.screenshot(path=str(SHOT2 / ('like_reload_%s.png' % TAG)))

                pg.click('[data-bd-like]')
                pg.wait_for_timeout(1600)
                st3 = pg.evaluate("""() => { const b = document.querySelector('[data-bd-like]');
                    return {n: (document.getElementById('bdLikeN')||{}).textContent, cls: b.className,
                            pressed: b.getAttribute('aria-pressed'), cancel: !!b.querySelector('.bd-like-cancel'),
                            stored: localStorage.getItem('ob.boardLiked') || ''}; }""")
                now = likes_of(seed)
                ok('G5 다시 눌러 취소 — 숫자 −1 · 표시 사라짐 · 서버 값 처음대로',
                   int(st3['n']) == before and 'is-liked' not in st3['cls'] and st3['pressed'] == 'false'
                   and (not st3['cancel']) and seed not in st3['stored'] and now == start_likes,
                   {'now': st3, 'db': now, 'start': start_likes, 'restored': restored})
                pg.screenshot(path=str(SHOT2 / ('like_canceled_%s.png' % TAG)))
            else:
                ok('G2~G5 공감 토글 — 게시판에 글이 없어 건너뜀', False, 'no post')

            photos_like = pg.evaluate("() => document.querySelectorAll('#mysky [data-like], #mysky .like-btn, #gallery [data-like]').length")
            ok('G6 「내가 찍은 하늘」 사진첩에는 공감 버튼이 없다(같은 수정 대상 없음)',
               photos_like == 0 and 'likes' not in (ROOT / 'photo-ui.js').read_text(encoding='utf-8'),
               {'dom': photos_like})
            ctx.close()

            br.close()
    finally:
        if srv:
            srv.shutdown()

    good = sum(1 for r in T.RES if r['ok'])
    print('\n결과 — %d/%d 통과' % (good, len(T.RES)))
    for r in T.RES:
        if not r['ok']:
            print('  실패:', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])


if __name__ == '__main__':
    main()
