#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.207 → v3.208 — 「기능 찾기 ARIA 콤보박스 · 탭 위젯 7종 키보드(←/→·Home/End·roving) · 문구 다듬기 · 학습관 탭 페이드」

  08시 회차(실행 08:05~). 수정 전 v3.207 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · audit_flows 30/30 · audit_v3152 0 · 레드라이트 0)
  남현님 요청 ① 디자인·UI 와 ② 안내·문구 를 기능 찾기의 ARIA 연결(후속), 다른 화면·위젯의 탭 키보드 접근성,
  학습관 탭 전환 페이드, 안내 문구의 군더더기에서 찾았습니다.

    ① 🔎 기능 찾기(#siteFind) — 화면 낭독기 연결 없음(role·aria-expanded·aria-controls·aria-activedescendant
       모두 null · 목록 role="list" · 항목 role·id·aria-selected 없음) → 검색창 role="combobox" ·
       aria-autocomplete="list" · aria-controls="siteFindList" · aria-expanded · 결과 role="listbox" ·
       항목 role="option" id="mf-opt-N" aria-selected · 지금 고른 결과를 aria-activedescendant 로.
    ② ⌨ 탭 묶음 7종 — 오늘 밤 장비 단계 · 도감(Home/End 없음) · 학습관 탭 · 교육 단계 · 천문학사 보기 ·
       실험실 계산기 · 마이페이지 「내가 남긴 것」: Tab 정지점이 탭 수만큼(4·4·5·2·4·3) → 묶음마다 1 ·
       ArrowRight/Left·Home/End 이동 0 → 모두 · 고르면 활성화(aria-selected·패널) · 도감 End/Home 0/2 → 2/2.
    ③ ✍ 안내 문구 5줄 428 → 370자(13.6%↓), 숫자·조건·동작 그대로.
    ④ 🌙 학습관 탭을 바꿀 때 본문이 툭 바뀜(animation none) → 허브 탭과 같은 페이드(learnIn .2s),
       prefers-reduced-motion 이면 none.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3208.py
  실서버: python3 tools/test_v3208.py https://parallax-kr.vercel.app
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
ACT = r"""() => { const a = document.activeElement; if (!a) return JSON.stringify(null);
  return JSON.stringify({tag: a.tagName, id: a.id || '', cls: (a.className || '').toString().slice(0, 30),
    t: (a.innerText || a.getAttribute('aria-label') || a.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 26),
    inMenu: !!(a.closest && a.closest('#moreMenu'))}); }"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    mypage = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    sf = (ROOT / 'sitefind.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.208 (APP_PATCH 118 · RELEASE 39)',
       "const APP_PATCH = '118'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.3', "var VERSION = '2026-12-20.3'" in sw)

    ok('A3 index.html — #siteFind role="combobox" · aria-autocomplete · aria-expanded · aria-controls="#siteFindList" · 목록 role="listbox"',
       'id="siteFind"' in idx and 'role="combobox"' in idx and 'aria-autocomplete="list"' in idx
       and 'aria-expanded="false" aria-controls="siteFindList"' in idx
       and 'id="siteFindList" role="listbox" aria-label="기능 찾기 결과"' in idx, '')

    ok('A4 sitefind.js — 항목 role="option" id="mf-opt-N" aria-selected · aria-expanded · aria-activedescendant (지우기 포함)',
       """return '<a class="mf-item" id="mf-opt-' + n + '" role="option" aria-selected="false" href="#" data-mf="' + n + '">' +""" in sf
       and "inp.setAttribute('aria-expanded', ST.rows.length ? 'true' : 'false');" in sf
       and "inp.setAttribute('aria-activedescendant', items[ST.act].id);" in sf
       and "a.setAttribute('aria-selected', n === ST.act ? 'true' : 'false');" in sf
       and "if (id) inp.setAttribute('aria-activedescendant', id);\n      else inp.removeAttribute('aria-activedescendant');" in sf
       and "if (inp) inp.setAttribute('aria-expanded', 'false');" in sf, '')

    tier_seg = app[app.index('function renderTargets(c) {'):app.index('const recs = recommend(c, state.equip, 10);')]
    ok('A5 app.js — 장비 단계 탭: tabindex roving · #tierTabs keydown(←/→·Home/End) · 다시 그린 같은 단계로 초점',
       """tabindex="' + (t.level === state.equip ? '0' : '-1') + '">""" in tier_seg
       and 'if (!tierEl.__tierKeys)' in tier_seg
       and "if (k !== 'ArrowRight' && k !== 'ArrowLeft' && k !== 'Home' && k !== 'End') return;" in tier_seg
       and "const nb = $$('#tierTabs .tier-tab').filter(function (b) { return b.getAttribute('data-tier') === lv; })[0];\n        if (nb) nb.focus();" in tier_seg, '')

    cat_seg = app[app.index("if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft' && e.key !== 'Home' && e.key !== 'End') return;"):]
    ok('A6 app.js — 도감 탭 Home/End 추가 (←/→ 그대로)',
       "if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft' && e.key !== 'Home' && e.key !== 'End') return;" in app
       and "const n = e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1" in app, '')

    lab_seg = app[app.index('// 랩 탭'):app.index('// 계산기 입력')]
    ok('A7 app.js — 실험실 계산기 탭: roving(tabIndex) · keydown(←/→·Home/End) · 초기 활성 하나만 0',
       'x.tabIndex = on ? 0 : -1;          // v3.208 — 한 묶음에 Tab 정지점 하나(roving)' in lab_seg
       and 't.addEventListener(\'keydown\', function (e) {' in lab_seg
       and "if (k !== 'ArrowRight' && k !== 'ArrowLeft' && k !== 'Home' && k !== 'End') return;" in lab_seg
       and "x.tabIndex = x.classList.contains('is-active') ? 0 : -1;" in lab_seg, '')

    ok('A8 learn.js — 학습관 탭: activateTab roving · initTabs keydown(←/→·Home/End) · 초기 활성 하나만 0',
       'x.tabIndex = on ? 0 : -1;           // v3.208 — 한 묶음에 Tab 정지점 하나(roving)' in learn
       and "t.addEventListener('keydown', function (e) {\n        var k = e.key;\n        if (k !== 'ArrowRight' && k !== 'ArrowLeft' && k !== 'Home' && k !== 'End') return;\n        var i = tabs.indexOf(t);" in learn
       and "var curTab = tabs.filter(function (x) { return x.classList.contains('is-active'); })[0] || tabs[0];" in learn, '')

    ok('A9 learn.js — 교육 단계 칩: 생성·renderLevel roving · chips keydown(←/→·Home/End)',
       'b.tabIndex = (k === currentLevel ? 0 : -1);' in learn
       and 'b.tabIndex = on ? 0 : -1;         // v3.208 — 한 묶음에 Tab 정지점 하나(roving)' in learn
       and "chips.addEventListener('keydown', function (e) {" in learn
       and "var list = $$('.learn-level', chips);" in learn, '')

    ok('A10 learn.js — 천문학사 보기 탭: tabindex 0/-1 · 클릭 roving · root keydown(←/→·Home/End)',
       'data-hview="era" role="tab" aria-selected="true" tabindex="0"' in learn
       and 'data-hview="who" role="tab" aria-selected="false" tabindex="-1"' in learn
       and 'x.tabIndex = on ? 0 : -1;       // v3.208 — 한 묶음에 Tab 정지점 하나(roving)' in learn
       and "root.addEventListener('keydown', function (e) {\n      var v = e.target.closest('[data-hview]');" in learn, '')

    ok('A11 mypage.js — 「내가 남긴 것」 탭: tabHtml roving · #mpTabs keydown(←/→·Home/End)',
       'b.tabIndex = on ? 0 : -1;           // v3.208 — 한 묶음에 Tab 정지점 하나(roving)' in mypage
       and "var mpTabs = sec.querySelector('#mpTabs');" in mypage
       and "mpTabs.addEventListener('keydown', function (e) {" in mypage
       and "var list = Array.prototype.slice.call(mpTabs.querySelectorAll('[data-mp-tab]'));" in mypage, '')

    ok('A12 index.html — 실험실 탭·마이페이지 탭 초기 tabindex(활성 0 · 나머지 -1)',
       'data-tab="exposure" aria-selected="true" tabindex="0"' in idx
       and idx.count('role="tab" data-tab=') == 4 and idx.count('data-tab="') == 4
       and idx.count('data-tab="optics" aria-selected="false" tabindex="-1"') == 1
       and idx.count('data-tab="magnitude" aria-selected="false" tabindex="-1"') == 1
       and idx.count('data-tab="fov" aria-selected="false" tabindex="-1"') == 1
       and 'data-mp-tab="posts" tabindex="0"' in idx
       and 'data-mp-tab="photos" tabindex="-1"' in idx and 'data-mp-tab="comments" tabindex="-1"' in idx, '')

    ok('A13 styles.css — 학습관 탭 전환 페이드(.learn-panel:not([hidden]), learnIn .2s) · reduced-motion none',
       '.learn-panel:not([hidden]) { animation: learnIn .2s cubic-bezier(.22, 1, .36, 1) backwards; }' in css
       and '@keyframes learnIn {' in css
       and '@media (prefers-reduced-motion: reduce) { .learn-panel:not([hidden]) { animation: none; } }' in css, '')

    ok('A14 data-notices.js — v3.208 · 공지 180개 · 2026-12-20 생성',
       ntc.count('"v": "3.208"') == 1 and ntc.count('"v": "3.207"') == 1
       and re.search(r'생성 2026-12-20 · 180개', ntc) is not None and ntc.count('"i": ') == 180,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A15 %s 표기 v3.208' % f, '>PARALLAX v3.208</p>' in html)
    ok('A16 단일 파일판 — 콤보박스 ARIA · 탭 키보드 · 페이드 · 판 v3.208',
       'role="combobox"' in single and 'id="siteFindList" role="listbox"' in single
       and 'const nb = $$(\'#tierTabs .tier-tab\').filter' in single
       and 'b.tabIndex = on ? 0 : -1;' in single and '.learn-panel:not([hidden]) { animation: learnIn .2s' in single
       and '>PARALLAX v3.208</p>' in single, '')
    ok('A17 README 첫 절이 08시 v3.208',
       readme.lstrip().startswith('## 2026-12-20 08시') and '「v3.208」' in readme[:3000], readme[:60])
    ok('A18 일정·정보 최종 확인일 2026.12.20 그대로',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx, '')
    ok('A19 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))
    ok('A20 안내 문구 5줄 다듬기 — 새 문장 있고 옛 문장 없음(숫자·조건·동작 그대로)',
       idx.count('머리 위 하늘 전체를 한 장에 펼칩니다. 은하수·별·행성·달을 누르면 고도·방위·출몰 시각이 열리고, 아래 도크로 밤새 움직임을 재생합니다.') == 1
       and idx.count('관측 후기·장비·궁금한 것을 나눕니다. 글마다 👍 공감과 댓글. 욕설·광고·개인정보(주소·전화번호)는 쓰지 말아 주세요.') == 1
       and idx.count('천문학 발견·천체 현상·로켓 발사·우주탐사 소식. 기사를 누르면 요약과 원문 링크가 열리고, 인터넷이 끊겨도 최근 소식은 남습니다.') == 1
       and idx.count('별 점상 노출, 망원경 배율·시야·사출동공, 등급·거리 변환을 실제 공식으로 계산합니다. 노출을 바꾸면 <b>별이 늘어나는 모습을 그림</b>으로 보입니다.') == 1
       and idx.count('세 단계로 오늘 밤 하늘을 엽니다. 카드를 누르면 그 화면으로 바로 가고, 버튼·제스처는 맨 아래 <b>조작 사전</b>에 한 줄씩 있습니다.') == 1
       and '은하수, 별, 행성, 달을 누르면 고도와 방위, 출몰 시각이' not in idx
       and '관측 후기, 장비와 요령,' not in idx
       and '천문학 발견, 천체 현상, 로켓 발사, 우주탐사 소식을 모았습니다.' not in idx
       and '<b>별이 얼마나 늘어나는지 그림</b>' not in idx
       and '아래 카드에서 필요한 기능을 누르면' not in idx, '')


# ---------------------------------------------------------------- B·C. 390 — 기능 찾기 + 탭 6종
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)

    # ---- B 기능 찾기 ARIA
    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    s0 = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return JSON.stringify({role:i.getAttribute('role'), exp:i.getAttribute('aria-expanded'), ctrl:i.getAttribute('aria-controls'),
        auto:i.getAttribute('aria-autocomplete'), actd:i.getAttribute('aria-activedescendant'),
        listRole:l.getAttribute('role'), listLabel:l.getAttribute('aria-label'), focus:document.activeElement.id});}"""))
    ok('B1 390 기능 찾기 — 검색창 role="combobox" · aria-autocomplete="list" · aria-expanded="false" · aria-controls="siteFindList" · 목록 role="listbox"',
       s0['role'] == 'combobox' and s0['auto'] == 'list' and s0['exp'] == 'false' and s0['ctrl'] == 'siteFindList'
       and s0['listRole'] == 'listbox' and s0['listLabel'] == '기능 찾기 결과' and s0['focus'] == 'siteFind'
       and s0['actd'] is None, s0)

    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(320)
    s1 = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'),it=l.querySelector('.mf-item');
      return JSON.stringify({exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), hidden:l.hidden,
        n:l.querySelectorAll('.mf-item').length, itemRole:it?it.getAttribute('role'):null, itemId:it?it.id:null,
        itemSel:it?it.getAttribute('aria-selected'):null, actdTarget:(i.getAttribute('aria-activedescendant')||'')});}"""))
    ok('B2 390 검색어 「달력」 — aria-expanded="true" · 목록 펼침 · 항목 role="option" id="mf-opt-0" aria-selected="false" · 아직 고른 항목 없음',
       s1['exp'] == 'true' and s1['hidden'] is False and s1['n'] == 1 and s1['itemRole'] == 'option'
       and s1['itemId'] == 'mf-opt-0' and s1['itemSel'] == 'false' and s1['actd'] is None, s1)

    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(130)
    s2 = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'),it=l.querySelector('.mf-item');
      return JSON.stringify({actd:i.getAttribute('aria-activedescendant'), itemSel:it.getAttribute('aria-selected'),
        act:it.classList.contains('is-act'), target:!!document.getElementById(i.getAttribute('aria-activedescendant')||'x'),
        focus:document.activeElement.id});}"""))
    ok('B3 390 ArrowDown — aria-activedescendant="mf-opt-0" · 항목 aria-selected="true" · .is-act · 초점은 검색창에 유지',
       s2['actd'] == 'mf-opt-0' and s2['itemSel'] == 'true' and s2['act'] and s2['target'] and s2['focus'] == 'siteFind', s2)

    pg.fill('#siteFind', 'zzzz'); pg.wait_for_timeout(300)
    s3 = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return JSON.stringify({exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), hidden:l.hidden});}"""))
    ok('B4 390 맞는 결과 없음 — aria-expanded="false" · aria-activedescendant 지움 · 목록 숨김',
       s3['exp'] == 'false' and s3['actd'] is None and s3['hidden'] is True, s3)

    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(300)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    s4 = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList');
      return JSON.stringify({hash:location.hash, menuHidden:document.getElementById('moreMenu').hidden,
        exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), listHidden:l.hidden, q:i.value});}"""))
    ok('B5 390 결과에서 Enter — 「관측 계획」으로 이동 · 메뉴 닫힘 · aria-expanded="false" · aria-activedescendant 지움 · 검색어 비움',
       s4['hash'] == '#calendar' and s4['menuHidden'] is True and s4['exp'] == 'false'
       and s4['actd'] is None and s4['listHidden'] is True and s4['q'] == '', s4)
    ok('B6 390 기능 찾기 — 콘솔 오류 0 · 가로 넘침 0', errs == [] and pg.evaluate(OVER) == 0, errs[:2])

    # ---- C 탭 6종 (same page, hash 이동)
    pg.evaluate("()=>{ location.hash = '#today'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(700)
    t0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('#tierTabs .tier-tab')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ document.querySelector('#tierTabs .tier-tab[tabindex=\"0\"]').focus(); }")
    seq = []
    for k in ['ArrowRight', 'ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(160)
        seq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.innerText.trim(), a.getAttribute('aria-selected'), a.tabIndex, a.getAttribute('data-tier'), String(OneulBam.state.equip)];}"))
    ok('C1 390 오늘 밤 장비 단계 탭 — Tab 정지점 [0,-1,-1,-1](전 4개) · ←/→·End·Home 5/5 이동·활성화(쌍안경→망원경→스마트폰·카메라→맨눈→스마트폰·카메라)',
       t0 == [0, -1, -1, -1]
       and [x[0] for x in seq] == ['쌍안경', '망원경', '스마트폰·카메라', '맨눈', '스마트폰·카메라']
       and all(x[1] == 'true' and x[2] == 0 and x[3] == x[4] for x in seq), {'tabidx': t0, 'seq': seq})

    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ document.getElementById('tabObjects').focus(); }")
    cseq = []
    for k in ['ArrowRight', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(140)
        cseq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('aria-selected'), a.tabIndex];}"))
    ok('C2 390 도감 탭 — ArrowRight → tabConst · End → tabQuiz · Home → tabObjects (End/Home 전 0/2 → 2/2)',
       cseq[0][0] == 'tabConst' and cseq[1][0] == 'tabQuiz' and cseq[2][0] == 'tabObjects'
       and all(x[1] == 'true' and x[2] == 0 for x in cseq), cseq)

    pg.evaluate("()=>{ location.hash = '#learn'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(1000)
    l0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.learn-tab')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
    lseq = []
    for k in ['ArrowRight', 'ArrowRight', 'ArrowRight', 'Home', 'End', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(230)
        lseq.append(pg.evaluate("""()=>{const a=document.activeElement; return [a.getAttribute('data-learn-tab'), a.getAttribute('aria-selected'), a.tabIndex,
          !document.getElementById('learnCurriculum').hidden, !document.getElementById('learnHistory').hidden, !document.getElementById('learnLab').hidden];}"""))
    ok('C3 390 학습관 탭 — Tab 정지점 [0,-1,-1,-1](전 4개) · 6키 6/6: Q&A → 천문학사 → 실험실 → Home 교육과정 → End 실험실 → ← 천문학사 + 패널 전환',
       l0 == [0, -1, -1, -1]
       and [x[0] for x in lseq] == ['qna', 'history', 'lab', 'curriculum', 'lab', 'history']
       and all(x[1] == 'true' and x[2] == 0 for x in lseq)
       and lseq[0][3] is False and lseq[1][4] is True and lseq[2][5] is True and lseq[3][3] is True and lseq[5][4] is True,
       {'tabidx': l0, 'seq': lseq})
    outl = pg.evaluate("()=>{const a=document.activeElement; const cs=getComputedStyle(a); return cs.outlineStyle+' '+cs.outlineWidth;}")
    ok('C4 390 학습관 탭 키보드 초점 표시 — outline solid 2px', outl == 'solid 2px', outl)

    pg.evaluate("()=>{ document.querySelector('.learn-tab[data-learn-tab=\"curriculum\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(280)
    v0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.learn-level')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ const a=document.querySelector('.learn-level[tabindex=\"0\"]') || document.querySelector('.learn-level'); a.focus(); }")
    vseq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(190)
        vseq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.innerText.trim(), a.getAttribute('aria-selected'), a.tabIndex];}"))
    ok('C5 390 교육 단계 칩 — Tab 정지점 [0,-1,-1,-1,-1](전 5개) · 4키 4/4: 중등 → 대학 심화 → 초등 → 대학 심화',
       v0 == [0, -1, -1, -1, -1]
       and [x[0] for x in vseq] == ['🔭 중등', '🧪 대학 심화', '🌱 초등', '🧪 대학 심화']
       and all(x[1] == 'true' and x[2] == 0 for x in vseq), {'tabidx': v0, 'seq': vseq})

    pg.evaluate("()=>{ document.querySelector('.learn-tab[data-learn-tab=\"history\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    h0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.history-views [data-hview]')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ document.querySelector('[data-hview=\"era\"]').focus(); }")
    hseq = []
    for k in ['ArrowRight', 'ArrowLeft', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(190)
        hseq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.getAttribute('data-hview'), a.getAttribute('aria-selected'), a.tabIndex];}"))
    ok('C6 390 천문학사 보기 탭 — Tab 정지점 [0,-1](전 2개) · 4키 4/4: 천문학자별 → 시대순 → 천문학자별 → 시대순',
       h0 == [0, -1]
       and [x[0] for x in hseq] == ['who', 'era', 'who', 'era']
       and all(x[1] == 'true' and x[2] == 0 for x in hseq), {'tabidx': h0, 'seq': hseq})

    pg.evaluate("()=>{ location.hash = '#lab'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(800)
    b0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('.lab-tab')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ document.querySelector('.lab-tab').focus(); }")
    bseq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(160)
        bseq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.getAttribute('data-tab'), a.getAttribute('aria-selected'), a.tabIndex, (document.querySelector('.lab-panel.is-active')||{}).id];}"))
    ok('C7 390 실험실 계산기 탭 — Tab 정지점 [0,-1,-1,-1](전 4개) · 4키 4/4: 광학 → 시야 → 노출 → 시야 + 패널 전환',
       b0 == [0, -1, -1, -1]
       and [x[0] for x in bseq] == ['optics', 'fov', 'exposure', 'fov']
       and all(x[1] == 'true' and x[2] == 0 for x in bseq)
       and bseq[0][3] == 'tab-optics' and bseq[1][3] == 'tab-fov' and bseq[2][3] == 'tab-exposure', {'tabidx': b0, 'seq': bseq})
    lout = pg.evaluate("()=>{const a=document.activeElement; const cs=getComputedStyle(a); return cs.outlineStyle+' '+cs.outlineWidth;}")
    ok('C8 390 실험실 탭 키보드 초점 표시 — outline solid 2px · 콘솔 오류 0', lout == 'solid 2px' and errs == [], {'outline': lout, 'errs': errs[:2]})

    pg.evaluate("()=>{ location.hash = '#mypage'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(800)
    m0 = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('#mpTabs [data-mp-tab]')].map(t=>t.tabIndex))"))
    pg.evaluate("()=>{ document.querySelector('#mpTabs [data-mp-tab]').focus(); }")
    mseq = []
    for k in ['ArrowRight', 'End', 'Home', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(190)
        mseq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.getAttribute('data-mp-tab'), a.getAttribute('aria-selected'), a.tabIndex];}"))
    ok('C9 390 마이페이지 「내가 남긴 것」 탭 — Tab 정지점 [0,-1,-1](전 3개) · 4키 4/4: 내 사진 → 내 댓글 → 내 게시글 → 내 댓글',
       m0 == [0, -1, -1]
       and [x[0] for x in mseq] == ['photos', 'comments', 'posts', 'comments']
       and all(x[1] == 'true' and x[2] == 0 for x in mseq), {'tabidx': m0, 'seq': mseq})
    ok('C10 390 마이페이지 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- D. 1280
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1600)
    # sitefind combobox
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(300)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    s = J(pg.evaluate("""()=>{const i=document.getElementById('siteFind');
      return JSON.stringify({role:i.getAttribute('role'), exp:i.getAttribute('aria-expanded'), ctrl:i.getAttribute('aria-controls'), actd:i.getAttribute('aria-activedescendant')});}"""))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(260)
    pg.evaluate("()=>{ document.querySelector('#tierTabs .tier-tab').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(160)
    t1 = pg.evaluate("()=>{const a=document.activeElement; return a.innerText.trim()+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")
    ok('D1 1280 기능 찾기 콤보박스(role · aria-expanded="true" · aria-controls · aria-activedescendant="mf-opt-0") · 장비 탭 → 쌍안경',
       s['role'] == 'combobox' and s['exp'] == 'true' and s['ctrl'] == 'siteFindList' and s['actd'] == 'mf-opt-0'
       and t1 == '쌍안경|true|0', {'s': s, 't1': t1})

    pg.evaluate("()=>{ location.hash = '#catalog'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{ document.getElementById('tabObjects').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(140)
    ce = pg.evaluate("()=>document.activeElement.id")
    pg.keyboard.press('Home'); pg.wait_for_timeout(140)
    ch = pg.evaluate("()=>document.activeElement.id")
    ok('D2 1280 도감 탭 End → tabQuiz · Home → tabObjects', ce == 'tabQuiz' and ch == 'tabObjects', {'end': ce, 'home': ch})

    pg.evaluate("()=>{ location.hash = '#learn'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(260)
    le = pg.evaluate("()=>{const a=document.activeElement; return a.getAttribute('data-learn-tab')+'|'+a.getAttribute('aria-selected')+'|'+(!document.getElementById('learnLab').hidden);}")
    pg.keyboard.press('Home'); pg.wait_for_timeout(240)
    lh = pg.evaluate("()=>{const a=document.activeElement; return a.getAttribute('data-learn-tab')+'|'+(!document.getElementById('learnCurriculum').hidden);}")
    ok('D3 1280 학습관 탭 End → 실험실 패널 · Home → 교육과정 패널 · 넘침 0 · 콘솔 오류 0',
       le == 'lab|true|true' and lh == 'curriculum|true' and pg.evaluate(OVER) == 0 and errs == [], {'end': le, 'home': lh, 'errs': errs[:2]})

    pg.evaluate("()=>{ location.hash = '#lab'; window.scrollTo(0, 0); }"); pg.wait_for_timeout(750)
    pg.evaluate("()=>{ document.querySelector('.lab-tab').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(150)
    la = pg.evaluate("()=>{const a=document.activeElement; return a.getAttribute('data-tab')+'|'+a.getAttribute('aria-selected')+'|'+(document.querySelector('.lab-panel.is-active')||{}).id;}")
    ok('D4 1280 실험실 탭 ArrowRight → optics 패널 · 넘침 0', la == 'optics|true|tab-optics' and pg.evaluate(OVER) == 0, la)
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    # E1 마우스로 탭 누르기 — 그대로 동작
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.locator('#tierTabs .tier-tab').nth(1).click(); pg.wait_for_timeout(400)
    m1 = pg.evaluate("()=>{const b=document.querySelector('#tierTabs .tier-tab[aria-selected=\"true\"]'); return [b.innerText.trim(), b.tabIndex, String(OneulBam.state.equip), b.getAttribute('data-tier')];}")
    pg.evaluate("()=>{ location.hash = '#lab'; }"); pg.wait_for_timeout(750)
    pg.locator('.lab-tab[data-tab="magnitude"]').click(); pg.wait_for_timeout(200)
    m2 = pg.evaluate("()=>{const b=document.querySelector('.lab-tab[aria-selected=\"true\"]'); return [b.getAttribute('data-tab'), b.tabIndex, (document.querySelector('.lab-panel.is-active')||{}).id];}")
    ok('E1 마우스로 장비 단계·실험실 탭 누르기 그대로 — 선택·패널 바뀜 · roving 유지',
       m1[0] == '쌍안경' and m1[1] == 0 and m1[2] == m1[3] and m1[3] == '2' and m2[0] == 'magnitude' and m2[1] == 0 and m2[2] == 'tab-magnitude',
       {'tier': m1, 'lab': m2})
    ctx.close()

    # E2 학습관 탭 전환 페이드 + reduced-motion
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('.learn-tab[data-learn-tab=\"qna\"]').click(); }"); pg.wait_for_timeout(80)
    an = pg.evaluate("()=>{const p=document.getElementById('learnQna'); const cs=getComputedStyle(p); return cs.animationName+'|'+cs.animationDuration;}")
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('.learn-tab[data-learn-tab=\"qna\"]').click(); }"); pg.wait_for_timeout(80)
    anr = pg.evaluate("()=>{const p=document.getElementById('learnQna'); const cs=getComputedStyle(p); return cs.animationName;}")
    ok('E2 학습관 탭 전환 페이드 — learnIn 0.2s · prefers-reduced-motion 이면 none',
       an == 'learnIn|0.2s' and anr == 'none', {'normal': an, 'reduced': anr})
    ctx.close()

    # E3 레드라이트 390 — 학습관 탭 키보드·넘침·콘솔
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("()=>{ document.querySelector('.learn-tab').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(240)
    rl = pg.evaluate("()=>{const a=document.activeElement; return a.getAttribute('data-learn-tab')+'|'+a.getAttribute('aria-selected')+'|'+(!document.getElementById('learnLab').hidden);}")
    rc = pg.evaluate("()=>{const b=document.querySelector('.learn-tab.is-active'); const cs=getComputedStyle(b); return cs.color;} ")
    ok('E3 레드라이트 390 — 학습관 탭 End → 실험실 · 넘침 0 · 콘솔 오류 0 · 활성 탭 색 읽힘',
       red and rl == 'lab|true|true' and pg.evaluate(OVER) == 0 and errs == [] and rc not in ('', 'rgb(255, 255, 255)'),
       {'red': red, 'rl': rl, 'errs': errs[:2], 'color': rc})
    ctx.close()

    # E4 5기기 × 5화면 overflow·콘솔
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
    ok('E4 5기기 × (오늘 밤·달력·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', bad == [], bad[:3])

    # E5 오늘 밤 요약 카드 = 달력 그 밤 지수 (22:00 통일)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E5 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # E6 다듬은 문구가 화면에 그대로 보임 · 390 문단 줄 수 4줄 이하
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rows = {}
    for st, sel_key in [('skymap', '머리 위 하늘 전체를'), ('board', '관측 후기·장비'), ('news', '천문학 발견·천체'), ('lab', '별 점상 노출, 망원경'), ('manual', '세 단계로 오늘 밤')]:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(850)
        r = J(pg.evaluate("""(k) => { const subs=[...document.querySelectorAll('.section-sub')].filter(e=>e.getClientRects().length);
          const el=subs.find(e=>e.innerText.replace(/\\s+/g,' ').includes(k));
          if(!el) return JSON.stringify(null);
          const cs=getComputedStyle(el); const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.5;
          return JSON.stringify({n: Math.round(el.getBoundingClientRect().height/lh), t: el.innerText.trim().slice(0,20)}); }""", sel_key))
        rows[st] = r
    ok('E6 다듬은 문구 5개 화면에 그대로 · 390 문단 4줄 이하',
       all(rows[s] and 1 <= rows[s]['n'] <= 4 for s in ('skymap', 'board', 'news', 'lab', 'manual')), rows)
    ctx.close()

    # E7 지난 회차 키보드 — 메뉴 키보드 열기(#siteFind) · 달력 roving 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    cal = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')];
      return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).length}); }"""))
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    af = J(pg.evaluate(ACT))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    ok('E7 지난 회차 그대로 — 밤하늘 달력 탭 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 콘솔 오류 0',
       cal['days'] == 31 and cal['tab0'] == 1 and af['id'] == 'siteFind' and af['inMenu'] and errs == [], {'cal': cal, 'af': af, 'errs': errs[:2]})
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
            part_390(br, base)
            part_1280(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
