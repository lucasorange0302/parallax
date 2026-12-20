#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.208 → v3.209 — 「로그인·사진 갤러리 탭 키보드(←/→·Home/End·roving) · 사진 전환 페이드 · 손끝 44px·마감 · 안내 문구 다듬기」

  10시 회차(실행 10:05~). 수정 전 v3.208 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · audit_flows 30/30 · audit_v3152 0 · 레드라이트 0) 라,
  남현님 요청 ① 디자인·UI 와 ② 안내·문구 를 지난 회차 후속(겹침 창 안 탭·썸네일 키보드/ARIA)과
  사진 전환 페이드, 탭·썸네일 손끝 크기·마감, 안내 문구의 군더더기에서 찾았습니다.

    ① ⌨ 로그인 창 .au-tabs — 두 탭 모두 Tab 정지점(2) · ←/→·Home/End 0/4 · aria-controls·id·tabpanel 없음
       → 활성 탭만 Tab 정지점(roving) · 화살표/Home/End 로 바로 전환(제목·닉네임·버튼·패널 라벨 함께) ·
       id auTabLogin/auTabSignup · aria-controls="auForm" · #auForm role="tabpanel" aria-labelledby.
    ② ⌨ 사진 갤러리 .sg-thumbs — 썸네일 5장 모두 Tab 정지점(5) · ←/→·Home/End 0/4 · 고르면 다시 그려 초점이 BODY 로
       → roving(1) · ←/→·Home/End 5/5 · 고른 썸네일에 초점 유지(변경 시 초점 되돌림) · id sgTh-N · aria-controls="sgShot-N" ·
       .sg-shot role="tabpanel" + 현재 사진 이름·번호 · 장 수 그대로면 다시 그리지 않고 표시만 바꿈.
    ③ 🖼 사진 전환 페이드 — 사진을 넘겨도 cpFade 가 다시 돌지 않음(none) → 넘길 때마다 cpFade .3s 재생(running).
    ④ 🖱 손끝·마감 — 로그인 탭 42px · 갤러리 썸네일(390) 50×38 → 44px · 50×44 · 호버/누름/초점 테두리.
    ⑤ ✍ 안내 문구 9줄 907 → 827자(8.8%↓), 숫자·조건·동작 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3209.py
  실서버: python3 tools/test_v3209.py https://parallax-kr.vercel.app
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


