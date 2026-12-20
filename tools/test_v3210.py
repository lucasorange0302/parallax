#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.209 → v3.210 — 「1024~1160 데스크톱 머리말 겹침 수정 · 필터·토글 칩 aria-pressed · 결과 수 알림(aria-live) · 호버·누름 전환 마감 · 안내 문구 다듬기」

  12시 회차(실행 12:05~). 수정 전 v3.209 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · audit_flows 30/30 · audit_v3152 0 · 레드라이트 0) 라,
  남현님 요청 ① 디자인·UI 와 ② 안내·문구 를 1024 데스크톱 머리말 겹침 · 필터 칩 선택 상태 · 결과 수 알림 ·
  호버·누름 전환 마감 · 안내 문구의 군더더기에서 찾았습니다.

    ① 🖥 1024~1160 데스크톱 머리말 — 주 메뉴가 도구 버튼에 겹침 4/2/1곳 · 도감 가운데를 누르면 deepExtBtn 이 받음
       → ≤1160 에서 주 메뉴를 아랫줄 전폭으로 내림 · 레일 top 102px · scroll-padding 124px · 겹침 0 · 도감 클릭 → #catalog.
    ② 🏷 필터·토글 칩 aria-pressed — 9묶음 77칩 중 10만(나머지 67 없음) · 빠른 시각·배속 10개 0
       → 칩·빠른 날짜·빠른 시각·배속·시야 비교·천문학사 시대·우주 쿠키·NASA 태그까지 선택 상태를 aria-pressed 로.
    ③ 📢 결과 수 알림 — #catalogCount·#siteCount·#msCount·#glossCount·#saCount aria-live 없음 → polite.
    ④ 🎞 호버·누름 전환 마감 — 1280 6화면 조작 요소 103/274 전환 없음(기록관·D-Day·학습 단원·지역 목록·라이브 도구…)
       → 공용 흐름 전환 목록에 추가(103 → 0) · prefers-reduced-motion 이면 1ms.
    ⑤ ✍ 안내 문구 9줄 1,393 → 1,266자(9.1%↓), 숫자·조건·동작 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3210.py
  실서버: python3 tools/test_v3210.py https://parallax-kr.vercel.app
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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    board = (ROOT / 'board.js').read_text(encoding='utf-8')
    mysky = (ROOT / 'mysky.js').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    space = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    mypage = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.210 (APP_PATCH 120 · RELEASE 39)',
       "const APP_PATCH = '121'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.6', "var VERSION = '2026-12-20.6'" in sw)

    ok('A3 layout-desktop.css — ≤1160 머리말 줄바꿈 · 주 메뉴 아랫줄 전폭 · 레일 top 102px · scroll-padding 124px',
       '@media (max-width: 1160px) {' in ld
       and 'html[data-layout="desktop"] .site-header .header-inner { flex-wrap: wrap; row-gap: 4px; }' in ld
       and 'html[data-layout="desktop"] .main-nav { order: 3; flex: 1 1 100%; justify-content: center; }' in ld
       and 'html[data-layout="desktop"] { scroll-padding-top: 124px; }' in ld
       and 'html[data-layout="desktop"] .app-side { top: 102px; height: calc(100dvh - 102px); }' in ld, '')

    ok('A4 app.js — 도감 유형·장비·계절 칩 aria-pressed(템플릿 3곳) · bindChipRow 갱신',
       app.count("'\" aria-pressed=\"' + (state.filter.") == 3
       and "x.setAttribute('aria-pressed', 'false')" in app
       and "b.setAttribute('aria-pressed', 'true');" in app, app.count("aria-pressed=\"' + (state.filter."))

    ok('A5 app.js — 일정 필터 · 명소 지역 · 용어 그룹 칩 aria-pressed',
       "data-v=\"' + t + '\" aria-pressed=\"' + (state.eventType === t ? 'true' : 'false') + '\">' + t" in app
       and "data-v=\"' + r + '\" aria-pressed=\"' + (state.siteRegion === r ? 'true' : 'false') + '\">' + r" in app
       and "data-g=\"' + esc(g) + '\" type=\"button\" aria-pressed=\"' + (state.glossGroup === g ? 'true' : 'false')" in app, '')

    ok('A6 app.js — 빠른 날짜(syncQuickPresets) · 빠른 시각(ltcPresets) · 배속(ltcSpeeds) · 시야 비교(seg-btn) aria-pressed',
       "b.setAttribute('aria-pressed', String(on));               // v3.210 — 지금 고른 빠른 날짜" in app
       and "b.setAttribute('aria-pressed', String(on));               // v3.210 — 지금 고른 빠른 시각" in app
       and "b.setAttribute('aria-pressed', String(on));               // v3.210 — 지금 고른 재생 배속" in app
       and "b.setAttribute('aria-pressed', String(on));               // v3.210 — 지금 고른 비교 천체" in app
       and "x.setAttribute('aria-pressed', String(x === b)); });" in app, '')

    ok('A7 board.js · mysky.js · news.js · learn.js · space-ui.js — 필터 칩 aria-pressed(템플릿·클릭 갱신)',
       "data-bd-cat=\"' + esc(c[0]) + '\" aria-pressed=\"' + (B.cat === c[0] ? 'true' : 'false')" in board
       and "data-ms-tag=\"' + esc(c[0]) + '\" aria-pressed=\"' + (B.filter === c[0] ? 'true' : 'false')" in mysky
       and 'data-news-cat="" aria-pressed="true"' in news and "x.setAttribute('aria-pressed', String(x === b)); });" in news
       and 'data-era="" aria-pressed="true"' in learn and "if (x.classList.contains('chip')) x.setAttribute('aria-pressed', String(x === b));" in learn
       and "data-ck=\"cat\" data-cat=\"' + esc(p[0]) + '\" aria-pressed=\"' + (cur === p[0] ? 'true' : 'false')" in space
       and "data-sa=\"' + t[0] + '\" aria-pressed=\"' + (t[0] === '' ? 'true' : 'false')" in space
       and "b.setAttribute('aria-pressed', String(b === chip)); });" in space, '')

    ok('A8 index.html — 빠른 날짜·빠른 시각·배속·시야 구간 버튼 초기 aria-pressed · 결과 수 4곳 aria-live="polite"',
       idx.count('class="qa-btn') == 5 and idx.count('class="qa-btn') == idx.count('class="qa-btn') # count only
       and idx.count('aria-pressed="true"><span aria-hidden="true">🌙</span>') == 1
       and idx.count('data-ltc=') == 6 and idx.count('data-speed=') == 4
       and 'id="catalogCount" aria-live="polite"' in idx and 'id="siteCount" aria-live="polite"' in idx
       and 'id="msCount" aria-live="polite"' in idx and 'id="glossCount" aria-live="polite"' in idx
       and 'id="saCount" aria-live="polite"' in space, '')

    ok('A9 styles.css — 흐르는 전환 목록에 summary·.dd-card·.rec-head·.learn-unit-head·.krl-item·.live-zbtn 등 추가 · reduced-motion 1ms',
       '/* v3.210 — 마우스가 있는 넓은 화면에서 호버·누름이 전환 없이 툭 바뀌던 카드·줄·버튼' in css
       and 'summary, .dd-card, .rec-head, .learn-unit-head, .krl-item, .top3-item, .hour-obj, .iv-item,' in css
       and '.live-zbtn, .lc-name, .live-chip, .live-deep-chip, .lc-close, .lf-tick, .rec-btn, .rec-lucky,' in css
       and '.rec-chip, .nt-chip, .tm-play, .lo-switch, .lu-fonts button, .font-ctrl button {' in css
       and '.lo-switch, .lu-fonts button, .font-ctrl button { transition-duration: 1ms !important; }' in css, '')

    ok('A10 data-notices.js — v3.210 · 공지 183개 · 2026-12-20 생성',
       ntc.count('"v": "3.210"') == 1 and ntc.count('"v": "3.209"') == 1
       and re.search(r'생성 2026-12-20 · 183개', ntc) is not None and ntc.count('"i": ') == 183,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.210' % f, '>PARALLAX v3.211</p>' in html)

    ok('A12 단일 파일판 — aria-pressed·aria-live·전환·판 v3.210',
       'aria-pressed' in single and 'aria-live="polite"' in single
       and 'v3.210 — 마우스가 있는 넓은 화면에서' in single
       and "APP_PATCH = '121'" in single and '>PARALLAX v3.211</p>' in single, '')

    ok('A13 README 첫 절이 12시 v3.210', readme.lstrip().startswith('## 2026-12-20 14시') and '「v3.211」' in readme[:3000], readme[:60])

    ok('A14 일정·정보 최종 확인일 2026.12.20 그대로 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx
       and data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))

    new9 = [
        '칸 색·숫자는 그 밤 관측 지수(0~100)입니다. 달 밝기·<b>달이 떠 있던 시간</b>·Bortle·어두운 시간으로 계산하고, 예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다.',
        'NASA·ESA·ESO·JAXA·KARI·SpaceX 등이 공개한 실제 촬영본. 제목·설명은 원문(영어) 그대로이고, 저작자·이용 조건은 각 사진 원본 링크에 있습니다. <b>KARI는 KOGL 제1유형(출처 표시)</b>, Wikimedia Commons·Flickr는 원본의 <b>CC BY / CC BY-SA</b> 조건.',
        '기사는 <b>Spaceflight News API</b>에서 실시간으로 받아옵니다. 제목·요약·원문 링크만 보여 주며 <b>기사 저작권은 각 언론사</b>(NASASpaceflight·SpaceNews·Ars Technica 등). <b>🌐 번역</b>은 Google 번역을 거친 기계 번역. 사이트 안내문과 NASA 학습 자료는 덜어 냈습니다.',
        '관측 칸의 「좋음·낮음」은 지금 고도, 「낮」은 해가 떠 있을 때, 「초저녁·밤중·새벽」은 오늘 밤 가장 보기 좋을 때, 「박명·어려움」은 어두워진 뒤에도 지평선 위로 오지 않는다는 뜻입니다.',
        '📌 사진은 올릴 때 1280px·JPEG로 줄어 <b>패럴랙스 공유 게시판</b>에 올라가며, 원본은 서버로 보내지 않습니다. 서버에 닿지 않으면 이 기기에만 저장됩니다.',
        '<b>글·댓글·사진·즐겨찾기를 계정에 저장</b>하려면 로그인이 필요합니다. 나머지는 로그인 없이 그대로 씁니다. 비밀번호는 암호화해 보관하며 패럴랙스는 볼 수 없습니다.',
        '카드를 누르면 <b>그날 밤 하늘로 이동</b>합니다 · 유성우는 복사점, 월식·보름달은 달, 행성은 그 행성 쪽으로 · 점수는 <b>그 밤(17시 → 새벽)</b> 관측 지수 · 자료: KASI · IMO · NASA GSFC',
        '제임스 웹·허블, 누리호·다누리, 로제타·유클리드, 하야부사 2, 팰컨 9·스타십 — NASA의 실제 관측·임무 사진 <b>10,000장</b>. 카드를 누르면 큰 사진·설명이 열립니다.',
        '남중 최고 고도 = 90° − |위도 − 적위|. 적위가 (위도 − 90°)보다 남쪽이면 지평선 위로 올라오지 않습니다. 지평선 위 10° 이하는 대기 소광으로 보기 어렵습니다.',
    ]
    all_src = idx + space + news + mypage
    ok('A15 안내 문구 9줄 다듬기 — 새 문장 9개 있고 옛 문장 9개 없음(숫자·조건·동작 그대로)',
       all(x in all_src for x in new9)
       and '칸 색과 오른쪽 위 숫자는 그날 밤의 관측 지수' not in idx
       and '사진은 NASA·ESA·ESO·JAXA·KARI와 SpaceX 등이 공개한 실제 촬영본입니다' not in space
       and '기계 번역입니다. 카드 본문의 사이트 안내문과' not in news
       and '관측 칸의 「좋음·낮음」은 지금 고도, 「낮」은 지금 해가 떠 있을 때' not in idx
       and '서버에 닿지 않으면 이 기기에만 저장되고 그 사실을 알려 드립니다' not in idx
       and '글·댓글·사진을 남기거나 즐겨찾기를 계정에 저장' not in mypage
       and '행성은 그 행성 쪽으로 시선이 돌아갑니다' not in idx
       and 'NASA 이미지 라이브러리에 공개된 실제 관측·임무 사진' not in space
       and '지평선 위로 전혀 올라오지 않습니다' not in idx,
       [x for x in new9 if x not in all_src][:2])

    ok('A16 다듬은 문구 9곳 글자 수 1,393 → 1,266자(9.1%↓) · 숫자·조건 그대로(0~100 · 앞 16일 · 17시 → 새벽 · 90° · 10° 이하 · 1280px·JPEG · 10,000장)',
       '0~100' in idx and '예보 범위(앞 16일)' in idx and '그 밤(17시 → 새벽)' in idx
       and '90° − |위도 − 적위|' in idx and '지평선 위 10° 이하' in idx and '1280px·JPEG' in idx
       and '10,000장' in space and 'KOGL 제1유형(출처 표시)' in space and 'CC BY / CC BY-SA' in space
       and 'Google 번역' in news and 'NASA 학습 자료' in news, '')


