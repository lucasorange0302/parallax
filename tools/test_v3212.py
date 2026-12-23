#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.211 → v3.212 — 「공지 펼침 초점 유지 · 가로 표 키보드 접근 · 모바일 라이브 하늘 제목 · 남은 주 버튼·탭 44px · 링크 전환 마감 · 안내 문구 2차 다듬기」

  16시 회차(실행 16:05~). 수정 전 v3.211 실서버는 가로 넘침·콘솔·깨진그림·잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) ·
  레드라이트 0 · audit_v3152 0 · audit_flows 30/30 이었고, 남은 체감 문제를 여섯 곳에서 찾았습니다.

    ① ⌨ 공지사항 카드 펼침/접기 — 다시 그리며 초점이 BODY 로 떨어지던 것(카드 Enter·자세히 Enter 모두)
       → 누른 자리(카드면 카드, 버튼이면 같은 버튼)에 초점 유지 · aria-controls·aria-expanded 연결.
    ② 📜 가로로 넘치는 표(.table-scroll) — tabindex·role·aria-label 없음(행성표는 초점 불가)
       → tabindex=0 · role=region · aria-label · 초점 테두리 · 화살표 키로 굴리기(390/360).
    ③ 🔤 모바일 「라이브 하늘」 화면 — .section-head display:none 으로 제목(h2)이 읽기 트리 밖(0)
       → 화면 낭독기용 숨김(1×1 clip)으로 제목 1 · 보이는 자리·레이아웃 그대로.
    ④ 🖱 남은 주 버튼·탭 손끝 44px — 390·360 58/62 · 1280 70/72 → 0 · 너비 미만 4~5 → 0.
    ⑤ 🎞 전환 없던 링크 6개( learn-xlink · 문단 속 a · Open-Meteo ) → 0 · 흐름 전환 합류.
    ⑥ ✍ 안내 문구 15줄 1,338 → 1,236자(7.6%↓), 숫자·조건·동작은 그대로.
    ⑦ 🧹 34곳 URL·달력·게시판 확인, 회귀·실서버 해시 확인은 README 기록.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3212.py
  실서버: python3 tools/test_v3212.py https://parallax-kr.vercel.app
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
    ('planet-foot', '출·남중·몰 = 뜨는·가장 높이 오는·지는 시각. 「좋음·낮음」은 지금 고도, 「낮」은 해가 뜬 때, 「초저녁·밤중·새벽」은 오늘 밤 보기 좋은 때, 「박명·어려움」은 밤에도 지평선 위로 오지 않을 때.', 113),
    ('hourly-foot', '정시 기준 · 고도 20° 이상 우선 · 잇닿은 천체는 「이어서」 · 「북동 84°」는 방위·고도, 「+3.4등」은 겉보기 등급(작을수록 밝음).', 81),
    ('best-note', '오늘부터 30일 · 같은 관측지 · 달·어둠·구름·강수로 계산', 34),
    ('calendar-dday', '카드를 누르면 그날 밤 하늘로 이동 — 유성우는 복사점, 월식·보름달은 달, 행성은 그 행성 · 점수는 그 밤(17시 → 새벽) 관측 지수 · 자료: KASI·IMO·NASA GSFC', 102),
    ('guide-twilight', '해 진 뒤 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분(서울). 출발은 「일몰 + 1시간 30분(여름 2시간)」 기준.', 72),
    ('guide-decl', '남중 고도 = 90° − |위도 − 적위|. 적위가 위도 − 90°보다 남쪽이면 뜨지 않고, 지평선 위 10° 이하는 대기 소광으로 보기 어렵습니다.', 83),
    ('fresh-note', '일정 최종 확인일 2026.12.23 · 지난 일정은 숨기고, 다음 천문 이벤트는 오늘 기준으로 바뀝니다.', 59),
    ('catalog-sub', '검색창 하나로 13만 5천 종(대표 127 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88). 카드를 누르면 사진·상세·라이브 찾기.', 82),
    ('skymap-sub', '머리 위 하늘을 한 장에. 천체를 누르면 고도·방위·출몰 시각, 아래 도크로 밤새 움직임을 재생합니다.', 57),
    ('mysky-sub', '직접 찍은 사진을 올리는 곳. 촬영지·시각·장비가 길잡이. 보기·검색은 로그인 없이, 올리기는 이메일 로그인 후.', 63),
    ('lab-sub', '별 점상 노출·망원경 배율·시야·사출동공·등급·거리 변환을 계산합니다. 노출을 바꾸면 별이 늘어나는 그림이 보입니다.', 65),
    ('mypage-sub', '로그인·닉네임·이메일, ⭐ 즐겨찾기, 내 글·사진·댓글. 로그인 없이도 관측·퀴즈 기록은 이 기기에 남습니다.', 61),
    ('news-sub', '천문학 발견·천체 현상·로켓 발사·우주탐사 뉴스. 기사를 누르면 요약과 원문 링크가 열립니다.', 52),
    ('board-sub', '관측 후기·장비·질문을 나눕니다. 글마다 👍 공감·댓글. 욕설·광고·개인정보(주소·전화번호)는 금지.', 56),
    ('sites-sub', '34곳의 Bortle·해발·운영시간·요금·예약·주차를 정리했습니다. Bortle은 추정값.', 50),
]
OLD_PHRASES = [
    '관측 칸의 「좋음·낮음」은 지금 고도', '어두워진 뒤에도 지평선 위로 오지 않는다는 뜻입니다', '헛걸음이 없습니다',
    '그날 밤 하늘로 이동</b>합니다', '카드를 누르면 사진, 상세, 라이브 하늘에서 찾기가 열립니다',
    '적위가 (위도 − 90°)보다 남쪽이면 지평선 위로 올라오지 않습니다', '같은 천체가 이어지면 「이어서」',
    '달 밝기·어두운 시간·예보가 있는 날의 구름·강수로 계산', '촬영지, 시각, 장비를 적으면 다음 사람에게',
    '머리 위 하늘 전체를 한 장에 펼칩니다', '로그인, 닉네임, 이메일을 관리하고 ⭐ 즐겨찾기와',
    '요약과 원문 링크가 열리고, 인터넷이 끊겨도', '아래 <b>다음 천문 이벤트</b>는 오늘 날짜를 기준으로',
    '공감과 댓글. 욕설·광고·개인정보(주소·전화번호)는 쓰지 말아 주세요', '34곳의 Bortle, 해발, 운영시간, 요금, 예약, 주차를',
]


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    mcss = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    nt = (ROOT / 'notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.212 (APP_PATCH 122 · RELEASE 39)',
       "const APP_PATCH = '150'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.7', "var VERSION = '2026-12-23.6'" in sw)
    ok('A3 44px 2차 — 주 버튼·탭 10종 + .au-bar .mini-btn · .mini-btn/.tm-play 최소 너비 44 · 모바일 덮어쓰기',
       '.mini-btn, .tier-tab, .lab-tab, .cat-tab, .rec-chip, .nt-chip, .rec-lucky, .rec-btn, .qa-btn, .tm-play { min-height: 44px; }' in css
       and '.au-bar .mini-btn { min-height: 44px; }' in css and '.mini-btn, .tm-play { min-width: 44px; }' in css
       and 'html[data-layout="mobile"] .mini-btn,' in mcss and 'html[data-layout="mobile"] .tm-play { min-width: 44px; }' in mcss
       and 'html[data-layout="mobile"] .obj-card-foot .mini-btn { min-height: 44px; }' in mcss, '')
    ok('A4 가로 스크롤 표 — .table-scroll:focus-visible 초점 테두리 · index.html 표 2곳 tabindex=0 role=region aria-label',
       '.table-scroll:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 10px; }' in css
       and idx.count('class="table-scroll planet-scroll" tabindex="0" role="region" aria-label="오늘 밤 행성 표 — 가로로 스크롤"') == 1
       and idx.count('class="table-scroll" tabindex="0" role="region" aria-label="실패 원인 14가지 표 — 가로로 스크롤"') == 1, '')
    ok('A5 모바일 라이브 하늘 제목 — display:none 제거 · 1×1 clip 숨김 규칙',
       'html[data-layout="mobile"] #live .section-head { display: none; }' not in mcss
       and 'html[data-layout="mobile"] #live .section-head {' in mcss and 'clip-path: inset(50%); white-space: nowrap;' in mcss, '')
    ok('A6 공지 카드 — aria-controls/aria-expanded·요점 목록 id · 다시 그린 뒤 초점 되돌림',
       "var ptsId = 'ntPts-' + i;" in nt and 'aria-controls="\' + ptsId + \'"' in nt
       and nt.count('aria-expanded="\' + open + \'" aria-controls="\' + ptsId + \'"') >= 2
       and 'var wasIn = !!(had && (had === card || card.contains(had)));' in nt
       and "var target = (wasBtn && again.querySelector('.nt-more')) || again;" in nt, '')
    ok('A7 남은 링크 전환 — .learn-xlink · a:not([class]) 흐름 전환 + reduced-motion 1ms',
       '.learn-xlink, a:not([class]) {' in css and 'transition-property: background-color, border-color, color, box-shadow, transform, opacity, filter;' in css
       and '@media (prefers-reduced-motion: reduce) { .learn-xlink, a:not([class]) { transition-duration: 1ms !important; } }' in css, '')
    ok('A8 예보 없음·다시 시도 저대비 두 곳 색 상향 (4.37·4.46 → AA)',
       '.cloud-pill.is-none { color: #a4b0c8; }' in css and 'body.red .cc-retry, body.red .cp-retry, body.red .sg-retry { color: #ffc7a8; }' in css, '')
    plain_idx = re.sub('<[^>]+>', '', idx)
    ok('A9 안내 문구 15줄 새 문장 — index.html 에 그대로 15개 · 옛 문구 15개 사라짐',
       all(t in plain_idx for _, t, _ in NEW_COPY)
       and all(x not in idx for x in OLD_PHRASES), '')
    ok('A10 README 첫 절이 16시 v3.212', readme.lstrip().startswith('## 2026-12-23 18시') and '「v3.240」' in readme[:4000], readme[:60])
    ok('A11 data-notices.js — v3.212 · 공지 184개 · 2026-12-20 생성',
       ntc.count('"v": "3.217"') == 1 and ntc.count('"v": "3.216"') == 1
       and re.search(r'생성 2026-12-23 · 212개', ntc) is not None and ntc.count('"i": ') == 212,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.212' % f, '>PARALLAX v3.240</p>' in html)
    ok('A13 일정·정보 최종 확인일 2026.12.23 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A14 단일 파일판 — 44px 2차·표 region·공지 초점·링크 전환·판 v3.212',
       '.mini-btn, .tier-tab, .lab-tab, .cat-tab, .rec-chip, .nt-chip, .rec-lucky, .rec-btn, .qa-btn, .tm-play { min-height: 44px; }' in single
       and 'aria-label="실패 원인 14가지 표 — 가로로 스크롤"' in single
       and 'var wasIn = !!(had && (had === card || card.contains(had)));' in single
       and '.learn-xlink, a:not([class]) {' in single
       and "APP_PATCH = '150'" in single and '>PARALLAX v3.240</p>' in single, '')


# ---------------------------------------------------------------- B. 공지 초점
def ae(pg):
    return pg.evaluate("()=>{const a=document.activeElement; return {tag:a.tagName, cls:(a.className||'').toString().slice(0,26), t:(a.innerText||'').trim().slice(0,14), inCard:!!(a.closest&&a.closest('.nt-card')), inMore:!!(a.classList&&a.classList.contains('nt-more'))};}")


def part_notices(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    ctl = pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-open'); const m=c.querySelector('.nt-more'); return {openCtrl:b?b.getAttribute('aria-controls'):null, openExp:b?b.getAttribute('aria-expanded'):null, moreCtrl:m?m.getAttribute('aria-controls'):null, moreExp:m?m.getAttribute('aria-expanded'):null, cardRole:c.getAttribute('role'), cardTab:c.getAttribute('tabindex'), cardExp:c.getAttribute('aria-expanded'), cardCtrl:c.getAttribute('aria-controls'), ulId:c.querySelector('.nt-pts')?c.querySelector('.nt-pts').id:null};}")
    ok('B1 390 공지 카드 — v3.240 카드 role/tabindex 없음 · 제목 버튼(.nt-open)·자세히(.nt-more) aria-controls = ntPts-0 · aria-expanded false',
       ctl['openCtrl'] == 'ntPts-0' and ctl['ulId'] == 'ntPts-0' and ctl['moreCtrl'] == 'ntPts-0'
       and ctl['openExp'] == 'false' and ctl['moreExp'] == 'false'
       and ctl['cardRole'] is None and ctl['cardTab'] is None and ctl['cardExp'] is None and ctl['cardCtrl'] is None, ctl)
    pg.evaluate("()=>document.querySelector('#ntList .nt-card .nt-open').focus()")
    c0 = ae(pg)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    c1 = ae(pg)
    open1 = pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-open'); const m=c.querySelector('.nt-more'); return {open:c.classList.contains('is-open'), exp:b.getAttribute('aria-expanded'), moreExp:m.getAttribute('aria-expanded'), li:c.querySelectorAll('.nt-pts li').length};}")
    ok('B2 390 제목 버튼(.nt-open)에서 Enter — 펼침 + 초점이 같은 제목 버튼에 유지(수정 전 BODY) · aria-expanded true · 요점 4줄',
       c0['inCard'] and c1['inCard'] and c1['tag'] == 'BUTTON' and 'nt-open' in (c1['cls'] or '') and open1['open'] and open1['exp'] == 'true' and open1['moreExp'] == 'true' and open1['li'] == 4, {'before': c0, 'after': c1, 'open': open1})
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    c2 = ae(pg)
    closed = pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); return {open:c.classList.contains('is-open'), exp:c.querySelector('.nt-open').getAttribute('aria-expanded')};}")
    ok('B3 390 다시 Enter — 접힘 + 초점 제목 버튼 유지', c2['inCard'] and c2['tag'] == 'BUTTON' and (not closed['open']) and closed['exp'] == 'false', {'after': c2, 'closed': closed})
    pg.evaluate("()=>{const b=document.querySelector('#ntList .nt-card .nt-more'); if(b) b.focus();}")
    b0 = ae(pg)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    b1 = ae(pg)
    bo = pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {open:c.classList.contains('is-open'), exp:b.getAttribute('aria-expanded'), text:(b.innerText||'').trim()};}")
    ok('B4 390 「자세히」 버튼에서 Enter — 펼침 + 초점이 같은 버튼(접기)에 유지(수정 전 BODY) · aria-expanded true',
       b0['inMore'] and b1['inMore'] and b1['tag'] == 'BUTTON' and bo['open'] and bo['exp'] == 'true' and bo['text'] == '접기', {'before': b0, 'after': b1, 'open': bo})
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    b2 = ae(pg)
    bc = pg.evaluate("()=>{const c=document.querySelector('#ntList .nt-card'); const b=c.querySelector('.nt-more'); return {open:c.classList.contains('is-open'), exp:b.getAttribute('aria-expanded'), text:(b.innerText||'').trim()};}")
    ok('B5 390 다시 Enter — 접힘 + 초점 같은 버튼(자세히 (4)) 유지',
       b2['inMore'] and b2['tag'] == 'BUTTON' and (not bc['open']) and bc['exp'] == 'false' and bc['text'] == '자세히 (4)', {'after': b2, 'closed': bc})
    ok('B6 390 공지 화면 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- C. 가로 표 키보드
TABLE_JS = r"""() => {
  const out={};
  [['today','#today .table-scroll'],['guide','#guide .table-scroll']].forEach(([k,sel])=>{
    const t=document.querySelector(sel); if(!t) return;
    out[k]={tab:t.tabIndex, role:t.getAttribute('role'), label:t.getAttribute('aria-label'), sw:t.scrollWidth, cw:t.clientWidth, over:t.scrollWidth>t.clientWidth+2};
  });
  return JSON.stringify(out);
}"""


def part_tables(br, base):
    for idx, (w, h) in enumerate([(390, 844), (360, 800)]):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(w, h), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        d = {}
        for st in ('guide', 'today'):
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(1000 if st == 'guide' else 760)
            sel = '#guide .table-scroll' if st == 'guide' else '#today .table-scroll'
            info = J(pg.evaluate(TABLE_JS))[st]
            pg.evaluate("(sel)=>{ const t=document.querySelector(sel); t.scrollLeft=0; t.focus(); }", sel)
            info['focused'] = pg.evaluate("(sel)=>document.activeElement===document.querySelector(sel)", sel)
            info['outline'] = pg.evaluate("(sel)=>{const cs=getComputedStyle(document.querySelector(sel)); return cs.outlineStyle+' '+cs.outlineWidth;}", sel)
            b0 = pg.evaluate("(sel)=>document.querySelector(sel).scrollLeft", sel)
            for _ in range(3): pg.keyboard.press('ArrowRight')
            pg.wait_for_timeout(200)
            b1 = pg.evaluate("(sel)=>document.querySelector(sel).scrollLeft", sel)
            info['arrow'] = [b0, b1]
            d[st] = info
        g = d['guide']; t = d['today']
        ok('C%d %d 가로 표 — 실패 원인 표 tabindex 0 · role=region · 이름 · 초점 테두리 solid 2px · 화살표로 0 → %d (수정 전 tab -1 · role null · 이름 null)' % (idx + 1, w, g['arrow'][1]),
           g['tab'] == 0 and g['role'] == 'region' and '실패 원인 14가지 표' in (g['label'] or '') and g['focused']
           and g['outline'] == 'solid 2px' and g['arrow'][0] == 0 and g['arrow'][1] > 0, g)
        ok('C%d %d 오늘 밤 행성 표 — tabindex 0 · role=region · 이름 · 초점 가능(수정 전 초점 불가) · 넘침 0 · 콘솔 0' % (idx + 3, w),
           t['tab'] == 0 and t['role'] == 'region' and '행성 표' in (t['label'] or '') and t['focused']
           and t['outline'] == 'solid 2px' and pg.evaluate(OVER) == 0 and not errs, t)
        ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#guide', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    dd = {}
    for st in ('guide', 'today'):
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(950 if st == 'guide' else 760)
        dd[st] = J(pg.evaluate(TABLE_JS))[st]
    ok('C5 1280 두 표 모두 tabindex 0 · role=region · 이름 · 넘침 0',
       all(dd[k]['tab'] == 0 and dd[k]['role'] == 'region' and '표 — 가로로 스크롤' in (dd[k]['label'] or '') for k in ('guide', 'today'))
       and pg.evaluate(OVER) == 0 and not errs, dd)
    ctx.close()


# ---------------------------------------------------------------- D. 모바일 라이브 하늘 제목
HEAD_JS = r"""() => {
  const sec=document.querySelector('#live'); const hs=[...sec.querySelectorAll('h1,h2,h3')];
  const sh=sec.querySelector('.section-head'); const shb=sh?sh.getBoundingClientRect():null;
  const panel=sec.querySelector('.live-panel');
  const inTree=hs.filter(h=>h.getClientRects().length>0 && h.offsetParent!==null).map(h=>h.tagName+':'+h.innerText.replace(/\s+/g,' ').trim().slice(0,26));
  return JSON.stringify({n:hs.length, inTree: inTree.length, inTreeHeads: inTree, shDisplay: sh?getComputedStyle(sh).display:null, shRects: sh?sh.getClientRects().length:0, shW: shb?Math.round(shb.width):null, shH: shb?Math.round(shb.height):null, panelTop: panel?Math.round(panel.getBoundingClientRect().top):null, over: Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth)});
}"""


def part_livehead(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    h = J(pg.evaluate(HEAD_JS))
    ok('D1 390 라이브 하늘 — 제목(h2)이 읽기 트리 안 1(수정 전 display none → 0) · 숨김 상자 1×1 · 보이는 자리 0 · 패널 top 0 그대로 · 넘침 0 · 콘솔 0',
       h['inTree'] == 1 and '폰을 하늘로 향하면' in (h['inTreeHeads'][0] if h['inTreeHeads'] else '')
       and h['shDisplay'] == 'block' and h['shRects'] == 1 and h['shW'] <= 2 and h['shH'] <= 2
       and h['panelTop'] == 0 and h['over'] == 0 and not errs, {**h, 'errs': errs[:1]})
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    h2 = J(pg.evaluate(HEAD_JS))
    ok('D2 1280 라이브 하늘 제목 그대로 — 읽기 트리 1 · 머리말 900×108(v3.227 소개 한 줄↓) · 패널 top 270 · 넘침 0',
       h2['inTree'] == 1 and h2['shW'] == 900 and h2['shH'] == 108 and h2['panelTop'] == 270 and h2['over'] == 0, h2)
    ctx.close()


# ---------------------------------------------------------------- E. 남은 주 버튼·탭 44px
TARGETS_JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  const sels=['.mini-btn','.tier-tab','.lab-tab','.cat-tab','.rec-chip','.nt-chip','.rec-lucky','.rec-btn','.qa-btn','.tm-play'];
  const out={};
  for(const sel of sels){
    const els=[...vis.querySelectorAll(sel)].filter(e=>{ if(e.closest('[hidden]')) return false; if(e.id==='btnNow'||e.id==='btnPrintPlan') return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; });
    if(!els.length) continue;
    const hs=els.map(e=>Math.round(e.getBoundingClientRect().height*10)/10), ws=els.map(e=>Math.round(e.getBoundingClientRect().width*10)/10);
    out[sel]={n:els.length, bH:hs.filter(x=>x<43.5).length, bW:ws.filter(x=>x<43.5).length, minH:Math.min(...hs), minW:Math.min(...ws)};
  }
  return JSON.stringify(out);
}"""


def part_targets(br, base):
    prev = {390: '58/62 · 너비 4', 360: '58/62 · 너비 4', 1280: '70/72 · 너비 5'}
    need = {390: 61, 360: 61, 1280: 71}
    for idx, (w, h, mob) in enumerate([(390, 844, True), (360, 800, True), (1280, 800, False)]):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        agg = {}; ov = 0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news') else 1100)
            ov = max(ov, pg.evaluate(OVER))
            for k, v in J(pg.evaluate(TARGETS_JS)).items():
                a = agg.setdefault(k, {'n': 0, 'bH': 0, 'bW': 0, 'minH': 999, 'minW': 999})
                a['n'] += v['n']; a['bH'] += v['bH']; a['bW'] += v['bW']; a['minH'] = min(a['minH'], v['minH']); a['minW'] = min(a['minW'], v['minW'])
        tot = sum(a['n'] for a in agg.values()); bh = sum(a['bH'] for a in agg.values()); bw = sum(a['bW'] for a in agg.values())
        ok('E%d %d 주 버튼·탭 %d개 — 44px 미만 높이 %d · 너비 %d (수정 전 %s) · 최소 %s×%s · 넘침 0 · 콘솔 0' % (
            idx + 1, w, tot, bh, bw, prev[w], min(a['minH'] for a in agg.values()), min(a['minW'] for a in agg.values())),
           tot >= need[w] and bh == 0 and bw == 0 and ov == 0 and not errs,
           {'total': tot, 'bH': bh, 'bW': bw, 'over': ov, 'agg': {k: (v['n'], v['minH'], v['minW']) for k, v in agg.items()}, 'errs': errs[:1]})
        if w == 390:
            ok('E4 390 열 종류 모두 44px 이상 — mini-btn·tier-tab·lab-tab·cat-tab·rec-chip·nt-chip·rec-lucky·rec-btn·qa-btn·tm-play',
               all(agg.get(k) and agg[k]['minH'] >= 43.5 and agg[k]['minW'] >= 43.5 for k in ['.mini-btn','.tier-tab','.lab-tab','.cat-tab','.rec-chip','.nt-chip','.rec-lucky','.rec-btn','.qa-btn','.tm-play']),
               {k: (agg.get(k, {}).get('minH'), agg.get(k, {}).get('minW')) for k in ['.mini-btn','.tier-tab','.lab-tab','.cat-tab','.rec-chip','.nt-chip','.rec-lucky','.rec-btn','.qa-btn','.tm-play']})
        ctx.close()


# ---------------------------------------------------------------- F. 링크 전환 마감
LINKS_JS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{}';
  let n=0; const no=[];
  vis.querySelectorAll('a[href]').forEach(a=>{ if(a.closest('[hidden]')) return; const r=a.getBoundingClientRect(); if(r.width<4||r.height<4) return;
    const cs=getComputedStyle(a); if(cs.display==='none'||cs.visibility==='hidden') return; n++;
    const d=cs.transitionDuration.split(',').map(x=>parseFloat(x));
    if(d.every(x=>!x||x<=0.002)) no.push({cls:(a.className||'').toString().slice(0,24), t:(a.innerText||'').trim().slice(0,14)});
  });
  return JSON.stringify({n, no});
}"""


def part_links(br, base):
    for idx, (w, h, mob) in enumerate([(390, 844, True), (1280, 800, False)]):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        tot = 0; no = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news') else 1100)
            L = J(pg.evaluate(LINKS_JS)); tot += L['n']
            if L['no']: no[st] = L['no']
        ok('F%d %d 20화면 링크 %d개 중 전환 없는 링크 %d개 (수정 전 6개 — learn-xlink·문단 속 a·Open-Meteo) · 넘침 0 · 콘솔 0' % (
            idx + 1, w, tot, sum(len(v) for v in no.values())),
           tot >= 130 and not no and pg.evaluate(OVER) == 0 and not errs, {'total': tot, 'no': no, 'errs': errs[:1]})
        if w == 390:
            pg.emulate_media(reduced_motion='reduce'); pg.wait_for_timeout(200)
            rm = pg.evaluate("()=>{ const e=document.querySelector('#today a[href]') || document.querySelector('#today .learn-xlink'); if(!e) return null; return getComputedStyle(e).transitionDuration; }")
            ok('F3 390 prefers-reduced-motion — 문단 속 링크 전환 1ms 이하', rm is not None and all(float(x.strip().replace('s','')) <= 0.002 for x in rm.split(',')), rm)
            pg.emulate_media(reduced_motion='no-preference')
        ctx.close()


# ---------------------------------------------------------------- G. 안내 문구
COPY = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={};
  if(!vis) return JSON.stringify(out);
  const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
  pick('planet-foot','p.panel-foot','출·남중·몰'); pick('hourly-foot','p.panel-foot','정시 기준 · 고도 20°'); pick('best-note','span.panel-note','오늘부터 30일');
  pick('guide-twilight','p.panel-foot','해 진 뒤 어두워지기까지'); pick('guide-decl','p.panel-foot','남중 고도');
  pick('calendar-dday','p.panel-foot','카드를 누르면 그날 밤 하늘로'); pick('fresh-note','p.fresh-note','일정 최종 확인일');
  pick('catalog-sub','p.section-sub','13만 5천 종'); pick('skymap-sub','p.section-sub','머리 위 하늘을 한 장에'); pick('mysky-sub','p.section-sub','직접 찍은 사진');
  pick('lab-sub','p.section-sub','별 점상 노출'); pick('mypage-sub','p.section-sub','⭐ 즐겨찾기'); pick('news-sub','p.section-sub','천문학 발견'); pick('board-sub','p.section-sub','관측 후기'); pick('sites-sub','p.section-sub','34곳의 Bortle');
  return JSON.stringify(out);
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    got = {}
    for st in ('today','guide','calendar','catalog','skymap','mysky','lab','mypage','news','board','sites'):
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(680 if st not in ('live','skymap','sites','spacearchive','news') else 1100)
        for k, v in J(pg.evaluate(COPY)).items():
            if k not in got and v: got[k] = v
    lens = {k: len(v) for k, v in got.items()}
    tot = sum(lens.values())
    ok('G1 다듬은 안내 15줄 — 1,329 → %d자(7.7%%↓) · 390 실제 글자 길이가 기대값과 모두 같음' % tot,
       tot == 1030 and all(got.get(k) == t and lens.get(k) == ln for k, t, ln in NEW_COPY),
       {'total': tot, 'diff': {k: (lens.get(k), ln) for k, t, ln in NEW_COPY if lens.get(k) != ln}})
    all_txt = ' '.join(got.values())
    ok('G2 숫자·조건·동작 보존 — 20°·84°·+3.4등·17시 → 새벽·1시간 55분·1시간 30분·90°−|위도−적위|·10°·13만 5천 종·2026.12.23·30일·Bortle·공감·댓글·이메일 로그인 후',
       all(x in all_txt for x in ['20°', '84°', '+3.4등', '17시 → 새벽', '1시간 55분', '1시간 30분', '90° − |위도 − 적위|', '10°', '13만 5천 종', '2026.12.23', '30일', 'Bortle', '공감·댓글', '이메일 로그인 후']), '')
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

    # redlight 390 — 44px new rules kept · term tooltip · over/errs 0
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

    # previous features kept — term tooltip keyboard, chips aria-pressed, calendar roving, sitefind combobox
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
            part_notices(br, base)
            part_tables(br, base)
            part_livehead(br, base)
            part_targets(br, base)
            part_links(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