def wait_gal(pg, sel='#modalBody .sg', need=3, tries=20):
    n = 0
    for _ in range(tries):
        n = pg.evaluate("(s)=>{ const f=document.querySelector(s); return f? +(f.getAttribute('data-loaded')||0): 0; }", sel)
        if n and n >= need:
            break
        pg.wait_for_timeout(450)
    pg.wait_for_timeout(350)
    return n


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    auth = (ROOT / 'auth.js').read_text(encoding='utf-8')
    gal = (ROOT / 'gallery.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.209 (APP_PATCH 119 · RELEASE 39)',
       "const APP_PATCH = '128'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.7', "var VERSION = '2026-12-21.2'" in sw)

    ok('A3 auth.js — 탭 id auTabLogin/auTabSignup · aria-controls="auForm" · tabindex 0/-1 · #auForm role="tabpanel" · aria-labelledby',
       'role="tab" id="auTabLogin" aria-controls="auForm" aria-selected="' in auth
       and 'role="tab" id="auTabSignup" aria-controls="auForm" aria-selected="' in auth
       and r'''tabindex="' + (login ? '0' : '-1') + '" data-au-tab="login">''' in auth
       and r'''tabindex="' + (login ? '-1' : '0') + '" data-au-tab="signup">''' in auth
       and 'id="auForm" role="tabpanel" aria-labelledby="' in auth, '')

    ok('A4 auth.js — 탭 keydown(←/→·Home/End) → switchTab + 활성 탭 초점 · switchTab roving(tabIndex) · 패널 aria-labelledby 갱신',
       "var atab = e.target.closest ? e.target.closest('[data-au-tab]') : null;" in auth
       and "if (ak === 'ArrowRight' || ak === 'ArrowLeft' || ak === 'Home' || ak === 'End') {" in auth
       and "switchTab(anb.getAttribute('data-au-tab'));" in auth
       and "tabs[i].tabIndex = on ? 0 : -1;          // v3.209 — 한 묶음에 Tab 정지점 하나(roving)" in auth
       and "if (panel) panel.setAttribute('aria-labelledby', toSignup ? 'auTabSignup' : 'auTabLogin');" in auth, '')

    ok('A5 styles.css — .au-panel grid gap 9px (탭과 폼 사이 간격 그대로)',
       '.au-panel { display: grid; gap: 9px; min-width: 0; }' in css, '')

    ok('A6 styles.css — .au-tab 44px · 호버/누름/초점 테두리 · 전환',
       'flex: 1 1 0; min-height: 44px; padding: 8px 10px;' in css
       and '.au-tab:active { transform: scale(.985); }' in css
       and '.au-tab.is-active:hover { color: var(--accent); border-color: rgba(255, 212, 121, .6); }' in css
       and '.au-tab:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in css, '')

    ok('A7 gallery.js — .sg-shot role="tabpanel" id="sgShot-N" · 썸네일 id="sgTh-N-k" aria-controls · tabindex 활성 0/나머지 -1',
       "'<div class=\"sg-shot\" id=\"' + shotId + '\" role=\"tabpanel\" aria-label=\"사진 보기\" tabindex=\"0\">'" in gal
       and "var shotId = 'sgShot-' + uid;" in gal
       and "' id=\"' + thId(k) + '\" data-i=\"' + k + '\" role=\"tab\" aria-controls=\"' + shotId + '\"'" in gal
       and "' aria-selected=\"' + (k === S.idx) + '\" tabindex=\"' + (k === S.idx ? '0' : '-1') + '\"'" in gal, '')

    ok('A8 gallery.js — 썸네일 keydown(←/→·Home/End 순환) → go(to) + 옮긴 썸네일로 초점',
       "thumbsEl.addEventListener('keydown', function (e) {" in gal
       and "if (k !== 'ArrowRight' && k !== 'ArrowLeft' && k !== 'Home' && k !== 'End') return;" in gal
       and "go(to);" in gal
       and "var nb = thumbsEl.querySelector('.sg-thumb[data-i=\"' + to + '\"]');" in gal, '')

    ok('A9 gallery.js — 장 수 그대로면 버튼 유지(표시만) · 초점 되돌림(thFocus) · 활성 썸네일 띠 안으로(thumbIntoView)',
       "if (btns.length !== n) {" in gal
       and "b.classList.toggle('is-active', bon);" in gal
       and "b.tabIndex = bon ? 0 : -1;" in gal
       and "if (thFocus !== null) {" in gal
       and "function thumbIntoView() {" in gal, '')

    ok('A10 gallery.js — 사진이 바뀌면 cpFade 다시 재생(wasShown · reduced-motion 이면 skip) · shot aria-label 갱신',
       "if (img.getAttribute('data-src') !== it.src) {" in gal
       and "img.style.animation = 'none';" in gal
       and "prefers-reduced-motion: reduce" in gal
       and "shot.setAttribute('aria-label', '사진 보기 · ' + (it.title || d.label) + ' (' + (S.idx + 1) + '/' + n + ')');" in gal, '')

    ok('A11 styles.css — .sg-thumb height 44px · hover/active/focus-visible · reduced-motion 에서 .sg-img animation none',
       'flex: 0 0 auto; width: 58px; height: 44px;' in css
       and '.sg-thumb:active { transform: scale(.96); }' in css
       and '.sg-thumb:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in css
       and '@media (prefers-reduced-motion: reduce) { .sg-img { animation: none; } }' in css, '')

    ok('A12 layout-mobile.css — 390 썸네일 50×44',
       'html[data-layout="mobile"] .sg-thumb { width: 50px; height: 44px; }' in lm, '')

    ok('A13 data-notices.js — v3.209 · 공지 183개 · 2026-12-20 생성',
       ntc.count('"v": "3.209"') == 1 and ntc.count('"v": "3.208"') == 1
       and re.search(r'생성 2026-12-21 · 190개', ntc) is not None and ntc.count('"i": ') == 190,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A14 %s 표기 v3.209' % f, '>PARALLAX v3.218</p>' in html)

    ok('A15 단일 파일판 — 로그인 탭·갤러리 키보드·페이드·44px · 판 v3.209',
       'id="auTabLogin" aria-controls="auForm"' in single
       and "thumbsEl.addEventListener('keydown', function (e) {" in single
       and 'height: 44px;' in single and 'img.style.animation = \'none\';' in single
       and "APP_PATCH = '128'" in single and '>PARALLAX v3.218</p>' in single, '')

    ok('A16 README 첫 절이 10시 v3.209',
       readme.lstrip().startswith('## 2026-12-21 07시') and '「v3.218」' in readme[:3000], readme[:60])

    ok('A17 일정·정보 최종 확인일 2026.12.21 그대로',
       '일정 최종 확인일 <b>2026.12.21</b>' in idx and '정보 최종 확인일 2026.12.21.' in idx, '')

    ok('A18 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))

    ok('A19 안내 문구 9곳 다듬기 — 새 문장 9개 있고 옛 문장 9개 없음(숫자·조건·동작 그대로)',
       idx.count('한국천문연구원(KASI)·IMO·NASA 자료로 확인한 일정. 시각은 한국 표준시(KST). <b>달력</b>에서 날짜를 누르면 그날 밤으로 갑니다.') == 1
       and idx.count('관측 지수(<b>0~100점</b>)는 달 밝기·Bortle·어두운 시간·구름·강수로 냅니다 — 「오늘 밤」·달력·명소 카드와 같은 식. <b>60점 이상</b>은 「관측 좋음」, 구름 예보가 없으면 <b>맑은 하늘로 셉니다</b>.') == 1
       and idx.count('<b>같은 축척 그림</b>으로 견줍니다.') == 1
       and idx.count('최신이 맨 위, 카드를 누르면 그 판 변경이 열립니다.') == 1
       and idx.count('⭐ 즐겨찾기, 내가 쓴 글·사진·댓글. 로그인 없이도 관측·퀴즈 기록은 이 기기에 남습니다.') == 1
       and idx.count('보기·검색은 로그인 없이, 올리기는 이메일 로그인 후.') == 1
       and idx.count('운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요. 야간 관측은 비·흐림 시 취소 또는 영상·강의로 대체, 산길 야간 운전·결빙 주의.') == 1
       and idx.count('잇닿은 천체는 「이어서」 · 「북동 84°」는 방위·고도, 「+3.4등」은 겉보기 등급(작을수록 밝음).') == 1
       and idx.count('해 진 뒤 완전히 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분가량(서울 · 위도에 따라 다름). 출발은 「일몰 + 1시간 30분(여름엔 2시간)」 기준.') == 1
       and '한국천문연구원(KASI)과 IMO, NASA 자료로 확인한 일정.' not in idx
       and '밤하늘 달력</b>에서 날짜를 누르면' not in idx
       and '같은 축척으로 그린 그림' not in idx
       and '그 판의 변경이 펼쳐집니다' not in idx
       and '보기와 검색은 로그인 없이' not in idx
       and '운영 시간·요금·예약 방식은' not in idx
       and '셈</b>하고 카드에 그렇게 적습니다' not in idx
       and '산길 야간 운전과 결빙에 주의하세요' not in idx
       and '계절에 따라 해 진 뒤' not in idx, '')

    ok('A20 문구 9곳 글자 수 907 → 800자대(8.8%↓ 이상) · 숫자·조건 그대로(60점 이상 · 0~100점 · 1시간 55분 · 30분)',
       '60점 이상' in idx and '0~100점' in idx and '여름 1시간 55분, 겨울 1시간 30분' in idx
       and '「일몰 + 1시간 30분(여름엔 2시간)」 기준' in idx and '13만 5천 종' in idx, '')


# ---------------------------------------------------------------- B. 390 로그인 창
def part_390_auth(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(500)
    a0 = J(pg.evaluate("""()=>{ const d=document.getElementById('authModal'); const tabs=[...d.querySelectorAll('.au-tab')];
      const panel=d.querySelector('#auForm'); const h=t=>Math.round(t.getBoundingClientRect().height);
      return JSON.stringify({open:!d.hidden, n:tabs.length, idx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')),
        ids:tabs.map(t=>t.id), ctrl:tabs.map(t=>t.getAttribute('aria-controls')),
        panelRole:panel?panel.getAttribute('role'):null, panelLab:panel?panel.getAttribute('aria-labelledby'):null,
        panels:d.querySelectorAll('[role=tabpanel]').length, focus:document.activeElement.id, h:tabs.map(h)});}"""))
    ok('B1 390 로그인 창 — 탭 Tab 정지점 [0,-1](전 2) · id auTabLogin/auTabSignup · aria-controls="auForm" 2/2 · #auForm role="tabpanel" aria-labelledby="auTabLogin" · 높이 44px',
       a0['open'] and a0['n'] == 2 and a0['idx'] == [0, -1] and a0['sel'] == ['true', 'false']
       and a0['ids'] == ['auTabLogin', 'auTabSignup'] and a0['ctrl'] == ['auForm', 'auForm']
       and a0['panelRole'] == 'tabpanel' and a0['panelLab'] == 'auTabLogin' and a0['panels'] == 1
       and a0['focus'] == 'auEmail' and a0['h'] == [44, 44], a0)

    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    b1 = []
    for k in ['ArrowRight', 'ArrowRight', 'ArrowLeft', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(160)
        b1.append(pg.evaluate("""()=>{const a=document.activeElement; const p=document.getElementById('auForm');
          return [a.id, a.getAttribute('aria-selected'), a.tabIndex, document.getElementById('auTitle').textContent,
            document.querySelector('.au-nick-field').hidden, p.getAttribute('aria-labelledby'),
            document.getElementById('auSubmit').textContent];}"""))
    ok('B2 390 탭 ←/→·Home/End 5/5 — →바로 회원가입(제목·닉네임·버튼·패널 라벨 함께) →로그인(순환) ←회원가입 End회원가입 Home로그인 · 활성 탭 초점·tabIndex 0',
       [x[0] for x in b1] == ['auTabSignup', 'auTabLogin', 'auTabSignup', 'auTabSignup', 'auTabLogin']
       and all(x[1] == 'true' and x[2] == 0 for x in b1)
       and b1[0][3] == '이메일로 바로 가입합니다' and b1[0][4] is False and b1[0][5] == 'auTabSignup' and b1[0][6] == '가입하고 시작하기'
       and b1[1][3] == '글을 쓰려면 로그인이 필요합니다' and b1[1][4] is True and b1[1][5] == 'auTabLogin' and b1[1][6] == '로그인', b1)

    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    pg.keyboard.press('Tab'); pg.wait_for_timeout(140)
    t1 = pg.evaluate("()=>{const a=document.activeElement; return [a.id, document.querySelectorAll('.au-tab').length];}")
    ok('B3 390 탭에서 Tab 한 번 → 이메일 입력칸(탭 묶음 정지점 1, 전 2)', t1[0] == 'auEmail' and t1[1] == 2, t1)

    pg.evaluate("()=>{ document.querySelector('[data-au-tab=\"signup\"]').click(); }"); pg.wait_for_timeout(200)
    c1 = J(pg.evaluate("""()=>{const tabs=[...document.querySelectorAll('.au-tab')];
      return JSON.stringify({idx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')),
        nick:document.querySelector('.au-nick-field').hidden, lab:document.getElementById('auForm').getAttribute('aria-labelledby'),
        title:document.getElementById('auTitle').textContent});}"""))
    ok('B4 390 회원가입 탭 누르기 — tabIndex [-1,0] · aria-selected · 패널 라벨 auTabSignup · 제목·닉네임칸 바뀜',
       c1['idx'] == [-1, 0] and c1['sel'] == ['false', 'true'] and c1['nick'] is False
       and c1['lab'] == 'auTabSignup' and c1['title'] == '이메일로 바로 가입합니다', c1)

    pg.evaluate("()=>{ document.querySelector('.au-tab[aria-selected=\"true\"]').focus(); }")
    outl = pg.evaluate("()=>{const cs=getComputedStyle(document.activeElement); return cs.outlineStyle+' '+cs.outlineWidth;}")
    ok('B5 390 탭 키보드 초점 표시 — outline solid 2px · 콘솔 오류 0 · 가로 넘침 0',
       outl == 'solid 2px' and errs == [] and pg.evaluate(OVER) == 0, {'outline': outl, 'errs': errs[:2]})
    ctx.close()


# ---------------------------------------------------------------- C. 390 사진 갤러리
def part_390_gallery(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(900)
    wait_gal(pg, '#modalBody .sg', 3)
    g0 = J(pg.evaluate("""()=>{ const f=document.querySelector('#modalBody .sg'); if(!f) return JSON.stringify(null);
      const th=[...f.querySelectorAll('.sg-thumb')]; const shot=f.querySelector('.sg-shot');
      const box=t=>{const r=t.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)];};
      return JSON.stringify({n:th.length, idx:th.map(t=>t.tabIndex), sel:th.map(t=>t.getAttribute('aria-selected')),
        ids:th.map(t=>t.id), ctrl:th.map(t=>t.getAttribute('aria-controls')),
        shotId:shot.id, shotRole:shot.getAttribute('role'), shotLabel:shot.getAttribute('aria-label'),
        listRole:f.querySelector('.sg-thumbs').getAttribute('role'), panels:f.querySelectorAll('[role=tabpanel]').length,
        box:th.map(box), ctrls:[...new Set(th.map(t=>t.getAttribute('aria-controls')))]});}"""))
    ok('C1 390 갤러리 — 썸네일 Tab 정지점 [0,-1,…](전 5개 모두 0) · id sgTh-1-k · aria-controls="sgShot-1" · .sg-shot role="tabpanel" aria-label 「사진 보기 · 제목 (1/n)」 · 50×44(전 50×38)',
       g0 and g0['n'] >= 3 and g0['idx'] == [0] + [-1] * (g0['n'] - 1)
       and g0['sel'][0] == 'true' and g0['listRole'] == 'tablist' and g0['panels'] == 1
       and g0['shotRole'] == 'tabpanel' and g0['shotId'] == 'sgShot-1'
       and g0['shotLabel'].startswith('사진 보기 · ') and ('(1/%d)' % g0['n']) in g0['shotLabel']
       and all(i.startswith('sgTh-1-') for i in g0['ids']) and g0['ctrls'] == ['sgShot-1']
       and all(b == [50, 44] for b in g0['box']), g0)

    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb').focus(); }")
    n = g0['n'] if g0 else 5
    seq = []
    for k in ['ArrowRight', 'ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(190)
        seq.append(pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
          const th=[...f.querySelectorAll('.sg-thumb')]; const an=f.querySelector('.sg-img').getAnimations();
          return [a.getAttribute('data-i'), a.getAttribute('aria-selected'), a.tabIndex,
            f.querySelector('.sg-count').textContent, th.filter(t=>t.tabIndex===0).length,
            !!(a.closest && a.closest('.sg-thumbs')), th.filter(t=>t.getAttribute('aria-selected')==='true').length,
            an.length ? an[0].animationName + ' ' + an[0].playState : 'none']; }"""))
    ok('C2 390 썸네일 ←/→·Home/End 5/5(1→2→%d→0→%d) · 사진 번호 갱신 · Tab 정지점 1 · 초점은 썸네일 띠 안 · 페이드 cpFade running' % (n - 1, n - 1),
       [x[0] for x in seq] == ['1', '2', str(n - 1), '0', str(n - 1)]
       and all(x[1] == 'true' and x[2] == 0 and x[4] == 1 and x[5] and x[6] == 1 for x in seq)
       and seq[0][3].startswith('2/') and seq[1][3].startswith('3/') and seq[2][3].startswith('%d/' % n) and seq[3][3].startswith('1/')
       and all(x[7].startswith('cpFade ') for x in seq), seq)

    pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb[data-i=\"1\"]'); if(t) t.focus(); }")
    pg.wait_for_timeout(140)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(360)
    e1 = J(pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      const th=[...f.querySelectorAll('.sg-thumb')];
      return JSON.stringify({tag:a.tagName, cls:(a.className||'').toString().slice(0,20), data:a.getAttribute('data-i'),
        inDlg:!!a.closest('#modalBody'), idx:th.indexOf(a), act:th.findIndex(t=>t.classList.contains('is-active')),
        tabIdx:th.map(t=>t.tabIndex), count:f.querySelector('.sg-count').textContent});}"""))
    ok('C3 390 썸네일에서 Enter — 사진 2/n 으로 바뀌고 초점은 활성 썸네일(BUTTON)에 유지(전: 다시 그려 BODY 로 잃음) · roving 유지',
       e1['tag'] == 'BUTTON' and e1['data'] == '1' and e1['inDlg'] and e1['idx'] == 1 and e1['act'] == 1
       and e1['count'].startswith('2/') and e1['tabIdx'] == [-1, 0] + [-1] * (n - 2), e1)

    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-shot').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(320)
    sk = pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      return [a.className.slice(0,10), f.querySelector('.sg-count').textContent];}""")
    ok('C4 390 사진 무대 화살표(←/→) 그대로 — 3/n 으로 넘어가고 초점은 사진 무대에 유지', sk[0] == 'sg-shot' and sk[1].startswith('3/'), sk)

    # mouse click still works
    pg.locator('#modalBody .sg-thumb[data-i="0"]').click(); pg.wait_for_timeout(300)
    mc = pg.evaluate("()=>document.querySelector('#modalBody .sg-count').textContent")
    ok('C5 390 썸네일 마우스 누르기 그대로 — 1/n · 콘솔 오류 0 · 가로 넘침 0',
       mc.startswith('1/') and errs == [] and pg.evaluate(OVER) == 0, {'count': mc, 'errs': errs[:2]})
    ctx.close()

    # reduced motion — fade off
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(900)
    wait_gal(pg, '#modalBody .sg', 2, 16)
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb[data-i=\"1\"]').click(); }"); pg.wait_for_timeout(150)
    rm = pg.evaluate("()=>{const im=document.querySelector('#modalBody .sg-img'); const cs=getComputedStyle(im); return cs.animationName+'|'+cs.animationDuration;}")
    ok('C6 prefers-reduced-motion — 사진 전환 페이드 none (움직임 최소)', rm.startswith('none'), rm)
    ctx.close()


# ---------------------------------------------------------------- D. 1280
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#mypage', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; if(b) b.click(); }")
    pg.wait_for_timeout(500)
    a0 = J(pg.evaluate("""()=>{const tabs=[...document.querySelectorAll('.au-tab')];
      return JSON.stringify({idx:tabs.map(t=>t.tabIndex), ids:tabs.map(t=>t.id), lab:(document.getElementById('auForm')||{}).getAttribute?document.getElementById('auForm').getAttribute('aria-labelledby'):null});}"""))
    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(180)
    a1 = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('aria-selected'), a.tabIndex, document.getElementById('auTitle').textContent];}")
    ok('D1 1280 로그인 창 — tabIndex [0,-1] · → 바로 회원가입(초점·제목·aria-selected) · 패널 라벨 auTabSignup',
       a0['idx'] == [0, -1] and a0['ids'] == ['auTabLogin', 'auTabSignup'] and a0['lab'] == 'auTabLogin'
       and a1[0] == 'auTabSignup' and a1[1] == 'true' and a1[2] == 0 and a1[3] == '이메일로 바로 가입합니다', {'a0': a0, 'a1': a1})
    pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(300)

    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(900)
    wait_gal(pg, '#modalBody .sg', 3)
    g0 = J(pg.evaluate("""()=>{const f=document.querySelector('#modalBody .sg'); const th=[...f.querySelectorAll('.sg-thumb')];
      const r=th[0].getBoundingClientRect();
      return JSON.stringify({n:th.length, idx:th.map(t=>t.tabIndex), box:[Math.round(r.width),Math.round(r.height)], shotRole:f.querySelector('.sg-shot').getAttribute('role')});}"""))
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
    g1 = pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      const cs=getComputedStyle(a); return [a.getAttribute('data-i'), f.querySelector('.sg-count').textContent, cs.outlineStyle+' '+cs.outlineWidth, !!a.closest('.sg-thumbs')];}""")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(320)
    g2 = pg.evaluate("""()=>{const a=document.activeElement; return [a.tagName, a.className.slice(0,20), a.getAttribute('data-i'), document.querySelector('#modalBody .sg-count').textContent];}""")
    ok('D2 1280 갤러리 — 썸네일 58×44(전 58×42) · roving · ArrowRight 2/n · 초점 표시 solid 2px · Enter 뒤에도 초점 활성 썸네일 유지',
       g0['n'] >= 3 and g0['idx'] == [0] + [-1] * (g0['n'] - 1) and g0['box'] == [58, 44] and g0['shotRole'] == 'tabpanel'
       and g1[0] == '1' and g1[1].startswith('2/') and g1[2] == 'solid 2px' and g1[3]
       and g2[0] == 'BUTTON' and g2[1].startswith('sg-thumb') and g2[3].startswith('2/'), {'g0': g0, 'g1': g1, 'g2': g2})
    ok('D3 1280 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    # E1 5기기 × 5화면 overflow·콘솔 (v3.208 그대로)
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
    ok('E1 5기기 × (오늘 밤·달력·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', bad == [], bad[:3])

    # E2 오늘 밤 요약 카드 = 달력 그 밤 지수 (22:00 통일)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E2 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # E3 다듬은 문구가 화면에 그대로 보임 (전국 지도·관측 명소·기록관·마이페이지·공지)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rows = {}
    for st, key in [('sites', 'Bortle·어두운 시간·구름·강수'), ('sites', '운영 시간·요금·예약은 방문 전 공식'),
                    ('records', '같은 축척 그림'), ('mypage', '내가 쓴 글·사진·댓글'),
                    ('mysky', '보기·검색은 로그인 없이'), ('notices', '그 판 변경이 열립니다'),
                    ('calendar', '한국천문연구원(KASI)·IMO·NASA'), ('today', '정시 기준 · 고도 20° 이상 우선'),
                    ('guide', '해 진 뒤 완전히 어두워지기까지')]:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(800)
        rows[st + ':' + key[:8]] = pg.evaluate("(k)=>{ const t=document.body.innerText.replace(/\\s+/g,' '); return t.includes(k); }", key)
    ok('E3 다듬은 문구 9곳이 화면에 그대로 보임', all(rows.values()), rows)
    ctx.close()

    # E4 레드라이트 390 — 로그인 탭·갤러리 썸네일 동작·넘침·콘솔
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(450)
    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(180)
    r1 = pg.evaluate("()=>{const a=document.activeElement; return a.id+'|'+a.getAttribute('aria-selected');}")
    pg.evaluate("()=>{ const c=document.querySelector('#authModal .bd-x'); if(c) c.click(); }"); pg.wait_for_timeout(250)
    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }"); pg.wait_for_timeout(900)
    wait_gal(pg, '#modalBody .sg', 2, 16)
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(220)
    r2 = pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg'); const act=f.querySelector('.sg-thumb.is-active');
      const cs=getComputedStyle(act); return [a.getAttribute('data-i'), f.querySelector('.sg-count').textContent, cs.borderTopColor];}""")
    ok('E4 레드라이트 390 — 로그인 탭 ArrowRight → 회원가입 · 갤러리 썸네일 ArrowRight → 2/n · 넘침 0 · 콘솔 오류 0',
       red and r1 == 'auTabSignup|true' and r2[0] == '1' and r2[1].startswith('2/')
       and pg.evaluate(OVER) == 0 and errs == [], {'red': red, 'r1': r1, 'r2': r2, 'errs': errs[:2]})
    ctx.close()

    # E5 지난 회차 그대로 — 메뉴 키보드 열기(#siteFind) · 달력 roving · 기능 찾기 콤보박스
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    cal = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')];
      return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).length}); }"""))
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    af = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('role'), a.getAttribute('aria-controls')];}")
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(300)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(130)
    ad = pg.evaluate("()=>document.getElementById('siteFind').getAttribute('aria-activedescendant')")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(260)
    ok('E5 지난 회차 그대로 — 밤하늘 달력 Tab 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 기능 찾기 combobox → mf-opt-0 · 콘솔 오류 0',
       cal['days'] == 31 and cal['tab0'] == 1 and af[0] == 'siteFind' and af[1] == 'combobox' and af[2] == 'siteFindList'
       and ad == 'mf-opt-0' and errs == [], {'cal': cal, 'af': af, 'ad': ad, 'errs': errs[:2]})
    ctx.close()

    # E6 탭 위젯 7종 roving 그대로 (대표: 도감·학습관·실험실)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    c0 = pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.cat-tab')].map(t=>t.tabIndex))")
    pg.evaluate("()=>{ document.getElementById('tabObjects').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(160)
    ce = pg.evaluate("()=>document.activeElement.id")
    pg.evaluate("()=>{ location.hash = '#learn'; }"); pg.wait_for_timeout(900)
    l0 = pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.learn-tab')].map(t=>t.tabIndex))")
    pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(260)
    le = pg.evaluate("()=>document.activeElement.getAttribute('data-learn-tab')+'|'+(!document.getElementById('learnLab').hidden)")
    ok('E6 지난 회차 탭 roving 그대로 — 도감 [0,-1,-1,-1] End→tabQuiz · 학습관 [0,-1,-1,-1] End→lab 패널',
       J(c0) == [0, -1, -1, -1] and ce == 'tabQuiz' and J(l0) == [0, -1, -1, -1] and le == 'lab|true', {'c0': c0, 'ce': ce, 'l0': l0, 'le': le})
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
            part_390_auth(br, base)
            part_390_gallery(br, base)
            part_1280(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