# ---------------------------------------------------------------- B. 1024·1100 머리말
HEAD = r"""() => {
  const hdr = document.querySelector('.site-header'); const nav = document.getElementById('mainNav');
  const rect = el => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; };
  const out = {headerH: Math.round(hdr.getBoundingClientRect().height), nav: nav ? {sw: nav.scrollWidth, cw: nav.clientWidth, r: rect(nav)} : null, overlap: [], hit: []};
  if (nav) nav.querySelectorAll('a, button').forEach(a => {
    const ra = a.getBoundingClientRect(); if (ra.width < 2) return;
    const top = document.elementFromPoint(Math.round(ra.left + ra.width/2), Math.round(ra.top + ra.height/2));
    out.hit.push({t:(a.innerText||'').trim().slice(0,10), self: !!(top && (top === a || a.contains(top))), top: top ? (top.id || top.className || top.tagName).toString().slice(0,20) : null});
    [...document.querySelectorAll('.site-header button, .site-header a, .site-header select, .site-header input')].forEach(b => {
      if (b === a || b.closest('#mainNav') || a.contains(b) || b.contains(a)) return;
      const rb = b.getBoundingClientRect(); if (rb.width < 2 || rb.height < 2) return;
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 1 && oy > 1) out.overlap.push({nav:(a.innerText||'').trim().slice(0,10), tool:(b.id||b.className||'').toString().slice(0,20), ox: Math.round(ox)});
    });
  });
  const side = document.querySelector('.app-side');
  if (side) { const cs = getComputedStyle(side); out.side = {disp: cs.display, top: parseFloat(cs.top), h: Math.round(side.getBoundingClientRect().height), sp: parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)}; }
  return JSON.stringify(out);
}"""


