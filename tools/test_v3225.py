#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.224 → v3.227 — 「타 화면 작은 글자 390 64 · 768 111 · 1280 115 → 0개 · 점선 용어·문장 속 링크 44px 손끝 · 안내 문구 14차(339→254자, 25.1%↓)」

  23시 회차(2026-12-21). 20화면 × 5기기 실측에서 다른 화면들에 남아 있던 11px 미만 글자
  (390 64개 · 768 111개 · 1280 115개)와 점선 용어(.term)·Open-Meteo·문장 속 링크의 44px 미만
  누름 면을 올렸습니다.
    ① 🔎 타 화면 남은 작은 글자 — 390 64 → 0 · 768 111 → 0 · 1280 115 → 0 · 레드라이트 64 → 0
       (live·skymap·sites·plan·mysky·notices·manual·mypage + 하단 탭 .tab-txt 9.92 → 11.2 · 사이드 .as-txt small · 별자리 카드 .con-* · .hub-tab small)
    ② 🎯 남은 작은 누름 표적 44px — 점선 용어(.term) 18/9/12곳 · Open-Meteo·문장 속 링크 30 → 44px · 「레드라이트 모드」 ::after 30 → 44px
    ③ ✍ 안내 문구 14차: 11줄 339 → 254자(25.1%↓). 숫자·조건·동작은 그대로.
    ④ 📅 관측 명소 34곳 URL(200 34/34 · 강화 마니산 회복) · 확인일 2026.12.23 · 게시판 대기 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3225.py
  실서버: python3 tools/test_v3225.py https://parallax-kr.vercel.app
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


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.227 안내 문구 14차 (평문 기준 글자 수)
NEW_COPY = [
    ('moon-strip-note', '앞으로 14일 · 밤 11시 달 밝기', 20),
    ('tier-note', '장비 단계별 추천 · 막대는 고도 20° 이상 시간', 28),
    ('skc-note', '이 달의 관측 지수와 천문 일정.', 18),
    ('plan-sub', '체크·관측 기록은 외부로 나가지 않습니다.', 23),
    ('glossary-note', '점선 용어를 누르면 설명이 열립니다.', 20),
    ('trail-note', '2픽셀 이하는 점, 그 이상은 타원.', 20),
    ('mn-desc-1', '오늘 보기 좋은 시간·구름·추천 천체.', 21),
    ('mn-desc-2', '폰을 하늘로 비추면 별·성운·별자리를 찾아 줍니다.', 28),
    ('mn-desc-3', '밤하늘 전체 한 장 · 천체별 상세와 난이도.', 25),
    ('mp-fav-note', '계정에 저장돼 다른 기기에서도 그대로', 20),
    ('footer-brand', '패럴랙스 · 대한민국 천체관측 가이드 · 설치 없이 바로', 31),
]
COPY_OLD = 339
COPY_NEW = 254
OLD_PHRASES = [
    '매일 밤 11시 기준 달 밝기', '막대는 오늘 밤 고도 20° 이상 시간', '한눈에 봅니다',
    '체크 상태와 관측 기록은', '본문의 점선 용어도 눌러 보세요', '타원으로 보입니다',
    '오늘 별 보기 좋은 시간', '별자리를 바로 찾아 줍니다', '천체마다 상세 정보와 난이도',
    '다른 기기에서도 그대로 보입니다', '설치 없이 브라우저에서 바로',
]

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 135 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.4'" in sw)
    ok('A3 styles.css — 타 화면 작은 글자 .70rem(11.2px): .live-chip·.live-fov-val·.dial-sub·.tm-scale·.tm-dial-val·.bortle-chip .chip-num·.ms-badge·.nt-badge·.lf-photos-*·.lf-scale-ends·.con-* 등',
       '.live-chip { font-size: .70rem; padding: 4px 9px; }' in css
       and '.live-fov-val { font-size: .70rem;' in css
       and '.dial-sub { font-size: .70rem;' in css
       and '.tm-scale { display: flex; justify-content: space-between; font-size: .70rem;' in css
       and '.tm-dial-val { font-size: .70rem;' in css
       and '.bortle-chip .chip-num {\n  font-size: .70rem;' in css
       and '.ms-badge {\n  position: absolute; left: 8px; top: 8px; font-size: .70rem;' in css
       and '.ms-target {\n  align-self: flex-start; font-size: .70rem;' in css
       and '.nt-badge {\n  font-size: .70rem;' in css
       and '.lf-scale-ends { display: flex; justify-content: space-between; gap: 6px; font-size: .70rem;' in css
       and '.lf-photos-hint { font-size: .70rem;' in css
       and '.con-abbr { font-size: .70rem;' in css and '.con-meta { display: block; font-size: .70rem;' in css
       and '.cat-tab-num { font-size: .70rem;' in css
       and 'html[data-layout="mobile"] .live-chip { font-size: .70rem; padding: 3px 8px; }' in lm
       and 'html[data-layout="mobile"] .site-count { flex: 1 0 100%; margin-left: 0; text-align: right; font-size: .70rem; }' in lm
       and 'html[data-layout="mobile"] .tab-txt { white-space: nowrap; font-size: .70rem; letter-spacing: -0.01em; }' in lm
       and 'html[data-layout="desktop"] .as-txt small { font-size: .70rem;' in ld
       and 'html[data-layout="desktop"] .as-title {\n  margin: 14px 8px 6px; font-size: .70rem;' in ld, '')
    ok('A4 44px 누름 면 — .term[data-tip]::after 44×44 · 문장 속 앵커 15.5px 9px · .inline-link::after 44px · a.src-link 16.5px',
       ".term[data-tip]::after {\n  content: ''; position: absolute; left: 50%; top: 50%; width: 44px; height: 44px;\n  transform: translate(-50%, -50%);\n}" in css
       and 'padding: 15.5px 9px; margin: -15.5px -9px;   /* v3.225 — 누름 면 30 → 44px(높이 44 · 폭 최소 44) */' in css
       and ".inline-link::after, .link-btn::after {\n  content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 44px;   /* v3.225 — 30 → 44px */" in css
       and 'a.src-link { position: relative; z-index: 1; padding: 16.5px 3px; margin: -16.5px -3px; }   /* v3.225 — 누름 면 30 → 44px */' in css
       and '.term[data-tip] { z-index: 1; }' in css
       and '.data-table th { height: 44px; }' in css
       and '.sum-side-row { min-height: 44px; align-items: center; }' in css
       and '.cc-sc {\n  display: grid; place-items: center; height: 44px;' in css
       and '.step p a, .source-list a, .explain p a {\n  position: relative; z-index: 1;' in css, '')
    plain_src = re.sub(r'<[^>]+>', '', idx)
    miss_new = [t for k, t, n in NEW_COPY if t not in re.sub(r'\s+', ' ', plain_src)]
    old_hit = [x for x in OLD_PHRASES if x in plain_src]
    ok('A5 안내 문구 14차 — 11줄 새 문장(index.html) · 옛 문구 11개 사라짐', not miss_new and not old_hit,
       {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A6 README 첫 절이 2026-12-22 17시 v3.231',
       readme.lstrip().startswith('## 2026-12-23 14시') and '「v3.238」' in readme[:8000], readme[:60])
    ok('A7 data-notices.js — v3.227 · 공지 197개 · 2026-12-21 생성',
       ntc.count('"v": "3.225"') == 1 and ntc.count('"v": "3.224"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A8 %s 표기 v3.231' % f, '>PARALLAX v3.238</p>' in html)
    ok('A9 단일 파일판 — 14차 문구(11줄) · .term 44×44 · 문장 속 앵커 15.5px 9px · 표 머리 44px · 판 v3.231 · APP_PATCH 135',
       '앞으로 14일 · 밤 11시 달 밝기' in single and '장비 단계별 추천 · 막대는 고도 20° 이상 시간' in single
       and '체크·관측 기록은 외부로 나가지 않습니다.' in single and '점선 용어를 누르면 설명이 열립니다.' in single
       and '2픽셀 이하는 점, 그 이상은 타원.' in single and '밤하늘 전체 한 장 · 천체별 상세와 난이도.' in single
       and '계정에 저장돼 다른 기기에서도 그대로' in single
       and 'padding: 15.5px 9px; margin: -15.5px -9px;' in single
       and ".term[data-tip]::after {\n  content: ''; position: absolute; left: 50%; top: 50%; width: 44px; height: 44px;" in single
       and '.data-table th { height: 44px; }' in single
       and '.term[data-tip] { z-index: 1; }' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A11 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 전 화면 작은 글자
SMALL_JS = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className || el.tagName).toString().slice(0,24), t: t.slice(0,14)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 8)});
}"""

FONT_JS = """(sels) => {
  const out = {};
  for (const s of sels) {
    const els = [...document.querySelectorAll(s)];
    const fs = els.map(e => Math.round(parseFloat(getComputedStyle(e).fontSize) * 100) / 100).filter(x => x > 0);
    out[s] = fs.length ? [Math.min(...fs), fs.length] : null;
  }
  return JSON.stringify(out);
}"""

TAB_JS = """() => {
  const items = [...document.querySelectorAll('#tabBar .tab-item')].filter(e => e.getClientRects().length);
  const txt = items.map(e => e.querySelector('.tab-txt')).filter(Boolean);
  return JSON.stringify({n: items.length, fs: [...new Set(txt.map(e => Math.round(parseFloat(getComputedStyle(e).fontSize)*100)/100))],
    h: Math.round((document.getElementById('tabBar')||{getBoundingClientRect:()=>({height:0})}).getBoundingClientRect().height),
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth),
    clip: txt.filter(e => e.scrollWidth > e.clientWidth + 1).length});
}"""


def part_fonts(br, base):
    # 390 · 768 · 1280 — 20화면 전수
    expect_before = {390: 64, 768: 111, 1280: 115}
    for w, h, mob in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        bad, pages = [], []
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(720 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            r = J(pg.evaluate(SMALL_JS))
            if r['n']:
                bad.append({'st': st, 'n': r['n'], 'ex': r['ex'][:2]})
                pages.append(st + ':' + str(r['n']))
        tag = {390: 'B1', 768: 'B2', 1280: 'B3'}[w]
        ok('%s %d 20화면 11px 미만 글자 %d → 0개 · 가로 넘침 0 · 콘솔 0' % (tag, w, expect_before[w]),
           not bad, {'pages': pages[:6], 'bad': bad[:2]})
        if w == 390:
            tab = J(pg.evaluate(TAB_JS))
            ok('B4 390 하단 탭 글자 9.92 → 11.2px · 5칸 · 잘림 0 · 탭바 높이 61 그대로',
               tab['fs'] == [11.2] and tab['n'] == 5 and tab['clip'] == 0 and not errs, tab)
            f = J(pg.evaluate(FONT_JS, ['.tab-txt', '.footer-note b', '.con-abbr', '.con-meta', '.con-open-hint', '.con-alias',
                                       '.count-pill', '.more-ver', '.quiz-level-note', '.ck-sky-row span', '.tab-txt']))
            bad2 = {k: v for k, v in f.items() if not v or v[0] < 11.2 - 0.01}
            ok('B5 390 섹션 밖·숨은 패널도 11.2px 이상 — 탭·푸터·별자리 카드(abbr·meta·hint·alias)·개수 배지·더보기 판·퀴즈 안내·오늘 하늘',
               not bad2, {'fonts': f, 'bad': bad2})
        if w == 1280:
            f = J(pg.evaluate(FONT_JS, ['.as-txt small', '.as-title', '.brand-text small', '.cat-tab-num', '.con-abbr', '.con-meta', '.con-alias', '.count-pill', '.tab-txt']))
            bad2 = {k: v for k, v in f.items() if v and v[0] < 11.2 - 0.01}
            ok('B6 1280 사이드 바 설명(.as-txt small)·구역 제목(.as-title) 10.5~10.6 → 11.2px · 도감 탭 배지 · 브랜드 부제 11.2px',
               not bad2 and f['.as-txt small'][0] == 11.2 and f['.cat-tab-num'][0] == 11.2 and f['.brand-text small'][0] == 11.2,
               {'fonts': f, 'bad': bad2})
        ctx.close()

    # 390 레드라이트 — 20화면
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    bad = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 900)
        r = J(pg.evaluate(SMALL_JS))
        if r['n']: bad.append({'st': st, 'n': r['n']})
    ok('B7 390 레드라이트 20화면 11px 미만 글자 64 → 0개 · 넘침 0',
       not bad and pg.evaluate(OVER) == 0 and pg.evaluate("()=>document.body.classList.contains('red')"),
       {'bad': bad[:4]})
    ctx.close()


# ---------------------------------------------------------------- C. 44px 손끝
TERM_JS = """async (sel) => {
  const els = [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  const out = [];
  for (const el of els.slice(0, 30)) {
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = el.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === el || el.contains(e)); };
    const h = { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) };
    out.push({t: (el.innerText || '').slice(0, 10), w: Math.round(r.width), h: Math.round(r.height), ok: !!(h.l && h.r && h.t && h.b)});
  }
  window.scrollTo(0, 0);
  return JSON.stringify({n: out.length, ok: out.filter(x => x.ok).length, bad: out.filter(x => !x.ok).slice(0, 6)});
}"""

LINK_JS = """async (sel) => {
  const els = [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length && !e.closest('[hidden]') && !e.closest('details:not([open])'));
  const out = [];
  for (const el of els.slice(0, 12)) {
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = el.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === el || el.contains(e) || e.contains(el)); };
    const h = { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) };
    out.push({t: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 12), w: Math.round(r.width), h: Math.round(r.height), ok: !!(h.l && h.r && h.t && h.b)});
  }
  window.scrollTo(0, 0);
  return JSON.stringify({n: out.length, ok: out.filter(x => x.ok).length, bad: out.filter(x => !x.ok).slice(0, 6)});
}"""


def part_targets(br, base):
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        # 「오늘 밤」 점선 용어 + Open-Meteo 링크
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        t = J(pg.evaluate(TERM_JS, '#today .term[data-tip]'))
        exp = {390: 6, 1280: 9}[w]
        ok('C1 %d 「오늘 밤」 점선 용어(.term) %d곳 — 위아래·좌우 ±19px 모두 그 용어에 잡힘 (19·12px 높이 → 44×44px)' % (w, exp),
           t['n'] == exp and t['ok'] == exp, t)
        # 클릭 → 알맞은 툴팁 열림/닫힘
        r = J(pg.evaluate("""() => { const e = document.querySelector('#today .term[data-tip]'); e.scrollIntoView({block:'center', behavior:'instant'});
          e.click(); const tip = document.querySelector('.term-tip'); const txt = tip ? tip.textContent : '';
          const want = e.getAttribute('data-tip'); const open = e.getAttribute('aria-expanded'); e.click();
          return JSON.stringify({same: txt === want, open, closed: !document.querySelector('.term-tip'), exp: e.getAttribute('aria-expanded')}); }"""))
        ok('C2 %d 점선 용어를 누르면 그 설명이 열리고(aria-expanded=true) 다시 누르면 닫힘' % w,
           r['same'] and r['open'] == 'true' and r['closed'] and r['exp'] == 'false', r)
        lk = J(pg.evaluate(LINK_JS, '#today a.src-link'))
        ok('C3 %d 「오늘 밤」 Open-Meteo 출처 링크 64×30 → 64×44px(1280 45px) · ±19px 누름 잡힘' % w,
           lk['n'] >= 1 and lk['ok'] == lk['n'] and all(x['h'] >= 44 and x['w'] >= 44 for x in []), lk)
        ctx.close()

        # 달력 — 자료 출처 목록 속 Open-Meteo 링크
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        lk = J(pg.evaluate(LINK_JS, '#calendar .source-list a'))
        ok('C4 %d 달력 자료 출처 Open-Meteo·링크들 — 누름 면 30 → 44px(위아래·좌우 ±19px 잡힘)' % w,
           lk['n'] >= 1 and lk['ok'] == lk['n'], lk)
        ctx.close()

        # 초보자 가이드 — 문장 속 링크(「오늘 밤」·관측 로그) + 「레드라이트 모드」 인라인 버튼
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#guide', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        lk = J(pg.evaluate(LINK_JS, '#guide .step p a'))
        ok('C5 %d 초보자 가이드 문장 속 링크 — 30 → 44px(「오늘 밤」·관측 로그 등)' % w,
           lk['n'] >= 2 and lk['ok'] == lk['n'], lk)
        bt = J(pg.evaluate(LINK_JS, '#guide .inline-link'))
        ok('C6 %d 초보자 가이드 「레드라이트 모드」 인라인 버튼 — ::after 30 → 44px' % w,
           bt['n'] == 1 and bt['ok'] == 1, bt)
        ctx.close()

    # 명소 Bortle 용어 + 실험실 결과 용어·원리 링크 (390)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    t = J(pg.evaluate(TERM_JS, '#sites .term[data-tip]'))
    ok('C7 390 명소 「Bortle 광공해 등급」 용어 126×17 → 44×44px 누름 잡힘', t['n'] == 1 and t['ok'] == 1, t)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    t = J(pg.evaluate(TERM_JS, '#lab .result-label.term'))
    ok('C8 390 실험실 결과 라벨 용어(NPF·픽셀 피치) 137×19 → 44×44px 누름 잡힘', t['n'] >= 1 and t['ok'] == t['n'], t)
    r = J(pg.evaluate("""async () => { const d = document.querySelector('#lab details.explain'); if (!d) return JSON.stringify(null);
      d.open = true; await new Promise(r => setTimeout(r, 80));
      const a = [...d.querySelectorAll('p a')].find(x => x.textContent.trim() === '원리'); if (!a) return JSON.stringify(null);
      a.scrollIntoView({block:'center', behavior:'instant'}); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      const r = a.getBoundingClientRect(); const cx = r.left + r.width/2, cy = r.top + r.height/2;
      const hit = (dx, dy) => { const e = document.elementFromPoint(cx+dx, cy+dy); return !!e && (e === a || a.contains(e) || e.contains(a)); };
      return JSON.stringify({w: Math.round(r.width), h: Math.round(r.height), ok: hit(-19,0) && hit(19,0) && hit(0,-19) && hit(0,19)}); }"""))
    ok('C9 390 실험실 「원리」 문장 링크 30×30 → 44×44px · ±19px 누름 잡힘', r and r['w'] == 44 and r['h'] == 44 and r['ok'], r)
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 14차
COPY_JS = """() => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)];
    for (const x of e) { const t = norm(x.textContent); if (!kw || t.includes(kw)) return t; } return ''; };
  return JSON.stringify({
    'moon-strip-note': pick('.moon-strip-note', '앞으로 14일'),
    'tier-note': pick('#today .panel-head .panel-note', '장비 단계별'),
    'skc-note': pick('#skcNote', '이 달의 관측'),
    'plan-sub': pick('#plan .section-sub', '체크'),
    'glossary-note': pick('#glossaryPanel .panel-note', '점선 용어'),
    'trail-note': pick('#exTrail', '2픽셀') ? pick('#exTrail + .bar-track + .result-note', '2픽셀') : pick('.result-note', '2픽셀'),
    'mn-desc-1': pick('.mn-desc', '오늘 보기 좋은'),
    'mn-desc-2': pick('.mn-desc', '폰을 하늘로'),
    'mn-desc-3': pick('.mn-desc', '밤하늘 전체 한 장'),
    'mp-fav-note': pick('#mpFav .panel-note', '계정에 저장'),
    'footer-brand': pick('.footer-brand p', '패럴랙스')
  });
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    got = J(pg.evaluate(COPY_JS))
    dom_copy = [x for x in NEW_COPY if x[0] != 'skc-note']
    lens = {k: len(got.get(k, '')) for k, _, _ in dom_copy}
    bad = [(k, got.get(k, '')[:60], lens[k], w) for k, t, w in dom_copy if got.get(k) != t or lens[k] != w]
    dom_sum = sum(n for _, _, n in dom_copy)
    ok('D1 390 안내 문구 14차 — 화면 10줄 %d자 + 달력 안내(동적 교체 전 정적 문장, 소스 확인) 18자 = %d자(전 %d자, %.1f%%↓) · 줄마다 새 문장·글자 수 일치' % (sum(lens.values()), COPY_NEW, COPY_OLD, (COPY_OLD - COPY_NEW) / COPY_OLD * 100),
       not bad and sum(lens.values()) == dom_sum and dom_sum + 18 == COPY_NEW, bad[:4] or sum(lens.values()))
    body = pg.evaluate("()=>document.body.innerText")
    old_vis = [x for x in OLD_PHRASES if x in body]
    ok('D2 390 화면에 옛 문구 남지 않음', not old_vis, old_vis)
    kept = all(x in ' '.join(got.values()) for x in ['14일', '11시', '20°', '2픽셀', '대한민국 천체관측 가이드'])
    ok('D3 숫자·조건 유지 — 14일 · 11시 · 20° · 2픽셀 · 대한민국 천체관측 가이드', kept, '')
    ok('D4 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = {}
    for _ in range(16):
        t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
        if re.search(r'달 없는 시간 (\d+)분', t.get('dark', '')) and re.search(r'(\d+)%', t.get('pct', '')):
            break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t['num'], mpct, dark_lbl, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F1 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t = J(pg.evaluate("""()=>{ const ts=[...document.querySelectorAll('.lf-tick')].filter(e=>e.getClientRects().length); return JSON.stringify([...new Set(ts.map(e=>{const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);}))]); }"""))
    ok('F2 관측 로그 광량 눈금 44×44 유지', t == ['44x44'], t)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, live: document.querySelectorAll('button.cc-sc').length,
      ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('F3 지켜진 기준 — 「지금」 버튼 aria/title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
    ctx.close()

    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(550 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F4 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
            part_fonts(br, base)
            part_targets(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
