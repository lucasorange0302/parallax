#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.212 → v3.213 — 「건너뛰기 링크·화면 이름 · 검색칸 초점 통일 · 데스크톱·태블릿 입력칸 44px · 안내 문구 3차 다듬기」

  19시 회차(실행 19:05~). 수정 전 v3.212 실서버는 가로 넘침 0 · 콘솔 0 · 깨진 그림 0 · 잘림 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를 네 곳에서 찾았습니다.

    ① 🧭 건너뛰기 링크 — href="#today" 라서 「관측 일정」에서 누르면 「오늘 밤」으로 옮겨 가던 것
       → 지금 화면을 그대로 두고 화면 제목(<main id="mainContent">)으로 초점 · 브라우저 탭 제목을
         화면마다 「관측 일정 · PARALLAX」 로 · 화면이 바뀌면 화면 낭독기 알림(#viewAnnounce).
    ② 🔍 검색칸 초점 표시 통일 — .ms-search 초점 표시 0, .nt-search·.mf-box 흐린 border-hi 뿐
       → 어느 검색칸이든 강조 테두리 + 2px 초점 링.
    ③ 📐 데스크톱·태블릿 입력칸·검색칸·「위경도 직접 입력」 44px — 1280·1024 23종(36~41px), 768 3종, 390 2종 → 0.
       레드라이트에서 브라우저 상단 바 색(theme-color)·글자 선택 색도 붉게.
    ④ ✍ 안내 문구 3차 다듬기 — 초보자 가이드 8줄 + 설명서 라이선스 안내 1줄, 782 → 705자(9.9%↓), 숫자·조건 그대로.
    ⑤ 🧹 명소 34곳 URL·달력 최종 확인일·게시판은 README 기록.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3213.py
  실서버: python3 tools/test_v3213.py https://parallax-kr.vercel.app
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
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

NEW_COPY = [
    ('g-twilight', '오늘 일몰과 천문박명이 끝나는 시각을 「오늘 밤」에서 확인하세요. 완전히 어두워지기까지는 서울 기준 겨울 1시간 30분, 여름 1시간 55분입니다.', 82),
    ('g-moon', '달은 가장 밝고 찾기 쉬운 천체입니다. 손전등을 끄고 크레이터와 바다를 5분만 봐도 「별 보기」의 감이 옵니다.', 62),
    ('g-planet', '행성은 원반이라 반짝이지 않고, 금성·목성·토성·화성은 도심에서도 보입니다. 「오늘 밤」 행성 표에서 방위·고도를 보세요.', 68),
    ('g-wrap', '겨울 오리온, 봄 사자자리(레굴루스), 여름 베가·데네브·알타이르 대삼각형, 가을 페가수스 사각형. 하나를 알면 나머지가 그 주변에 보입니다.', 79),
    ('g-red', '휴대폰 화면 대신 어둠에 눈을 적응시키세요. 이 사이트의 레드라이트 모드를 켜면 화면을 봐도 암순응이 덜 깨집니다.', 64),
    ('g-mat', '돗자리를 깔고 누우면 하늘 절반이 시야에 들어옵니다. 유성우는 복사점만 보지 말고 하늘 전체를 보세요.', 57),
    ('g-log', '본 날짜·장소·대상·느낌을 관측 로그에 남기면 다음에 무엇을 볼지 스스로 알게 됩니다. 그날 찍은 사진도 붙이고(이 기기에만 저장) 파일로 내려받아 보관합니다.', 89),
    ('g-stack', '같은 구도를 20~100장 찍어 무료 앱(Sequator·DeepSkyStacker)으로 평균하면 잡음이 1/√N로 줄어듭니다. 30장이면 약 5.5배 깨끗해집니다.', 92),
    ('m-lic-lead', '패럴랙스는 비상업적 학습·포트폴리오 목적의 개인 프로젝트입니다. 광고·구독·유료 판매가 없고, 외부 자료를 재판매하지 않습니다. 외부 자료마다 제공 기관·라이선스·원문 링크는 한 창에 모아 두었습니다.', 112),
]
OLD_PHRASES = [
    '하늘이 완전히 어두워지기까지는 서울 기준 겨울 1시간 30분, 여름 1시간 55분쯤 걸립니다',
    '휴대폰 손전등을 끄고 달의 크레이터와 바다를 5분만 봐도 「별 보기」가 무엇인지 감이 옵니다',
    '행성은 원반이라 별처럼 반짝이지 않습니다',
    '겨울은 오리온, 봄은 사자자리',
    '휴대폰 화면을 보지 말고 어둠에 눈을 적응시킵니다',
    '유성우는 복사점만 보지 말고 하늘 전체를 봐야 합니다',
    '그날 찍은 사진도 붙일 수 있고(이 기기에만 저장), 기록은 파일로 내려받아 보관할 수 있습니다',
    '줄어 별이 살아납니다',
    '어떤 외부 자료도 재판매하지 않습니다. 화면에 쓰는 외부 자료마다',
]


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    mcss = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.213 (APP_PATCH 123 · RELEASE 39)',
       "const APP_PATCH = '123'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.8', "var VERSION = '2026-12-20.8'" in sw)
    ok('A3 views.js — 화면 이름표 20 · document.title 갱신 · #viewAnnounce 알림(첫 show 제외) · 건너뛰기 링크 처리',
       "var LABELS = {" in views and "today: '오늘 밤'" in views and "notices: '공지사항'" in views
       and "var nextTitle = label + ' · ' + baseTitle;" in views and "document.title = nextTitle;" in views
       and "live.id = 'viewAnnounce';" in views and "if (changed && booted) {" in views and "booted = true;" in views
       and "if (a.classList.contains('skip-link')) {" in views and "okHead = focusHead();" in views
       and "var mainEl = document.getElementById('mainContent');" in views, '')
    ok('A4 index.html — skip-link href="#mainContent" · <main id="mainContent" tabindex="-1"> · styles.css .sr-only',
       idx.count('<a class="skip-link" href="#mainContent">본문으로 건너뛰기</a>') == 1
       and idx.count('<main id="mainContent" tabindex="-1">') == 1
       and '.sr-only {' in css and 'clip-path: inset(50%); white-space: nowrap; border: 0;' in css, '')
    ok('A5 styles.css — 검색칸 초점 통일(.ms-search·.nt-search·.mf-box focus-within accent + 6종 input focus-visible 링)',
       '.ms-search:focus-within, .nt-search:focus-within, .mf-box:focus-within { border-color: var(--accent); }' in css
       and '.ms-search input:focus-visible, .nt-search input:focus-visible, .mf-box input:focus-visible,' in css
       and '.bd-search input:focus-visible, .sa-search input:focus-visible,' in css
       and '.lu-search input[type="search"]:focus-visible {' in css, '')
    ok('A6 styles.css — 데스크톱 판 입력·고르기 칸 44px · 검색 상자 44px(안 input 은 0) · .link-btn 44 · red ::selection',
       'html[data-layout="desktop"] input:where(:not([type="hidden"]):not([type="checkbox"]):not([type="radio"]):not([type="range"]):not([type="color"]):not([type="file"])),' in css
       and 'html[data-layout="desktop"] select { min-height: 44px; }' in css
       and 'html[data-layout="desktop"] .search-box,\nhtml[data-layout="desktop"] .search-box.search-sm,\nhtml[data-layout="desktop"] .ms-search { min-height: 44px; padding-top: 0; padding-bottom: 0; }' in css
       and '.link-btn { min-height: 44px; }' in css
       and 'body.red ::selection { background: rgba(255, 120, 80, .30); }' in css, '')
    ok('A7 layout-mobile.css — .link-btn 44px(40 → 44) · styles.css .cp-collapse 44px(30 → 44)',
       'html[data-layout="mobile"] .link-btn { min-height: 44px; padding-top: 6px; padding-bottom: 6px; }' in mcss
       and re.search(r'\.control-panel:not\(\.is-collapsed\) \.cp-collapse \{\s*display: inline-flex; align-items: center; margin-left: auto; padding: 0 2px;\s*min-height: 44px;', css) is not None, '')
    ok('A8 app.js — 레드라이트 syncThemeColor (#1a0a06/#070b14) 초기·클릭 때 호출',
       "const syncThemeColor = function () {" in app and "? '#1a0a06' : '#070b14'" in app
       and app.count('syncThemeColor();') == 2, '')
    plain_idx = re.sub('<[^>]+>', '', idx)
    ok('A9 안내 문구 9줄 새 문장 — index.html 에 그대로 9개 · 옛 문구 9개 사라짐',
       all(t in plain_idx for _, t, _ in NEW_COPY) and all(x not in idx for x in OLD_PHRASES), '')
    ok('A10 README 첫 절이 19시 v3.213', readme.lstrip().startswith('## 2026-12-20 19시') and '「v3.213」' in readme[:4000], readme[:60])
    ok('A11 data-notices.js — v3.213 · 공지 185개 · 2026-12-20 생성',
       ntc.count('"v": "3.213"') == 1 and ntc.count('"v": "3.212"') == 1
       and re.search(r'생성 2026-12-20 · 185개', ntc) is not None and ntc.count('"i": ') == 185,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.213' % f, '>PARALLAX v3.213</p>' in html)
    ok('A13 일정·정보 최종 확인일 2026.12.20 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A14 단일 파일판 — 건너뛰기·화면 이름·검색 초점·44px·판 v3.213',
       "live.id = 'viewAnnounce';" in single and "okHead = focusHead();" in single
       and '.ms-search:focus-within, .nt-search:focus-within, .mf-box:focus-within { border-color: var(--accent); }' in single
       and 'html[data-layout="desktop"] select { min-height: 44px; }' in single
       and '<main id="mainContent" tabindex="-1">' in single
       and "APP_PATCH = '123'" in single and '>PARALLAX v3.213</p>' in single, '')


# ---------------------------------------------------------------- B. 건너뛰기 링크
def part_skip(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    sk = J(pg.evaluate("()=>{const a=document.querySelector('.skip-link'); return JSON.stringify(a?{href:a.getAttribute('href'), text:a.innerText.trim()}:null);}"))
    ok('B1 390 건너뛰기 링크 — href="#mainContent" · 「본문으로 건너뛰기」(수정 전 href="#today")',
       sk and sk['href'] == '#mainContent' and sk['text'] == '본문으로 건너뛰기', sk)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    r = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), hash:location.hash,
        active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,30), tabindex:a.getAttribute('tabindex'), scrollY:Math.round(window.scrollY)});}"""))
    ok('B2 390 관측 일정에서 건너뛰기 — 화면 유지(plan/calendar · 해시 #calendar) · 초점은 화면 제목 H2 「놓치면 아쉬운 하늘의 일정」(tabindex -1) · scrollY 0 (수정 전 오늘 밤으로 이동)',
       r['view'] == 'plan' and r['tab'] == 'calendar' and r['hash'] == '#calendar' and r['active'] == 'H2'
       and '놓치면 아쉬운 하늘의 일정' in r['t'] and r['tabindex'] == '-1' and r['scrollY'] == 0, r)
    pg.evaluate("()=>{ location.hash='#notices'; }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    r2 = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), hash:location.hash, active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24)});}"""))
    ok('B3 390 공지사항에서 건너뛰기 — news/notices 유지 · 초점 H2 「PARALLAX는 매일 밤 조금씩 자랍니다」',
       r2['view'] == 'news' and r2['tab'] == 'notices' and r2['hash'] == '#notices' and r2['active'] == 'H2'
       and 'PARALLAX는 매일 밤' in r2['t'], r2)
    ok('B4 390 건너뛰기 뒤 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- C. 화면 이름 · 알림
EXPECT_TITLES = {
    'today': '오늘 밤 · PARALLAX', 'live': '라이브 하늘 · PARALLAX', 'skymap': '천전 지도 · PARALLAX',
    'catalog': '천체 도감 · PARALLAX', 'calendar': '관측 일정 · PARALLAX', 'sites': '관측 명소 · PARALLAX',
    'guide': '초보자 가이드 · PARALLAX', 'glossary': '용어사전 · PARALLAX', 'records': '우주 기록관 · PARALLAX',
    'notices': '공지사항 · PARALLAX', 'mysky': '내가 찍은 하늘 · PARALLAX', 'lab': '촬영 · 광학 계산기 · PARALLAX',
    'manual': '사용 설명서 · PARALLAX', 'mypage': '마이페이지 · PARALLAX',
}
EXPECT_TITLES['skymap'] = '전천 지도 · PARALLAX'


def part_titles(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(460 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'board') else 780)
        got[st] = pg.evaluate("document.title")
    bad = {k: (got.get(k), v) for k, v in EXPECT_TITLES.items() if got.get(k) != v}
    ok('C1 390 화면 20곳 제목 — 서브탭까지 「화면 이름 · PARALLAX」 14/14 + 20화면 모두 「 · PARALLAX」 꼴 (수정 전 모두 「PARALLAX — 모바일판」)',
       not bad and all(got.get(s, '').endswith(' · PARALLAX') for s in STATES), {'bad': bad, 'sample': {k: got[k] for k in ('today', 'calendar', 'notices')}})
    an = J(pg.evaluate("""()=>{const e=document.getElementById('viewAnnounce'); if(!e) return JSON.stringify(null); const cs=getComputedStyle(e); const r=e.getBoundingClientRect();
        return JSON.stringify({txt:e.textContent, live:e.getAttribute('aria-live'), role:e.getAttribute('role'), atomic:e.getAttribute('aria-atomic'), w:Math.round(r.width), h:Math.round(r.height), clip:cs.clipPath});}"""))
    ok('C2 #viewAnnounce — role=status · aria-live=polite · 1×1 clip 숨김 · 화면을 바꾸면 「현재 화면」 화면 글자',
       an and an['live'] == 'polite' and an['role'] == 'status' and an['atomic'] == 'true' and an['w'] <= 1 and an['h'] <= 1
       and 'inset(50%)' in (an['clip'] or '') and an['txt'] == '「마이페이지」 화면', an)
    pg.evaluate("()=>{ location.hash='#calendar'; }"); pg.wait_for_timeout(520)
    a1 = pg.evaluate("()=>document.getElementById('viewAnnounce').textContent")
    tv = pg.evaluate("document.title")
    ok('C3 해시로 관측 일정으로 가면 — 알림 「관측 일정」 화면 · 제목 「관측 일정 · PARALLAX」',
       a1 == '「관측 일정」 화면' and tv == '관측 일정 · PARALLAX', {'a': a1, 't': tv})
    ok('C4 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- D. 검색칸 초점 통일
def part_focus(br, base):
    checks = [('catalog', '#searchInput', '.search-box'), ('glossary', '#glossSearch', '.search-box'),
              ('board', '#bdQ', '.bd-search'), ('mysky', '#msSearch', '.ms-search'),
              ('spacearchive', '#saQ', '.sa-search'), ('notices', '#ntQuery', '.nt-search'),
              ('learn', '#luSearch', '.lu-search')]
    for idx, (w, h, mob, path) in enumerate([(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]):
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        rows = {}
        for st, sel, box in checks:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(800 if st not in ('spacearchive', 'notices', 'board') else 1050)
            pg.evaluate("()=>{ try{document.activeElement.blur();}catch(e){} }"); pg.wait_for_timeout(60)
            if not pg.evaluate("(sel)=>!!document.querySelector(sel)", sel):
                continue
            pg.evaluate("(sel)=>{ document.querySelector(sel).focus(); }", sel); pg.wait_for_timeout(140)
            r = J(pg.evaluate("""([sel,box])=>{ const i=document.querySelector(sel); const b=i.closest(box)||i.parentElement; const ics=getComputedStyle(i); const bcs=getComputedStyle(b);
                return JSON.stringify({focus:document.activeElement===i, fv:i.matches(':focus-visible'), out:ics.outlineStyle+' '+ics.outlineWidth, oc:ics.outlineColor, bbc:bcs.borderColor, ibc:ics.borderColor}); }""", [sel, box]))
            rows[sel] = r
            pg.evaluate("()=>{ try{document.activeElement.blur();}catch(e){} }")
        good = {}
        for sel, r in rows.items():
            ring = r['out'] == 'solid 2px' and 'rgb(255, 212, 121)' in r['oc']
            bd = 'rgb(255, 212, 121)' in (r['bbc'] or '') or 'rgba(255, 212, 121' in (r['bbc'] or '') or 'rgba(255, 212, 121' in (r['ibc'] or '')
            good[sel] = ring and (bd or sel == '#luSearch')
        ok('D%d %d 검색칸 %d곳 키보드 초점 — 강조 테두리 + 2px 초점 링 (수정 전 .msSearch 표시 0 · .ntQuery/.mf-box 흐린 border-hi)' % (idx + 1, w, len(rows)),
           len(rows) == 7 and all(good.values()), {'good': {k: good[k] for k in good}, 'raw': {k: (v['out'], v['bbc'], v['ibc']) for k, v in rows.items()}})
        ctx.close()
    # 기능 찾기 .mf-box (메뉴 안) — 초점 받으면 강조 테두리 + 링
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }"); pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(200)
    mf = J(pg.evaluate("""()=>{ const i=document.getElementById('siteFind'); const b=i.closest('.mf-box'); const ics=getComputedStyle(i); const bcs=getComputedStyle(b);
        return JSON.stringify({fv:i.matches(':focus-visible'), out:ics.outlineStyle+' '+ics.outlineWidth, oc:ics.outlineColor, bbc:bcs.borderColor}); }"""))
    ok('D3 390 기능 찾기(#siteFind) 초점 — .mf-box 강조 테두리 + input 2px 링 (수정 전 border-hi 뿐)',
       mf['out'] == 'solid 2px' and 'rgb(255, 212, 121)' in mf['oc'] and 'rgb(255, 212, 121)' in mf['bbc'], mf)
    ok('D4 390 기능 찾기 뒤 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 입력·검색·고르기 칸 44px
HEIGHTS_JS = r"""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  vis.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]), select').forEach(e=>{
    if(e.closest('[hidden]')) return; const r=e.getBoundingClientRect(); if(r.width<4||r.height<4) return; const cs=getComputedStyle(e); if(cs.visibility==='hidden') return;
    if(e.closest('.search-box')||e.closest('.ms-search')||e.closest('.bd-search')||e.closest('.nt-search')||e.closest('.sa-search')||e.closest('.mf-box')) return;
    out.push({k:(e.id||e.tagName+'.'+(e.className||'').toString().slice(0,16)), h:Math.round(r.height*10)/10});
  });
  vis.querySelectorAll('.search-box, .ms-search, .bd-search, .nt-search, .sa-search, .link-btn').forEach(b=>{
    if(b.closest('[hidden]')) return; const r=b.getBoundingClientRect(); if(r.width<4||r.height<4) return;
    if(b.classList.contains('link-btn') && !b.id) return;
    out.push({k:'.'+(b.className||'').toString().trim().split(/\s+/).join('.')+(b.id?'#'+b.id:''), h:Math.round(r.height*10)/10});
  });
  return JSON.stringify(out);
}"""


def part_heights(br, base):
    prev = {390: '2종(위경도 40 · 접기 30)', 768: '3종(위경도 19 · conSelect 40 · sortSelect 40)', 1024: '23종(입력 37~41 · 검색 상자 38/34 · 위경도 19)', 1280: '23종(입력 37~41 · 검색 상자 38/34 · 위경도 19)'}
    for idx, (w, h, mob, path) in enumerate([(390, 844, True, 'mobile.html'), (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'), (1280, 800, False, 'desktop.html')]):
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1550)
        agg = {}; ov = 0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(610 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'board') else 1000)
            ov = max(ov, pg.evaluate(OVER))
            for it in J(pg.evaluate(HEIGHTS_JS)):
                agg.setdefault(it['k'], it['h'])
        small = {k: v for k, v in agg.items() if v < 43.5}
        ok('E%d %d 입력·고르기·검색·주요 버튼 %d종 — 44px 미만 %d종 (수정 전 %s) · 최소 %spx · 넘침 0 · 콘솔 0' % (
            idx + 1, w, len(agg), len(small), prev[w], min(agg.values())),
           len(agg) >= 24 and not small and ov == 0 and not errs, {'small': small, 'min': min(agg.values()), 'n': len(agg), 'over': ov, 'errs': errs[:1]})
        if w == 1280:
            want = {'.search-box': 44, '.search-box.search-sm': 44, '.ms-search': 44, 'luSearch': 44, 'provinceSelect': 44, 'conSelect': 44, 'dateInput': 44, '.link-btn#btnCustom': 44}
            ok('E5 1280 대표 칸 8종 44px 이상 — 도감/용어 검색 상자 · 내 사진 검색 · 학습관 검색 · 시·도 · 정렬 · 날짜 · 위경도 버튼',
               all(44 <= (agg.get(k) or 0) <= 47 for k in want), {k: agg.get(k) for k in want})
        ctx.close()


# ---------------------------------------------------------------- F. 안내 문구 9줄
COPY = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={};
  if(!vis) return JSON.stringify(out);
  const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('g-twilight','p','오늘 일몰과'); pick('g-moon','p','달은 가장 밝고'); pick('g-planet','p','행성은 원반');
  pick('g-wrap','p','오리온'); pick('g-red','p','어둠에 눈'); pick('g-mat','p','돗자리');
  pick('g-log','p','관측 로그'); pick('g-stack','p','같은 구도를'); pick('m-lic-lead','p.mn-lic-lead','비상업적 학습');
  return JSON.stringify(out);
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    got = {}
    for st in ('guide', 'manual'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(950)
        for k, v in J(pg.evaluate(COPY)).items():
            if k not in got and v: got[k] = v
    lens = {k: len(v) for k, v in got.items()}
    tot = sum(lens.values())
    ok('F1 다듬은 안내 9줄 — 782 → %d자(9.9%%↓) · 390 실제 글자 길이가 기대값과 모두 같음' % tot,
       tot == 705 and all(got.get(k) == t and lens.get(k) == ln for k, t, ln in NEW_COPY),
       {'total': tot, 'diff': {k: (lens.get(k), ln) for k, t, ln in NEW_COPY if lens.get(k) != ln}})
    all_txt = ' '.join(got.values())
    ok('F2 숫자·조건·동작 보존 — 1시간 30분·1시간 55분·5분·금성·목성·토성·화성·레굴루스·20~100장·1/√N·30장·5.5배·관측 로그·이 기기에만 저장·비상업적 학습·포트폴리오·라이선스',
       all(x in all_txt for x in ['1시간 30분', '1시간 55분', '5분', '금성·목성·토성·화성', '레굴루스', '20~100장', '1/√N', '30장', '5.5배', '관측 로그', '이 기기에만 저장', 'Sequator·DeepSkyStacker', '비상업적 학습·포트폴리오 목적', '라이선스']), '')
    ok('F3 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- G. 레드라이트 테마색·선택색
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    tc = lambda: pg.evaluate("()=>{const m=document.querySelector('meta[name=theme-color]'); return m?m.content:null;}")
    sel = lambda: pg.evaluate("()=>{const e=document.querySelector('#today .section-sub, #today p')||document.body; return getComputedStyle(e,'::selection').backgroundColor;}")
    t0, s0 = tc(), sel()
    pg.evaluate("()=>document.getElementById('btnRed').click()"); pg.wait_for_timeout(360)
    t1, s1, red = tc(), sel(), pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("()=>document.getElementById('btnRed').click()"); pg.wait_for_timeout(360)
    t2 = tc()
    ok('G1 레드라이트 켜면 theme-color #070b14 → #1a0a06, 끄면 #070b14 (수정 전 늘 #070b14)',
       t0 == '#070b14' and t1 == '#1a0a06' and t2 == '#070b14' and red, {'normal': t0, 'red': t1, 'back': t2})
    ok('G2 글자 선택 색 — 일반 rgba(255, 212, 121, .25) → 레드라이트 rgba(255, 120, 80, .3) (수정 전 늘 노랑)',
       'rgba(255, 212, 121, 0.25)' in (s0 or '') and 'rgba(255, 120, 80, 0.3)' in (s1 or ''), {'normal': s0, 'red': s1})
    ok('G3 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- H. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'notices', 'learn', 'manual', 'plan'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('H1 5기기 × (오늘 밤·달력·명소·공지사항·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('H2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    hs = pg.evaluate("""()=>{ const q=s=>[...document.querySelectorAll(s)].filter(e=>{const r=e.getBoundingClientRect(); return r.width>2&&r.height>2&&!e.closest('[hidden]');}).map(e=>Math.round(e.getBoundingClientRect().height)); const mini=q('#calendar .mini-btn'); return {mini:mini, min:mini.length?Math.min(...mini):0}; }""")
    ok('H3 레드라이트 390 — 달력 mini-btn 모두 44px 이상 · 넘침 0 · 콘솔 0',
       red and hs['mini'] and hs['min'] >= 43.5 and pg.evaluate(OVER) == 0 and not errs,
       {'red': red, 'miniH': hs['mini'], 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const e=document.querySelector('#today .term[data-tip]'); if(e) e.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(220)
    tt = pg.evaluate("()=>{ const t=document.querySelector('.term-tip'); return {tip:!!t, role:t?t.getAttribute('role'):null}; }")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(160)
    pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(900)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
    pg.wait_for_timeout(360)
    cp = pg.evaluate("""()=>[...document.querySelectorAll('#typeFilters .chip')].map(b=>[b.innerText.trim(), b.getAttribute('aria-pressed'), b.classList.contains('is-active')])""")
    ok('H4 지난 회차 그대로 — 점선 낱말 Enter 열기(role tooltip) · 도감 유형 칩 aria-pressed 하나만 true · is-active 일치',
       tt['tip'] and tt['role'] == 'tooltip' and len(cp) == 8 and sum(1 for x in cp if x[1] == 'true') == 1 and all((x[1] == 'true') == x[2] for x in cp),
       {'term': tt, 'chips': cp[:3]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    cal = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).length}); }"""))
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(380)
    af = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('role'), a.getAttribute('aria-controls')];}")
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(260)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    ad = pg.evaluate("()=>document.getElementById('siteFind').getAttribute('aria-activedescendant')")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(220)
    ok('H5 지난 회차 그대로 — 밤하늘 달력 Tab 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 기능 찾기 combobox mf-opt-0',
       cal['days'] == 31 and cal['tab0'] == 1 and af[0] == 'siteFind' and af[1] == 'combobox' and af[2] == 'siteFindList'
       and ad == 'mf-opt-0' and not errs, {'cal': cal, 'af': af, 'ad': ad, 'errs': errs[:1]})
    ctx.close()

    # 공지 펼침 초점 유지(v3.212) 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); if(c){ c.scrollIntoView({block:'start'}); c.focus(); } }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nf = pg.evaluate("()=>{ const a=document.activeElement; const c=document.querySelector('#ntList .nt-card'); return {tag:a.tagName, inCard:!!(a.closest&&a.closest('.nt-card')), open:c.classList.contains('is-open')}; }")
    ok('H6 지난 회차 그대로 — 공지 카드 Enter 펼침 + 초점 카드 유지 · 영역 표 tabindex 0 · region',
       nf['tag'] == 'ARTICLE' and nf['inCard'] and nf['open']
       and pg.evaluate("()=>{ const t=document.querySelector('#guide .table-scroll'); return t && t.tabIndex===0 && t.getAttribute('role')==='region'; }"),
       nf)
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
            part_skip(br, base)
            part_titles(br, base)
            part_focus(br, base)
            part_heights(br, base)
            part_copy(br, base)
            part_red(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