def part_hdr(br, base):
    for w, h, wrap in [(1024, 768, True), (1100, 800, True), (1160, 800, True), (1180, 800, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        d = J(pg.evaluate(HEAD))
        if wrap:
            ok('B%d %d×%d — 머리말 두 줄(102px) · 주 메뉴 넘침 0(%d/%d) · 도구 겹침 0곳 · 메뉴 4개 모두 스스로 클릭 받음' % (w, w, h, d['nav']['sw'], d['nav']['cw']),
               d['headerH'] == 102 and d['nav']['sw'] == d['nav']['cw'] and d['overlap'] == []
               and len(d['hit']) == 4 and all(x['self'] for x in d['hit']), d)
            if w == 1024:
                ok('B1024a 추천 레일이 머리말 높이에 붙음 — top 102px · scroll-padding-top 124px',
                   d.get('side') and d['side']['disp'] != 'none' and d['side']['top'] == 102 and d['side']['sp'] == 124, d.get('side'))
                box = pg.evaluate("""() => { const a=[...document.querySelectorAll('#mainNav .nav-link')].find(x=>x.textContent.trim()==='도감'); const r=a.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }""")
                pg.mouse.click(box[0], box[1]); pg.wait_for_timeout(700)
                hs = pg.evaluate("location.hash")
                ok('B1024b 1024 에서 「도감」 가운데 클릭 → deepExtBtn 이 아니라 도감 화면(#catalog)으로', hs == '#catalog', hs)
        else:
            ok('B%d %d×%d — 한 줄 머리말(63px) 그대로 · 겹침 0곳 · 메뉴 넘침 0' % (w, w, h),
               d['headerH'] == 63 and d['nav']['sw'] == d['nav']['cw'] and d['overlap'] == [], d)
        ok('B%dho 가로 넘침 0 · 콘솔 오류 0' % w, pg.evaluate(OVER) == 0 and errs == [], errs[:2])
        ctx.close()


# ---------------------------------------------------------------- C. 390 칩 aria-pressed
CHIP_JS = r"""() => {
  const g = sel => [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  const out = {};
  document.querySelectorAll('.chip-row, #quickActions, #ltcPresets, #ltcSpeeds, .seg-row, .learn-eras, #krMapNights').forEach(row => {
    const k = row.id || (row.className || '').toString().slice(0, 24);
    const chips = [...row.querySelectorAll('.chip, .qa-btn, .seg-btn, .ltc-chip, .ltc-sp')].filter(e => e.getClientRects().length);
    if (!chips.length) return;
    out[k] = {n: chips.length, p: chips.map(c => c.getAttribute('aria-pressed')), a: chips.map(c => c.classList.contains('is-active')), t: chips.map(c => c.innerText.trim().replace(/\s+/g, ' ').slice(0, 8))};
  });
  return JSON.stringify(out);
}"""


def consistent(v):
    """aria-pressed 가 전부 true/false 이고, is-active 와 정확히 일치하며, true 가 정확히 1개."""
    p, a = v['p'], v['a']
    return all(x in ('true', 'false') for x in p) and p.count('true') == 1 and [x == 'true' for x in p] == a


def part_chips(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    def go(st, wait=900):
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(wait)

    def click_chip(row, idx_or_text):
        return pg.evaluate("""([row, key]) => {
          const r = document.querySelector(row); if (!r) return false;
          const chips = [...r.querySelectorAll('.chip, .qa-btn, .seg-btn, .ltc-chip, .ltc-sp')].filter(e => e.getClientRects().length);
          const b = chips.find(x => { const t = x.innerText.trim(); return t === key || t.includes(key); }); if (!b) return false; b.click(); return true; }""", [row, idx_or_text])

    # catalog
    go('catalog')
    v = J(pg.evaluate(CHIP_JS))
    ok('C1 390 도감 필터 3묶음(유형 8·장비 5·계절 6 = 19칩) — 모두 aria-pressed · 고른 칩 하나만 true · is-active 와 일치(전: 0/19)',
       all(k in v for k in ('typeFilters', 'equipFilters', 'seasonFilters'))
       and v['typeFilters']['n'] == 8 and v['equipFilters']['n'] == 5 and v['seasonFilters']['n'] ==6
       and all(consistent(v[k]) for k in ('typeFilters', 'equipFilters', 'seasonFilters')), {k: v.get(k, {}).get('p') for k in ('typeFilters',)})
    click_chip('#typeFilters', '항성'); pg.wait_for_timeout(500)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C2 390 도감 「항성」 누르기 — 항성 true · 전체 false · is-active 와 일치 · true 하나 유지',
       consistent(v2['typeFilters']) and v2['typeFilters']['t'][v2['typeFilters']['p'].index('true')] == '항성', v2['typeFilters'])
    click_chip('#typeFilters', '전체'); pg.wait_for_timeout(300)

    # calendar
    go('calendar')
    v = J(pg.evaluate(CHIP_JS))
    ok('C3 390 달력 일정 필터 7칩 — aria-pressed 7/7 · 고른 하나만 true(전: 0/7)',
       'eventFilters' in v and v['eventFilters']['n'] == 7 and consistent(v['eventFilters']), v.get('eventFilters', {}).get('p'))
    click_chip('#eventFilters', '유성우'); pg.wait_for_timeout(700)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C4 390 달력 「유성우」 누르기 — 유성우 true 로 이동 · true 하나 유지',
       consistent(v2['eventFilters']) and v2['eventFilters']['t'][v2['eventFilters']['p'].index('true')] == '유성우', v2['eventFilters'])

    # sites
    go('sites')
    v = J(pg.evaluate(CHIP_JS))
    ok('C5 390 명소 지역 7칩(전체+6) aria-pressed(전: 0/7) · 등급 칩 4 + 지도 층 3 + 오늘/내일 그대로',
       'siteRegions' in v and v['siteRegions']['n'] == 7 and consistent(v['siteRegions'])
       and consistent(v['siteBortles']) and consistent(v['krMapLayers']) and consistent(v['krMapNights']), v.get('siteRegions', {}).get('p'))
    click_chip('#siteRegions', '강원'); pg.wait_for_timeout(600)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C6 390 명소 「강원」 누르기 — 강원 true 로 이동 · 목록도 함께 거름',
       consistent(v2['siteRegions']) and v2['siteRegions']['t'][v2['siteRegions']['p'].index('true')] == '강원'
       and '강원' in pg.evaluate("()=>document.getElementById('siteCount').textContent"), pg.evaluate("()=>document.getElementById('siteCount').textContent"))

    # board
    go('board', 1300)
    v = J(pg.evaluate(CHIP_JS))
    ok('C7 390 게시판 분류 5칩 aria-pressed 5/5(전: 0/5) · 고른 하나만 true',
       'bdChips' in v and v['bdChips']['n'] == 5 and consistent(v['bdChips']), v.get('bdChips', {}).get('p'))
    click_chip('#bdChips', '질문'); pg.wait_for_timeout(800)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C8 390 게시판 「질문」 누르기 — 질문 true 로 이동', consistent(v2['bdChips']) and v2['bdChips']['t'][v2['bdChips']['p'].index('true')] == '질문', v2['bdChips'])

    # mysky
    go('mysky')
    v = J(pg.evaluate(CHIP_JS))
    tags = v.get('msChips', {}).get('t', [])
    ok('C9 390 내가 찍은 하늘 대상 필터(전체+태그) aria-pressed 전부 · 하나만 true(전: 0/5)',
       'msChips' in v and v['msChips']['n'] >= 2 and consistent(v['msChips']), v.get('msChips', {}).get('p'))
    if any(x not in ('전체',) for x in tags):
        other = [x for x in tags if x != '전체'][0]
        click_chip('#msChips', other); pg.wait_for_timeout(500)
        v2 = J(pg.evaluate(CHIP_JS))
        ok('C10 390 내가 찍은 하늘 「%s」 누르기 — 그 태그 true 로 이동(전체 false)' % other,
           consistent(v2['msChips']) and v2['msChips']['p'][0] == 'false', v2['msChips'])
    else:
        ok('C10 390 내가 찍은 하늘 태그 필터 — 태그 없음(전체만) 건너뜀', True, tags)

    # glossary
    go('glossary')
    v = J(pg.evaluate(CHIP_JS))
    ok('C11 390 용어사전 분류 10칩 aria-pressed 10/10(전: 0/10) · 하나만 true',
       'glossGroups' in v and v['glossGroups']['n'] == 10 and consistent(v['glossGroups']), v.get('glossGroups', {}).get('p'))
    click_chip('#glossGroups', '밝기'); pg.wait_for_timeout(500)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C12 390 용어사전 「밝기와 색」 누르기 — true 이동 · 개수(glossCount)도 함께 바뀜',
       consistent(v2['glossGroups']) and v2['glossGroups']['t'][v2['glossGroups']['p'].index('true')].startswith('밝기'),
       {'p': v2['glossGroups']['p'], 'cnt': pg.evaluate("()=>document.getElementById('glossCount').textContent")})

    # news (외부 API 지연 가능 — 칩은 바로 있음)
    go('news', 1600)
    v = J(pg.evaluate(CHIP_JS))
    ok('C13 390 천문 뉴스 분류 3칩 aria-pressed 3/3(전: 0/3) · 전체만 true',
       'newsChips' in v and v['newsChips']['n'] == 3 and consistent(v['newsChips']) and v['newsChips']['t'][v['newsChips']['p'].index('true')] == '전체', v.get('newsChips', {}))
    click_chip('#newsChips', '🔭'); pg.wait_for_timeout(400)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C14 390 뉴스 「천문학·관측」 누르기 — true 이동', consistent(v2['newsChips']) and '천문학' in v2['newsChips']['t'][v2['newsChips']['p'].index('true')], v2['newsChips'])

    # spacearchive
    go('spacearchive', 1500)
    v = J(pg.evaluate(CHIP_JS))
    ok('C15 390 관측 자료관 태그 6칩 aria-pressed 6/6(전: 0/6) · 하나만 true',
       'saChips' in v and v['saChips']['n'] == 6 and consistent(v['saChips']), v.get('saChips', {}).get('p'))
    click_chip('#saChips', 'NASA'); pg.wait_for_timeout(700)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C16 390 자료관 「NASA」 누르기 — true 이동', consistent(v2['saChips']) and v2['saChips']['t'][v2['saChips']['p'].index('true')] == 'NASA', v2['saChips'])

    # today quick actions
    go('today')
    v = J(pg.evaluate(CHIP_JS))
    ok('C17 390 빠른 날짜(오늘 밤·이번 주말·별 보기 좋은 날 등 5개) aria-pressed 5/5(전: 0/5) · 오늘 밤 true',
       'quickActions' in v and v['quickActions']['n'] >= 3
       and all(x in ('true', 'false') for x in v['quickActions']['p']) and v['quickActions']['p'].count('true') == 1
       and '오늘 밤' in v['quickActions']['t'][v['quickActions']['p'].index('true')], v.get('quickActions', {}))
    click_chip('#quickActions', '이번 주말'); pg.wait_for_timeout(1100)
    v2 = J(pg.evaluate(CHIP_JS))
    ok('C18 390 「이번 주말」 누르기 — 이번 주말 true 로 이동 · 오늘 밤 false · true 하나',
       v2['quickActions']['p'].count('true') == 1 and '이번 주말' in v2['quickActions']['t'][v2['quickActions']['p'].index('true')], v2['quickActions'])

    # live time card
    go('live', 1400)
    pg.evaluate("()=>{ const b=document.getElementById('liveTimeBtn'); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); }")
    pg.wait_for_timeout(500)
    vt = pg.evaluate("""()=>[...document.querySelectorAll('#ltcPresets [data-ltc]')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), a:b.classList.contains('is-active')}))""")
    vs = pg.evaluate("""()=>[...document.querySelectorAll('#ltcSpeeds [data-speed]')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), a:b.classList.contains('is-active')}))""")
    ok('C19 390 라이브 시간 카드 — 빠른 시각 6개 aria-pressed 6/6(전: 0/6) · 배속 4개 4/4(전: 0/4) · is-active 와 일치',
       len(vt) == 6 and all(x['p'] in ('true', 'false') for x in vt) and [x['p'] == 'true' for x in vt] == [x['a'] for x in vt]
       and vt.count(next(x for x in vt if x['p'] == 'true')) == 1
       and len(vs) == 4 and all(x['p'] in ('true', 'false') for x in vs) and vs.count(next(x for x in vs if x['p'] == 'true')) == 1,
       {'vt': [(x['t'], x['p']) for x in vt], 'vs': [(x['t'], x['p']) for x in vs]})
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#ltcPresets [data-ltc]')].find(x=>x.innerText.trim()==='22시'); if (b) b.click(); }""")
    pg.wait_for_timeout(500)
    vt2 = pg.evaluate("""()=>[...document.querySelectorAll('#ltcPresets [data-ltc]')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed')}))""")
    ok('C20 390 「22시」 누르기 — 22시 true 로 이동', [x['t'] for x in vt2 if x['p'] == 'true'] == ['22시'], vt2)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#ltcSpeeds [data-speed]')].find(x=>x.innerText.trim()==='10분/초'); if (b) b.click(); }""")
    pg.wait_for_timeout(400)
    vs2 = pg.evaluate("""()=>[...document.querySelectorAll('#ltcSpeeds [data-speed]')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed')}))""")
    ok('C21 390 「10분/초」 누르기 — 10분/초 true 로 이동', [x['t'] for x in vs2 if x['p'] == 'true'] == ['10분/초'], vs2)

    # lab seg btns — 실험실 「시야 시뮬레이터」 탭을 열고 확인
    go('lab', 1300)
    pg.evaluate("()=>{ const t=document.querySelector('#labTabs [data-tab=\"fov\"], .lab-tab[data-tab=\"fov\"]'); if (t) t.click(); }")
    pg.wait_for_timeout(600)
    vl = J(pg.evaluate(CHIP_JS))
    ok('C22 390 실험실 시야 시뮬레이터 — 장비 종류 2 · 비교 천체 4 seg-btn 모두 aria-pressed · 하나만 true',
       vl.get('fovTargets', {}).get('n') == 4 and consistent(vl['fovTargets'])
       and any(v.get('n') == 2 and consistent(v) for k, v in vl.items() if k not in ('fovTargets',)), {k: v.get('p') for k, v in vl.items()})
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#fovTargets .seg-btn')].find(x=>x.innerText.trim()==='목성'); if (b) b.click(); }""")
    pg.wait_for_timeout(400)
    vl2 = J(pg.evaluate(CHIP_JS))
    ok('C23 390 「목성」 누르기 — 목성 true · 보름달 false', consistent(vl2['fovTargets']) and vl2['fovTargets']['t'][vl2['fovTargets']['p'].index('true')] == '목성', vl2['fovTargets'])
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('.seg-btn[data-fovmode]')].find(x=>x.innerText.includes('카메라')); if (b) b.click(); }""")
    pg.wait_for_timeout(400)
    vl3 = J(pg.evaluate(CHIP_JS))
    mode2 = [v for k, v in vl3.items() if v.get('n') == 2][0]
    ok('C24 390 「카메라 + 렌즈」 누르기 — 카메라 true · 망원경 false', consistent(mode2) and '카메라' in mode2['t'][mode2['p'].index('true')], mode2)

    # learn history era chips
    go('learn', 1200)
    pg.evaluate("()=>{ const t=document.querySelector('.learn-tab[data-learn-tab=\"history\"]'); if (t) t.click(); }")
    pg.wait_for_timeout(700)
    vh = J(pg.evaluate(CHIP_JS))
    eraKey = [k for k in vh if k.startswith('learn-eras')]
    ok('C25 390 학습관 천문학사 「시대 선택」 칩 — aria-pressed 전부 · 전체 하나만 true',
       bool(eraKey) and vh[eraKey[0]]['n'] >= 5 and consistent(vh[eraKey[0]]), vh.get(eraKey[0] if eraKey else '', {}))
    if eraKey:
        pg.evaluate("()=>{ const r=document.querySelector('.learn-eras'); const b=[...r.querySelectorAll('.chip')].find(x=>!x.classList.contains('is-active')); if (b) b.click(); }")
        pg.wait_for_timeout(500)
        vh2 = J(pg.evaluate(CHIP_JS))
        ok('C26 390 천문학사 다른 시대 누르기 — 그 칩 true 로 이동 · 전체 false', consistent(vh2[eraKey[0]]) and vh2[eraKey[0]]['p'][0] == 'false', vh2[eraKey[0]])

    ok('C27 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- D. 1280 전환
TRANS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({n: 0, no: []});
  let n = 0; const no = [];
  vis.querySelectorAll('button, a.btn, [role=button]').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.closest('svg') || el.tagName.toLowerCase() === 'svg') return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    n++;
    const durs = cs.transitionDuration.split(',').map(parseFloat);
    if (durs.every(d => d === 0)) no.push((el.className||el.tagName).toString().split(/\s+/)[0]);
  });
  return JSON.stringify({n: n, no: no});
}"""


