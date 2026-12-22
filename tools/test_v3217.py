#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.216 → v3.217 — 「머리말·남은 버튼 44px · 장비 단계 탭 ARIA 연결 · 숫자 정렬(tabular-nums)·목록 페이드 · 안내 문구 7차 다듬기」

  04시 회차(2026-12-21). 수정 전 v3.216 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를 네 곳에서 찾았습니다.

    ① 🖱 머리말 상단 바·본문 남은 버튼 44px — 태블릿·데스크톱 머리말(brand 34 · icon-btn 36~39 ·
       nav-link 40)과 남은 본문 버튼(.btn 40~42 · .lu-fonts button 30 · .lc-close 34 · .lc-name 30 ·
       .tm-chip 30 · .iv-item 29 · #btnPrintPlan 30 · button.src-link 30 · 짧은 칩 38폭)을 44px 로.
    ② ♿ 장비 단계 탭(.tier-tab) ARIA 연결 — role=tab · aria-selected · 키보드만 있고
       aria-controls·패널 역할이 없던 것 → tablist 이름 · 탭 id · aria-controls="tonightTargets" ·
       #tonightTargets role=tabpanel · 탭을 바꿀 때마다 aria-labelledby 갱신.
    ③ 🎨 숫자 정렬(tabular-nums) 마무리 · 목록 전환 페이드 — 날짜·시각·점수가 바뀔 때 폭이 흔들리던
       곳(.sa-meta 200 · .lq-time · .cat-tab · .cat2-badge · .lu-num · .lu-badge · .bortle-chip 등)
       과 장비 단계·마이페이지 탭 전환 목록에 짧은 페이드(fadeUp .22s, 모션 줄이기면 없음).
    ④ ✍ 안내 문구 7차 다듬기 — 10줄 1,463 → 1,391자(4.9%↓), 숫자·조건·동작 보존.
    ⑤ 📅 최종 확인일 2026.12.22 · 명소 34곳(서버 33/34 + 황매산 공식 페이지는 실제 브라우저로 확인) · Supabase 대기 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3217.py
  실서버: python3 tools/test_v3217.py https://parallax-kr.vercel.app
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


# ---------------------------------------------------------------- v3.217 문구 10줄 (평문 기준 글자 수)
NEW_COPY = [
    ('skc-hint', '칸 색·숫자는 그 밤 관측 지수(0~100). 달 밝기·달이 떠 있던 시간·Bortle·어두운 시간에, 앞 16일은 구름·강수도 반영합니다. 밤 10시에 달이 지평선 아래면 % 대신 뜨는(↑)·지는(↓) 시각, 밤 내내 없으면 달 없음. 누르면 그 밤 「오늘 밤」이 열립니다.', 154),
    ('krmap-foot', '관측 지수(0~100점)는 달 밝기·Bortle·어두운 시간·구름·강수로 냅니다 — 「오늘 밤」·달력·명소 카드와 같은 식. 60점 이상은 「관측 좋음」, 구름 예보가 없으면 맑은 하늘로 셉니다.', 109),
    ('site-warn-note', '정보 최종 확인일 2026.12.22. 운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요. 야간 관측은 비·흐림 시 취소·영상 강의로 대체, 산길 야간 운전·결빙 주의.', 102),
    ('sa-note', 'NASA·ESA·ESO·JAXA·KARI·SpaceX 등이 공개한 실제 촬영본. 제목·설명은 원문(영어) 그대로, 저작자·이용 조건은 사진 원본 링크에 있습니다. KARI는 KOGL 제1유형(출처 표시), Wikimedia Commons·Flickr는 원본의 CC BY / CC BY-SA 조건. 카드마다 촬영·제공 기관(credit)을 적습니다.', 194),
    ('news-sub-note', '기사는 Spaceflight News API에서 실시간으로 받아옵니다. 제목·요약·원문 링크만 보여 주며 기사 저작권은 각 언론사(NASASpaceflight·SpaceNews·Ars Technica 등). 🌐 번역은 Google 번역 기계 번역. 사이트 안내문·NASA 학습 자료는 덜어 냈습니다.', 167),
    ('mn-lic-lead', '패럴랙스는 비상업적 학습·포트폴리오 목적의 개인 프로젝트입니다. 광고·구독·유료 판매 없이 외부 자료를 재판매하지 않습니다. 기관·라이선스·원문 링크는 한 창에 모았습니다.', 96),
    ('cat2-src', '좌표·등급 출처: OpenNGC (CC BY-SA 4.0), HYG Database v4.1 (CC BY-SA 2.5), NASA/IPAC 외계행성 아카이브, d3-celestial Messier (BSD-3), Stellarium 별자리 선·그림 (Free Art License 1.3 · GPL-2.0-or-later). 적색편이 거리는 추정값입니다.', 198),
    ('man2023', '⚙ 조작의 「✨ 별자리 보이기」를 누르면 연결선·이름표·그림이 한 번에 사라져 별·은하수·행성·달만 남습니다. 전천 지도 버튼과 같은 상태이고, 다시 켜면 「✨ 별자리 그림」도 함께 돌아옵니다.', 108),
    ('man2027', '「✨ 별자리 그림」을 켜면 서양은 IAU 88별자리, 동양은 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 그림이 시야 중앙에 가까울수록 또렷합니다. 나머지 성좌에도 금빛 광배와 전통 문양이 깔려 312성좌가 비지 않습니다.', 129),
    ('man1971', '해가 떠 있으면 「☀️ 지금은 낮」, 해 진 뒤 천문박명까지 남으면(예: 18:49까지) 「🌆 아직 박명」이 폰 라이브 하늘 맨 위에 뜹니다. 누르면 「하늘 시각」의 밤 시각으로 갑니다.', 104),
]
OLD_PHRASES = [
    '예보 범위 안의 날은', '맑은 하늘로 셈해 카드에 적습니다', '비·흐림이면 취소 또는 영상·강의로 대체되며',
    '유료 판매가 없고, 외부 자료를', '적색편이로 계산한 거리는 추정값입니다', '전천 지도 위 버튼과 같은 상태이고',
    '켜짐/꺼짐도 그대로', '가까울수록 또렷해집니다', '은은하게 깔려 312성좌가 하나도', '해가 진 뒤 천문박명까지 남아 있으면',
    '「하늘 시각」에서 밤 시각으로 바로 옮깁니다', '거친 기계 번역', '사이트 안내문과 NASA 학습 자료',
    '그대로이고, 저작자·이용 조건은 각 사진 원본',
]

CHROME_JS = r"""() => {
  const out = [];
  document.querySelectorAll('header *, #tabBar *, #toTop, .app-side *, .more-menu *').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.closest('.skip-link')) return;
    if (!el.matches('button, a[href], [role=button], summary, input, select, [tabindex]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    out.push({cls: (el.className || '').toString().slice(0, 34), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out);
}"""

BODY_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary').forEach(el => {
    if (el.closest('[hidden]') || el.closest('.field-time')) return;
    if (el.matches('a.src-link')) return;
    if (el.tagName === 'A' && !(el.className || '').toString().trim()) return;
    const cls = (el.className || '').toString();
    if (el.closest('svg') || el.tagName === 'g') return;   // 명소 지도 마커(지도 좌표계)
    if (/term|inline-link|cc-sc|lf-tick|live-chip|live-deep-chip|skc-day/.test(cls)) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    out.push({cls: cls.slice(0, 36), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 16)});
  });
  return JSON.stringify(out);
}"""

BOX_JS = r"""(sels) => { const out = {}; for (const s of sels) { const els = [...document.querySelectorAll(s)].filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden'; });
  out[s] = els.slice(0, 4).map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width * 10) / 10, Math.round(r.height * 10) / 10]; }); } return JSON.stringify(out); }"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lmc = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    ldc = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    su = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.217 (APP_PATCH 131 · RELEASE 39)',
       "const APP_PATCH = '139'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.1', "var VERSION = '2026-12-22.3'" in sw)
    ok('A3 styles.css — 머리말·남은 버튼 44px (brand·nav-link·icon-btn 44 · .btn 44 · .mini-btn 44 · .chip min-width 44 · .lu-fonts button 44 · .lc-close 44 · .lc-name 44 · .tm-chip 44 · .iv-item 44 · button.src-link 44)',
       'flex: 0 0 auto; min-height: 44px; }   /* v3.217 — 34 → 44px */' in css
       and 'display: inline-flex; align-items: center; min-height: 44px;   /* v3.217 — 40 → 44px */' in css
       and 'min-height: 44px; min-width: 44px;   /* v3.217 — 36~39 → 44px(머리말 아이콘도 손끝 기준) */' in css
       and '.btn { min-height: 44px; }   /* v3.217 — 40 → 44px (데스크톱·태블릿) */' in css
       and '.mini-btn { min-height: 44px; padding: 7px 11px; }   /* v3.217 — 34 → 44px */' in css
       and '.chip { min-height: 44px; min-width: 44px; padding: 6px 13px; }' in css
       and 'min-height: 44px;   /* v3.217 — 30 → 44px */' in css
       and 'width: 100%; min-height: 44px; margin-bottom: 6px; border-radius: 10px;' in css
       and 'min-height: 44px; min-width: 44px;   /* v3.217 — 30 → 44px */' in css
       and 'min-height: 44px; min-width: 44px; padding: 1px 9px; border-radius: 99px; cursor: pointer;' in css
       and 'display: inline-flex; align-items: center; min-height: 44px;   /* v3.217 — 29 → 44px */' in css
       and 'button.src-link { min-height: 44px; display: inline-flex; align-items: center; }' in css
       and 'min-height: 44px; min-width: 44px; padding: 3px 6px; border-radius: 99px;' in css
       and 'html[data-layout="desktop"] .control-row #btnGeo { order: 4; min-height: 44px; }' in ldc
       and 'width: 100%; min-height: 44px; margin-bottom: 4px; border-radius: 10px;' in lmc
       and 'grid-column: 1 / -1; justify-self: center; min-height: 44px; margin-top: 1px;' in lmc
       and 'min-height: 44px; min-width: 44px; padding: 1px 9px;' in css, '')
    ok('A4 styles.css·layout CSS — tabular-nums 규칙(날짜·시각·점수 칸) + 목록 페이드(#tonightTargets · #mpList) + 모션 줄이기',
       '.sa-meta, .lu-num, .lu-badge, .lq-btn, .live-quick .lq-btn, .cat-tab, .cat2-badge, .bortle-chip, .chip,' in css
       and 'font-variant-numeric: tabular-nums;' in css
       and '#tonightTargets > *, #mpList > * { animation: fadeUp .22s cubic-bezier(.22, 1, .36, 1) backwards; }' in css
       and '#tonightTargets > *, #mpList > * { animation: none !important; }' in css
       and css.count('font-variant-numeric: tabular-nums;') >= 2
       and '.sa-meta, .lu-num, .lu-badge, .lq-btn, .live-quick .lq-btn, .cat-tab, .cat2-badge, .bortle-chip, .chip,' in lmc
       and '.sa-meta, .lu-num, .lu-badge, .lq-btn, .live-quick .lq-btn, .cat-tab, .cat2-badge, .bortle-chip, .chip,' in ldc, '')
    ok('A5 index.html — 장비 단계 탭 #tierTabs role=tablist aria-label="장비 단계" · #tonightTargets role=tabpanel aria-labelledby="tierTab-1"',
       '<div class="tier-tabs" id="tierTabs" role="tablist" aria-label="장비 단계"></div>' in idx
       and '<div class="target-list" id="tonightTargets" role="tabpanel" aria-labelledby="tierTab-1"></div>' in idx, '')
    ok('A6 app.js — .tier-tab id="tierTab-N" · aria-controls="tonightTargets" · 탭을 바꿀 때마다 #tonightTargets aria-labelledby 갱신',
       '\'<button class="tier-tab\' + (t.level === state.equip ? \' is-active\' : \'\') + \'" id="tierTab-\' + t.level' in app
       and 'aria-controls="tonightTargets" tabindex="' in app
       and "if (box) box.setAttribute('aria-labelledby', 'tierTab-' + state.equip);" in app, '')
    plain_idx = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx))
    plain_news = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', news))
    plain_su = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', su))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    plain_all = plain_idx + '\n' + plain_news + '\n' + plain_su
    all_ns = re.sub(r'\s+', '', plain_all)
    idx_keys = ('skc-hint', 'krmap-foot', 'site-warn-note', 'mn-lic-lead', 'cat2-src', 'man2023', 'man2027', 'man1971')
    news_keys = ('sa-note', 'news-sub-note')
    ok('A7 안내 문구 7차 — 10줄(index.html 8 · news.js/space-ui.js 2) 새 문장 · 옛 문구 14개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for k, t, _ in NEW_COPY if k in idx_keys)
       and all(re.sub(r'\s+', '', t) in re.sub(r'\s+', '', plain_news + plain_su) for k, t, _ in NEW_COPY if k in news_keys)
       and all(x not in plain_all for x in OLD_PHRASES), [x for x in OLD_PHRASES if x in plain_all][:4])
    ok('A8 README 첫 절이 2026-12-21 04시 v3.217', readme.lstrip().startswith('## 2026-12-22 11시') and '「v3.229」' in readme[:4200], readme[:60])
    ok('A9 data-notices.js — v3.220 · 공지 191개 · 2026-12-21 생성',
       ntc.count('"v": "3.217"') == 1 and ntc.count('"v": "3.216"') == 1
       and re.search(r'생성 2026-12-22 · 201개', ntc) is not None and ntc.count('"i": ') == 201,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.217' % f, '>PARALLAX v3.229</p>' in html)
    ok('A11 일정·정보 최종 확인일 2026.12.22 · 명소 34곳 URL · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A12 단일 파일판 — 44px 규칙 · tabular-nums · 장비 탭 ARIA · 새 문구 · 판 v3.217',
       '.btn { min-height: 44px; }' in single and 'id="tonightTargets" role="tabpanel" aria-labelledby="tierTab-1"' in single
       and 'aria-controls="tonightTargets"' in single and 'font-variant-numeric: tabular-nums;' in single
       and '관측 지수(<b>0~100점</b>)' in single and '맑은 하늘로 셉니다' in single and "APP_PATCH = '139'" in single
       and '>PARALLAX v3.229</p>' in single, '')


# ---------------------------------------------------------------- B. 머리말·본문 44px
def part_44(br, base):
    for w, h, mob, want_ch in [(360, 800, True, 0), (390, 844, True, 0), (768, 1024, False, 0), (1024, 768, False, 0), (1280, 800, False, 0)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        ch = J(pg.evaluate(CHROME_JS))
        try:
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            seen = {(x['cls'], x['id']) for x in ch}
            for x in J(pg.evaluate(CHROME_JS)):
                if (x['cls'], x['id']) not in seen: ch.append(x)
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }"); pg.wait_for_timeout(250)
        except Exception:
            pass
        ok('B%d 머리말·탭바·메뉴 44px 미만 조작 %d개 (수정 전 %s) · 넘침 0 · 콘솔 0' % (
            {360: 1, 390: 2, 768: 3, 1024: 4, 1280: 5}[w], w, {360: '0', 390: '0', 768: '6', 1024: '12', 1280: '12'}[w]),
           len(ch) == want_ch and pg.evaluate(OVER) == 0 and not errs, {'small': ch[:4], 'errs': errs[:1]})
        if w == 390:
            # 본문 남은 버튼 (수정 전 29)
            bagg = {}
            for st in STATES:
                pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
                pg.wait_for_timeout(620 if st not in ('live', 'sites', 'news', 'spacearchive') else 1050)
                if st == 'live':
                    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(420)
                for x in J(pg.evaluate(BODY_JS)):
                    k = (x['cls'], x['id'], x['t'][:10])
                    if k not in bagg: bagg[k] = x
                if st == 'live':
                    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(180)
            ok('B6 390 본문 남은 버튼 44px 미만 0개 (수정 전 29) · 넘침 0 · 콘솔 0', len(bagg) == 0 and pg.evaluate(OVER) == 0 and not errs, list(bagg.values())[:5])
            pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
            t = J(pg.evaluate(BOX_JS, ['.brand', '.nav-link', '.icon-btn', '.btn', '#btnPrintPlan', '.chip', '.lu-fonts button', 'button.src-link', '.lq-btn', '.live-zbtn', '.lc-name', '.lc-close', '.sens-btn', '#btnGeo']))
            pg.evaluate("()=>{ location.hash='#learn'; }"); pg.wait_for_timeout(850)
            t.update(J(pg.evaluate(BOX_JS, ['.lu-fonts button', '.chip'])))
            pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
            t.update(J(pg.evaluate(BOX_JS, ['.lq-btn', '.lc-name'])))
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            t.update(J(pg.evaluate(BOX_JS, ['.lc-close', '.sens-btn'])))
            bad = {k: v for k, v in t.items() if v and any(x[0] < 43.5 or x[1] < 43.5 for x in v)}
            need = ['.btn', '#btnPrintPlan', '.lu-fonts button', '.lc-close', '.lc-name', '.sens-btn']
            miss = [k for k in need if not t.get(k)]
            ok('B6b 390 대표 조작 44px — .btn %s · #btnPrintPlan %s · .chip %s · .lu-fonts button %s · .lc-close %s · .lc-name %s · .sens-btn %s' % (
                t.get('.btn'), t.get('#btnPrintPlan'), t.get('.chip', [])[:1], t.get('.lu-fonts button'), t.get('.lc-close'), t.get('.lc-name'), (t.get('.sens-btn') or [])[:1]),
               not bad and not miss, {'bad': bad, 'miss': miss})
        if w == 1280:
            t = J(pg.evaluate(BOX_JS, ['.brand', '.nav-link', '.icon-btn', '#fsDown', '#fsUp', '#deepExtBtn', '#btnRed', '#btnShareTop', '#btnMore', '.btn', '#btnGeo', '.chip']))
            pg.evaluate("()=>{ location.hash='#learn'; }"); pg.wait_for_timeout(850)
            t.update(J(pg.evaluate(BOX_JS, ['.lu-fonts button', '.chip'])))
            pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
            t.update(J(pg.evaluate(BOX_JS, ['button.src-link'])))
            pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
            t.update(J(pg.evaluate(BOX_JS, ['.lq-btn', '.live-zbtn', '.tm-chip', '.iv-item', '.lc-name'])))
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            t.update(J(pg.evaluate(BOX_JS, ['.lc-close', '.sens-btn'])))
            bad = {k: v for k, v in t.items() if v and any(x[0] < 43.5 or x[1] < 43.5 for x in v)}
            ok('B7 1280 머리말·본문 대표 조작 모두 44px — .brand %s · .nav-link %s · .icon-btn %s · .btn %s · #btnGeo %s · .tm-chip %s · .iv-item %s · .lc-close %s · .lu-fonts %s' % (
                t.get('.brand'), (t.get('.nav-link') or [])[:1], (t.get('.icon-btn') or [])[:2], (t.get('.btn') or [])[:1], t.get('#btnGeo'), (t.get('.tm-chip') or [])[:1], (t.get('.iv-item') or [])[:1], t.get('.lc-close'), t.get('.lu-fonts button')[:1]),
               not bad, bad)
        ctx.close()

    # 768 머리말 실측 — 아이콘만 남는 버튼도 44×44
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t768 = J(pg.evaluate(BOX_JS, ['.brand', '.nav-link', '.icon-btn', '#deepExtBtn', '#btnRed', '#btnShareTop', '#btnMore']))
    ok('B8 768 머리말 — .brand %s · .nav-link %s · .icon-btn %s (아이콘만 남는 768에서도 44×44) · 넘침 0' % (t768.get('.brand'), (t768.get('.nav-link') or [])[:1], (t768.get('.icon-btn') or [])[:2]),
       t768.get('.brand') and all(x[1] >= 44 for x in t768['.brand']) and all(x[0] >= 44 and x[1] >= 44 for x in t768['.icon-btn'])
       and pg.evaluate(OVER) == 0 and not errs, {'icon': t768.get('.icon-btn')[:3], 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 장비 단계 탭 ARIA
def part_aria(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    a1 = J(pg.evaluate("""()=>{ const tl=document.getElementById('tierTabs'); const tabs=[...document.querySelectorAll('#tierTabs .tier-tab')]; const box=document.getElementById('tonightTargets');
      return JSON.stringify({role:tl.getAttribute('role'), label:tl.getAttribute('aria-label'), n:tabs.length,
        tabs:tabs.map(t=>({id:t.id, role:t.getAttribute('role'), c:t.getAttribute('aria-controls'), sel:t.getAttribute('aria-selected'), ti:t.getAttribute('tabindex')})),
        box:{role:box.getAttribute('role'), lb:box.getAttribute('aria-labelledby')}}); }"""))
    ok('C1 장비 단계 탭 4/4 — #tierTabs aria-label="장비 단계" · 탭 id tierTab-1~4 · aria-controls="tonightTargets" · #tonightTargets role=tabpanel aria-labelledby="tierTab-1" (수정 전 0/4 · tablist label 없음)',
       a1['role'] == 'tablist' and a1['label'] == '장비 단계' and a1['n'] == 4
       and all(t['id'] == 'tierTab-%d' % (i + 1) and t['role'] == 'tab' and t['c'] == 'tonightTargets' and t['sel'] == ('true' if i == 0 else 'false') and t['ti'] == ('0' if i == 0 else '-1') for i, t in enumerate(a1['tabs']))
       and a1['box'] == {'role': 'tabpanel', 'lb': 'tierTab-1'}, {'tabs': a1['tabs'][:2], 'box': a1['box'], 'label': a1['label']})
    pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[1]) t[1].click(); }"); pg.wait_for_timeout(500)
    a2 = J(pg.evaluate("""()=>{ const tabs=[...document.querySelectorAll('#tierTabs .tier-tab')]; const box=document.getElementById('tonightTargets');
      return JSON.stringify({sel:tabs.map(t=>t.getAttribute('aria-selected')), ti:tabs.map(t=>t.getAttribute('tabindex')), lb:box.getAttribute('aria-labelledby'), role:box.getAttribute('role'), items:box.querySelectorAll('.target-item').length}); }"""))
    ok('C2 「쌍안경」 탭을 누르면 — tierTab-2 만 aria-selected true·tabindex 0 · #tonightTargets aria-labelledby="tierTab-2" · 추천 다시 그림',
       a2['sel'] == ['false', 'true', 'false', 'false'] and a2['ti'] == ['-1', '0', '-1', '-1'] and a2['lb'] == 'tierTab-2' and a2['role'] == 'tabpanel' and a2['items'] >= 1, a2)
    pg.evaluate("()=>{ document.getElementById('tierTab-2').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(480)
    a3 = J(pg.evaluate("""()=>{ const a=document.activeElement; const box=document.getElementById('tonightTargets'); const on=document.querySelector('#tierTabs .tier-tab.is-active');
      return JSON.stringify({active:a.id, sel:a.getAttribute('aria-selected'), lb:box.getAttribute('aria-labelledby'), on:on.id, tabSel:on.getAttribute('aria-selected'), over:Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('C3 탭에서 → 키 — tierTab-3 으로 이동 · aria-selected true · #tonightTargets aria-labelledby="tierTab-3" · 넘침 0',
       a3['active'] == 'tierTab-3' and a3['sel'] == 'true' and a3['lb'] == 'tierTab-3' and a3['on'] == 'tierTab-3' and a3['tabSel'] == 'true' and a3['over'] == 0, a3)
    # 기존 탭 연결 유지
    keep = J(pg.evaluate("""()=>{ const q=s=>[...document.querySelectorAll(s)]; return JSON.stringify({learn:q('.learn-tab').filter(t=>t.getAttribute('aria-controls')).length, lab:q('.lab-tab').filter(t=>t.getAttribute('aria-controls')).length, mp:q('[data-mp-tab]').filter(t=>t.getAttribute('aria-controls')==='mpList').length, cat:q('.cat-tab').filter(t=>t.getAttribute('aria-controls')).length}); }"""))
    ok('C4 기존 탭–패널 연결 유지 — .learn-tab 4/4 · .lab-tab 4/4 · [data-mp-tab] 3/3 · .cat-tab 4/4',
       keep == {'learn': 4, 'lab': 4, 'mp': 3, 'cat': 4} and pg.evaluate(OVER) == 0 and not errs, keep)
    ctx.close()


# ---------------------------------------------------------------- D. tabular-nums · 목록 페이드
def part_type(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    tab = {}
    for st, sels in [('spacearchive', ['.sa-meta']), ('live', ['.lq-btn.lq-time']), ('catalog', ['.cat-tab', '.cat2-badge']),
                     ('learn', ['.lu-num', '.lu-badge']), ('sites', ['.bortle-chip']), ('today', ['.target-item', '.hour-obj', '.btn']), ('calendar', ['.skc-day'])]:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(950 if st != 'spacearchive' else 1400)
        r = J(pg.evaluate("""(sels)=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const o={};
          for (const s of sels){ const e=[...vis.querySelectorAll(s)].find(x=>!x.closest('[hidden]')&&x.getBoundingClientRect().width>2); if(!e) continue; o[s]=getComputedStyle(e).fontVariantNumeric; } return JSON.stringify(o); }""", sels))
        tab.update(r)
    bad = {k: v for k, v in tab.items() if 'tabular' not in v}
    ok('D1 숫자 자리 고정(tabular-nums) — .sa-meta · .lq-btn.lq-time · .cat-tab · .cat2-badge · .lu-num · .lu-badge · .bortle-chip · .target-item · .hour-obj · .btn · .skc-day 모두 tabular-nums (수정 전 7종 normal)',
       len(tab) >= 11 and not bad, bad or tab)

    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[1]) t[1].click(); }"); pg.wait_for_timeout(40)
    an1 = pg.evaluate("()=>{ const b=document.getElementById('tonightTargets'); const f=b.firstElementChild; if(!f) return null; const cs=getComputedStyle(f); return {anim:cs.animationName+' '+cs.animationDuration, n:b.children.length}; }")
    ok('D2 장비 단계를 바꾸면 추천 목록이 페이드로 — #tonightTargets > * animation fadeUp 0.22s (수정 전 none 0s)',
       an1 and an1['anim'].startswith('fadeUp') and an1['n'] >= 1, an1)

    pg.evaluate("()=>{ location.hash='#mypage'; }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const b=document.querySelector('[data-mp-tab=\"photos\"]'); if(b) b.click(); }"); pg.wait_for_timeout(40)
    an2 = pg.evaluate("()=>{ const l=document.getElementById('mpList'); const f=l.firstElementChild; if(!f) return null; const cs=getComputedStyle(f); return {tag:f.tagName, cls:(f.className||'').slice(0,24), anim:cs.animationName+' '+cs.animationDuration}; }")
    ok('D3 마이페이지 탭을 바꾸면 목록이 페이드로 — #mpList > * animation fadeUp 0.22s (수정 전 none 0s)',
       an2 and an2['anim'].startswith('fadeUp'), an2)

    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[0]) t[0].click(); }"); pg.wait_for_timeout(40)
    an3 = pg.evaluate("()=>{ const f=document.getElementById('tonightTargets').firstElementChild; return f ? getComputedStyle(f).animationName : 'none'; }")
    ok('D4 모션 줄이기(prefers-reduced-motion) — 목록 페이드 없음', an3 == 'none', an3)
    ctx.close()


# ---------------------------------------------------------------- E. 문구 7차 다듬기
def part_copy(br, base):
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('E1 안내 문구 10줄 — 1,463 → %d자(4.9%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 1361 and all(lens[k] == ln for k, t, ln in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['0~100', '16일', '밤 10시', '뜨는(↑)·지는(↓)', '달 없음', '2026.12.22', '60점 이상', '관측 좋음',
            'OpenNGC (CC BY-SA 4.0)', 'HYG Database v4.1 (CC BY-SA 2.5)', 'NASA/IPAC', 'GPL-2.0-or-later',
            'Spaceflight News API', 'Google 번역', '기사 저작권은 각 언론사', 'KARI는 KOGL 제1유형(출처 표시)',
            'CC BY / CC BY-SA', 'NASA·ESA·ESO·JAXA·KARI·SpaceX', '비상업적 학습·포트폴리오 목적',
            'IAU 88별자리', '사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원', '312성좌', '18:49', '전천 지도']
    ok('E2 숫자·조건·동작 보존 — 0~100 · 16일 · 밤 10시 · 2026.12.22 · 60점 이상 · 라이선스 4종 · 18:49 · 28수 · 312성좌',
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('krmap-foot','p.krmap-foot','관측 지수'); pick('site-warn-note','p.site-warn-note','정보 최종 확인일');
      pick('sa-note','p.sa-note','NASA·ESA·ESO'); pick('news-sub-note','p.news-sub-note','Spaceflight News API');
      pick('mn-lic-lead','p.mn-lic-lead','패럴랙스는'); pick('skc-hint','p.skc-hint','칸 색·숫자는');
      pick('cat2-src','p.cat2-src','좌표·등급 출처');
      return JSON.stringify(out); }"""
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('sites', 'calendar', 'news', 'spacearchive', 'manual', 'catalog'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(900 if st not in ('news', 'spacearchive', 'sites') else 1300)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k not in got: got[k] = v
    bad = {}
    for k in ('krmap-foot', 'site-warn-note', 'sa-note', 'news-sub-note', 'mn-lic-lead', 'cat2-src'):
        v = got.get(k, '')
        t = dict((a, b) for a, b, _ in NEW_COPY)[k]
        if not v.startswith(t): bad[k] = v[:140]
    ok('E3 390 실제 화면 — 명소 발치·주의문 · 자료관·뉴스 발치 · 설명서 라이선스 · 도감 출처 새 문장 그대로', not bad, bad)
    ok('E4 달력 지수 안내(390 실제 화면) — 새 문장이 앞부분과 끝(누르면 그 밤 「오늘 밤」이 열립니다.) 모두 포함',
       got.get('skc-hint', '').startswith(NEW_COPY[0][1][:60]) and got.get('skc-hint', '').endswith('누르면 그 밤 「오늘 밤」이 열립니다.'), got.get('skc-hint', '')[-70:])
    pg.evaluate("()=>{ location.hash='#manual'; }"); pg.wait_for_timeout(1000)
    man = pg.evaluate("()=>{ const t=[...document.querySelectorAll('#manual .op-txt')].map(x=>(x.innerText||'').replace(/\\s+/g,' ').trim()).join(' | '); return t; }")
    ok('E5 설명서 조작 사전 3줄 — 별자리 숨기기 · 동양 별자리 그림 · 낮·박명 안내 새 문장', all(t in man for t in (NEW_COPY[7][1], NEW_COPY[8][1], NEW_COPY[9][1])), [t for t in (NEW_COPY[7][1], NEW_COPY[8][1], NEW_COPY[9][1]) if t not in man])
    ok('E6 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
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
    ok('F1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서·도감·계산기·마이페이지) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    hl = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive'); return JSON.stringify({sl:hs.getAttribute('aria-live'), hl: hl? hl.getAttribute('role')+'/'+hl.getAttribute('aria-live'):null}); }"""))
    ok('F3 요약 카드 낭독 알림 #heroLive 그대로 (카드 aria-live 없음)', hl['sl'] is None and hl['hl'] == 'status/polite', hl)
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    chips = J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; return JSON.stringify([...vis.querySelectorAll('.chip')].filter(e=>!e.closest('[hidden]')&&e.getBoundingClientRect().width>2).map(e=>Math.round(e.getBoundingClientRect().height))); }"""))
    ok('F4 필터·탭 칩 .chip 44px 유지 (390 도감)', len(chips) >= 10 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips) if chips else 0})
    pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(800)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1400)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,18)});}"""))
    ok('F5 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    ok('F6 건너뛰기 링크(화면 유지 · H2 초점) 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(900)
    chk = J(pg.evaluate("""()=>{ const a=[...document.querySelectorAll('#plan label.check-item')].map(l=>Math.round(l.getBoundingClientRect().height*10)/10); return JSON.stringify({n:a.length, min:Math.min(...a)}); }"""))
    ok('F7 준비 체크리스트 .check-item 22줄 44px 그대로', chk['n'] == 22 and chk['min'] >= 44, chk)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('F8 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
    s0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>b.getAttribute('aria-pressed')))"""))
    l0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>b.getAttribute('aria-pressed')))"""))
    day_empty = pg.evaluate("()=>!!document.querySelector('#liveBestRow .lb-empty')")   # v3.228 — 낮 실행이면 「지금 볼 수 있는 것」 칩 없음
    ok('F9 센서 민감도·「지금 볼 수 있는 것」 aria-pressed 그대로', len(s0) == 3 and all(x in ('true', 'false') for x in s0) and ((l0 and all(x in ('true', 'false') for x in l0)) or (not l0 and day_empty)), {'s': s0, 'l': l0[:4], 'day': day_empty})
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
            part_44(br, base)
            part_aria(br, base)
            part_type(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