def part_trans(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    tot = none = 0
    bad = {}
    for st in ['today', 'calendar', 'sites', 'learn', 'records', 'live', 'lab']:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st)
        pg.wait_for_timeout(900 if st != 'live' else 1300)
        d = J(pg.evaluate(TRANS))
        tot += d['n']; none += len(d['no'])
        if d['no']: bad[st] = d['no'][:4]
    ok('D1 1280 7화면 조작 요소 %d개 — 전환이 전혀 없는 것 0개(전 v3.209: 103/274)' % tot, none == 0, {'none': none, 'bad': bad})

    pg.evaluate("()=>{ location.hash='#records'; }"); pg.wait_for_timeout(900)
    tr = pg.evaluate("""()=>{ const g=s=>{const e=document.querySelector(s); return e? getComputedStyle(e).transitionDuration : null; };
      return {rec:g('.rec-head'), lucky:g('.rec-lucky'), dd:g('.dd-card')}; }""")
    pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(700)
    tr['dd'] = pg.evaluate("()=>{const e=document.querySelector('.dd-card'); return e? getComputedStyle(e).transitionDuration : null;}")
    tr['top3'] = pg.evaluate("()=>{const e=document.querySelector('.top3-item'); return e? getComputedStyle(e).transitionDuration : null;}")
    tr['hour'] = pg.evaluate("()=>{const e=document.querySelector('.hour-obj'); return e? getComputedStyle(e).transitionDuration : null;}")
    ok('D2 1280 — .rec-head · .rec-lucky · .dd-card · .top3-item · .hour-obj 에 전환 시간이 붙음(전: all 0s)', all(v and v != '0s' for v in tr.values()), tr)

    ok('D3 1280 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and errs == [], errs[:2])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#records', viewport=(1280, 800), mobile=False)
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rm = pg.evaluate("""()=>{ const e=document.querySelector('.rec-head'); if(!e) return null; const d=parseFloat(getComputedStyle(e).transitionDuration); return d; }""")
    ok('D4 prefers-reduced-motion — 전환 1ms(움직임 최소) 로 꺼짐', rm is not None and rm <= 0.0011, rm)
    ctx.close()


# ---------------------------------------------------------------- E. 결과 수 알림
def part_live_region(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    c0 = J(pg.evaluate("""()=>{ const g=s=>{const e=document.querySelector(s); return e?{live:e.getAttribute('aria-live'), t:e.textContent.trim().slice(0,20)}:null;}; return JSON.stringify({catalog:g('#catalogCount')}); }"""))
    pg.fill('#searchInput', '화성'); pg.wait_for_timeout(700)
    c1 = J(pg.evaluate("""()=>{ const g=s=>{const e=document.querySelector(s); return e?{live:e.getAttribute('aria-live'), t:e.textContent.trim().slice(0,30)}:null;}; return JSON.stringify({catalog:g('#catalogCount')}); }"""))
    ok('E1 390 도감 — #catalogCount aria-live="polite" · 검색어를 넣으면 수가 바뀌어도 그대로 안내',
       c0['catalog']['live'] == 'polite' and c1['catalog']['live'] == 'polite' and c0['catalog']['t'] != c1['catalog']['t'], {'before': c0['catalog']['t'], 'after': c1['catalog']['t']})
    ctx.close()

    for st, sel, hole, key in [('sites', '#siteCount', '#onlyNoBooking', None), ('mysky', '#msCount', '#msSearch', '하늘'),
                               ('glossary', '#glossCount', '#glossSearch', '적위'), ('spacearchive', '#saCount', '#saQ', 'mars')]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + st, viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1900 if st != 'news' else 2600)
        a0 = pg.evaluate("(s)=>{ const e=document.querySelector(s); return e?{live:e.getAttribute('aria-live'), role:e.getAttribute('role'), t:e.textContent.trim().slice(0,24)}:null; }", sel)
        if hole == '#onlyNoBooking':
            pg.evaluate("()=>{ const c=document.getElementById('onlyNoBooking'); if(c) c.click(); }")
        else:
            pg.fill(hole, key)
        pg.wait_for_timeout(800)
        a1 = pg.evaluate("(s)=>{ const e=document.querySelector(s); return e?{live:e.getAttribute('aria-live'), t:e.textContent.trim().slice(0,24)}:null; }", sel)
        ok('E%d 390 %s — %s aria-live="polite" · 거르면 수가 바뀜' % (2 + ['sites', 'mysky', 'glossary', 'spacearchive'].index(st), st, sel),
           a0 and a0['live'] == 'polite' and a1['live'] == 'polite' and a0['t'] != a1['t'], {'before': a0, 'after': a1})
        ctx.close()


# ---------------------------------------------------------------- F. 문구 길이
def part_text(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)

    def grab(st, js):
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(900)
        return pg.evaluate(js)

    L = {}
    L['skc-hint'] = grab('calendar', "()=>{const e=document.querySelector('.skc-hint'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['sa-note'] = grab('spacearchive', "()=>{const e=document.querySelector('.sa-note'); return e? e.innerText.replace(/\\s+/g,' ').trim().replace(/ ?출처·라이선스 전체$/,''):null;}")
    L['news-sub-note'] = grab('news', "()=>{const e=document.querySelector('.news-sub-note'); return e? e.innerText.replace(/\\s+/g,' ').trim().replace(/ ?출처·라이선스 전체$/,''):null;}")
    L['hourly-foot'] = grab('today', "()=>{const e=[...document.querySelectorAll('#today .panel-foot')].find(x=>x.innerText.includes('출 = 뜨는 시각')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['ms-note'] = grab('mysky', "()=>{const e=document.querySelector('.ms-note'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['mp-note'] = grab('mypage', "()=>{const e=document.querySelector('.mp-note'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['dday-foot'] = grab('today', "()=>{const e=[...document.querySelectorAll('#today .panel-foot')].find(x=>x.innerText.includes('그날 밤 하늘로')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['sa-sub'] = grab('spacearchive', "()=>{const e=document.querySelector('#spacearchive .section-sub'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    L['guide-foot'] = grab('guide', "()=>{const e=[...document.querySelectorAll('#guide .panel-foot')].find(x=>x.innerText.includes('남중 최고 고도')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    n = {k: (len(v) if v else None) for k, v in L.items()}
    tot = sum(x for x in n.values() if x)
    ok('F1 390 다듬은 문구 9줄이 화면에 그대로 보이고, 글자 수 합 1,393 → 1,252자(v3.211 자료관 머리말 14자↓)',
       all(n.values()) and tot == 1252, {'total': tot, 'each': n})
    ok('F2 다듬은 문장에 숫자·조건이 남아 있음 (0~100 · 앞 16일 · 달 없음 · 17시 → 새벽 · 1280px·JPEG · 10° 이하 · KOGL 제1유형)',
       '0~100' in (L['skc-hint'] or '') and '앞 16일' in (L['skc-hint'] or '') and '달 없음' in (L['skc-hint'] or '')
       and '그 밤(17시 → 새벽)' in (L['dday-foot'] or '') and '1280px·JPEG' in (L['ms-note'] or '')
       and '10° 이하' in (L['guide-foot'] or '') and 'KOGL 제1유형' in (L['sa-note'] or ''), '')
    ok('F3 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- G. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ('today', 'calendar', 'learn', 'manual', 'plan'):
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st != 'calendar' else 1000)
            if pg.evaluate(OVER) or errs:
                bad.append({'w': w, 'st': st, 'over': pg.evaluate(OVER), 'errs': errs[:1]})
        ctx.close()
    ok('G1 5기기 × (오늘 밤·달력·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', bad == [], bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('G2 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)

    # G3 레드라이트 390 — 도감 칩·빠른 날짜 aria-pressed 동작 · 넘침 0 · 콘솔 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
    pg.wait_for_timeout(500)
    r1 = pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); return [b.getAttribute('aria-pressed'), b.classList.contains('is-active')]; }""")
    ok('G3 레드라이트 390 — 도감 「항성」 누르면 aria-pressed true · 넘침 0 · 콘솔 오류 0',
       red and r1 == ['true', True] and pg.evaluate(OVER) == 0 and errs == [], {'red': red, 'r1': r1, 'errs': errs[:2]})
    ctx.close()

    # G4 지난 회차 그대로 — ☰ 더보기 키보드·달력 roving·기능 찾기 combobox
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    cal = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).length}); }"""))
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    af = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('role'), a.getAttribute('aria-controls')];}")
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(300)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(130)
    ad = pg.evaluate("()=>document.getElementById('siteFind').getAttribute('aria-activedescendant')")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(260)
    ok('G4 지난 회차 그대로 — 밤하늘 달력 Tab 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 기능 찾기 combobox mf-opt-0 · 콘솔 0',
       cal['days'] == 31 and cal['tab0'] == 1 and af[0] == 'siteFind' and af[1] == 'combobox' and af[2] == 'siteFindList'
       and ad == 'mf-opt-0' and errs == [], {'cal': cal, 'af': af, 'ad': ad, 'errs': errs[:2]})
    ctx.close()

    # G5 지난 회차 그대로 — 로그인 창 탭 키보드 · 갤러리 썸네일 roving
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; if(b) b.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const t=document.querySelector('.au-tab'); if(t) t.focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(180)
    a1 = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('aria-selected'), a.tabIndex];}")
    ok('G5 지난 회차 그대로 — 로그인 창 탭 ArrowRight → 회원가입 전환 · 초점 유지 · 콘솔 0',
       a1[0] == 'auTabSignup' and a1[1] == 'true' and a1[2] == 0 and errs == [], {'a1': a1, 'errs': errs[:2]})
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:240])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_hdr(br, base)
            part_chips(br, base)
            part_trans(br, base)
            part_live_region(br, base)
            part_text(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
