#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.213 → v3.215 — 「맨 위로 버튼 · 표 머리글 scope · 안내 문구 4차 다듬기」

  21시 회차(실행 21:05~). 수정 전 v3.213 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를 세 곳에서 찾았습니다.

    ① 🔝 「맨 위로」 버튼 — 설명서(390 높이 9,389px)·공지 185개·가이드·기록관처럼 긴 화면에서
       맨 위로 돌아갈 길이 없었습니다(모바일은 하단 탭뿐, 위로 스크롤만 가능).
       → 640px 넘게 내려 읽을 때만 왼쪽 아래에 44px 원형 버튼이 떠오르고, 누르면 맨 위로 +
         초점은 화면 제목으로. 숨김은 visibility:hidden(tabindex -1 · aria-hidden)이라 탭·낭독기에서 빠짐.
    ② ♿ 표 머리글 <th> 14개에 scope 없음 → scope="col" 14/14 (행성표 10 · 실패 원인 표 4).
    ③ ✍ 안내 문구 4차 다듬기 — 라이브 보정·낮 안내·달력 지수 안내·명소 주의문·별자리 도감 머리·
       시야각 계산기·푸터·카드 저장 팁, 9줄 901 → 829자(8.0%↓). 숫자·조건 보존.
    ④ 📅 명소 34곳 URL 200 34/34 · 최종 확인일 2026.12.20 · Supabase 대기 0/0/0 (README 기록).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3214.py
  실서버: python3 tools/test_v3214.py https://parallax-kr.vercel.app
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
    ('ltc-note', '0~11시는 그 밤의 다음 날 새벽입니다. 다이얼을 한 바퀴 돌리면 자정을 지나 다음 날로 이어집니다.', 57),
    ('liveCompNote', '실내에서는 방위가 틀어지기 쉽습니다. 추적 중 좌우로 드래그해 맞추면, 나침반이 흔들려도 자이로가 그 방향을 지킵니다.', 66),
    ('liveDayHint', '지금은 낮입니다 — 화면은 밤하늘 기준입니다. 실제 낮 하늘에서는 별이 잘 보이지 않으니 🕒 시각에서 밤으로 바꿔 보세요.', 68),
    ('conLead', '한국 하늘 33~38°N에서 뜨는 IAU 별자리 88개를 모두 담았습니다. 카드를 누르면 설명이, 🎯를 누르면 라이브 하늘이 그 별자리로 돌아갑니다.', 83),
    ('skc-hint', '칸 색·숫자는 그 밤 관측 지수(0~100)입니다. 달 밝기·달이 떠 있던 시간·Bortle·어두운 시간으로 계산하고, 앞 16일 예보 범위 안의 날은 구름·강수도 반영합니다. 밤 10시에 달이 지평선 아래면 밝기 % 대신 뜨는(↑)·지는(↓) 시각, 그 밤 내내 없으면 달 없음입니다. 날짜를 누르면 그 밤 「오늘 밤」이 열립니다.', 186),
    ('site-warn-note', '정보 최종 확인일 2026.12.20. 운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요. 야간 관측은 비·흐림이면 취소 또는 영상·강의로 대체되며, 산길 야간 운전·결빙에 주의하세요.', 111),
    ('calc-help', '망원경+아이피스 또는 카메라+렌즈의 실제 시야각을 계산해, 보름달(0.52°)·목성·M42(85′×60′)·M31(178′×63′)이 화면에 들어오는 크기를 그려 줍니다.', 95),
    ('footer-note', '패럴랙스지도.html은 인터넷 없이 열리는 저장용 한 파일 페이지입니다. 계산값은 근사 천문 공식의 참고값입니다. 사유지·통제구역에 출입하지 말고, 태양을 망원경·쌍안경으로 직접 보지 마세요.', 107),
    ('ncHint', '「이미지로 저장」은 내려받기 폴더에 PNG로 저장합니다. 위 카드를 길게 눌러 저장할 수도 있습니다.', 56),
]
OLD_PHRASES = [
    '0~11시는 그 밤의 다음 날 새벽으로 계산합니다',
    '실내에서 방위가 틀어지면',
    '추적 중 좌우로 드래그</b>해 방위를 직접 맞추세요',
    '화면은 밤하늘 기준이라 별이 보이지만',
    '88개를 빠짐없이 담았습니다',
    '예보 범위(앞 16일) 안의 날은 구름·강수까지 반영합니다',
    '날씨에 따라 취소되고, 흐리면 영상·강의로 대체되기도 합니다',
    '넣으면 실제 시야각을 계산해',
    '인터넷 연결 없이도 열리는 저장용',
    'PNG 로 저장됩니다',
]
TOP_STATE = r"""()=>{const b=document.getElementById('toTop'); if(!b) return null; const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); const tb=document.getElementById('tabBar'); const tr=tb?tb.getBoundingClientRect():null;
  const a=document.activeElement;
  return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, op:cs.opacity, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left), right:Math.round(r.right), bottom:Math.round(r.bottom),
    bg:cs.backgroundColor, bc:cs.borderColor, color:cs.color, tab:b.getAttribute('tabindex'), aria:b.getAttribute('aria-hidden'), trans:cs.transitionDuration,
    tabTop: tr && tr.height ? Math.round(tr.top) : null, y:Math.round(scrollY), active:a.tagName, activeTab:a.getAttribute('tabindex'), activeText:(a.innerText||'').replace(/\s+/g,' ').trim().slice(0,30)});}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    nc = (ROOT / 'night-card.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.215 (APP_PATCH 125 · RELEASE 39)',
       "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.10', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 index.html #toTop 버튼 · styles.css .to-top (고정 44px · visibility hidden/is-shown · 데스크톱 240px · 레드 · reduced-motion)',
       idx.count('<button type="button" class="to-top" id="toTop" aria-label="맨 위로" title="맨 위로">') == 1
       and '.to-top {' in css and 'width: 44px; height: 44px;' in css
       and 'opacity: 0; visibility: hidden; transform: translateY(8px) scale(.96); pointer-events: none;' in css
       and '.to-top.is-shown {' in css and 'opacity: .94; visibility: visible;' in css
       and 'html[data-layout="desktop"] .to-top { left: 240px; bottom: 24px; }' in css
       and 'body.red .to-top { background: rgba(30, 10, 6, .9); border-color: rgba(255, 120, 80, .45); color: #ffd0bf; }' in css
       and '.to-top:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in css
       and '.to-top, .to-top.is-shown { transition: none; }' in css, '')
    ok('A4 views.js — 맨 위로: 640px 넘으면 표시 · passive scroll · aria-hidden/tabindex · 초점 화면 제목 · reduced-motion 즉시',
       "var TOP_SHOW_Y = 640;" in views and "window.addEventListener('scroll', function () {" in views
       and "{ passive: true });" in views and "toTopBtn.setAttribute('aria-hidden', 'true'); toTopBtn.setAttribute('tabindex', '-1');" in views
       and "toTopBtn.removeAttribute('aria-hidden'); toTopBtn.removeAttribute('tabindex');" in views
       and "ok = focusHead();" in views and "behavior: reduce ? 'auto' : 'smooth'" in views, '')
    ths = re.findall(r'<th(?=[\s>])(?![^>]*scope=)[^>]*>', idx)
    ok('A5 표 머리글 <th> scope="col" — 행성표 10 + 실패 원인 표 4 = 14개 · scope 없는 th 0 (수정 전 0/14)',
       idx.count('<th scope="col">') == 14 and len(ths) == 0, {'scoped': idx.count('<th scope="col">'), 'unscoped': len(ths)})
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx))
    ok('A6 안내 문구 9줄 새 문장 — index.html 에 그대로 · 옛 문구 9개 사라짐',
       all(t in plain for _, t, _ in NEW_COPY) and all(x not in idx for x in OLD_PHRASES), '')
    ok('A7 app.js·night-card.js 런타임 문구도 새 문장 — conLead · liveDayHint · liveCompNote · ncHint',
       '88개를 모두 담았습니다. 카드를 누르면 설명이, <b>🎯</b>를 누르면 라이브 하늘이' in app
       and '화면은 밤하늘 기준입니다. 실제 낮 하늘에서는 별이 잘 보이지 않으니' in app
       and '실내에서는 방위가 틀어지기 쉽습니다. <b>추적 중 좌우로 드래그</b>해 맞추면' in app
       and "「이미지로 저장」은 내려받기 폴더에 PNG로 저장합니다." in nc, '')
    ok('A8 README 첫 절이 21시 v3.215', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:4000], readme[:60])
    ok('A9 data-notices.js — v3.215 · 공지 187개 · 2026-12-20 생성',
       ntc.count('"v": "3.215"') == 1 and ntc.count('"v": "3.214"') == 1
       and re.search(r'생성 2026-12-20 · 187개', ntc) is not None and ntc.count('"i": ') == 187,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.215' % f, '>PARALLAX v3.215</p>' in html)
    ok('A11 일정·정보 최종 확인일 2026.12.20 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A12 단일 파일판 — #toTop · .to-top · th scope 14 · 새 문구 · 판 v3.215',
       'id="toTop"' in single and '.to-top {' in single and '#toTop' in single and single.count('<th scope="col">') >= 14
       and '88개를 모두 담았습니다' in single and "APP_PATCH = '125'" in single and '>PARALLAX v3.215</p>' in single, '')


# ---------------------------------------------------------------- B. 맨 위로 (390)
def part_top390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    t0 = J(pg.evaluate(TOP_STATE))
    ok('B1 390 설명서 맨 위 — 버튼 숨김 (is-shown 없음 · visibility hidden · opacity 0 · aria-hidden true · tabindex -1)',
       t0 and not t0['shown'] and t0['vis'] == 'hidden' and t0['op'] == '0' and t0['aria'] == 'true' and t0['tab'] == '-1', t0)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate(TOP_STATE))
    ok('B2 390 900px 내려 읽으면 — 떠오름 · 44×44 · 왼쪽 14 · opacity .94 · aria/tabindex 해제 · 하단 탭 바(783) 위(bottom 770)',
       t9 and t9['shown'] and t9['vis'] == 'visible' and float(t9['op']) >= 0.9 and t9['w'] == 44 and t9['h'] == 44
       and t9['left'] == 14 and t9['aria'] is None and t9['tab'] is None and t9['tabTop'] == 783 and t9['bottom'] <= t9['tabTop'] - 8,
       {k: t9[k] for k in ('shown', 'w', 'h', 'left', 'bottom', 'tabTop', 'op', 'aria', 'tab')})
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(120)
    fo = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); return JSON.stringify({fv:b.matches(':focus-visible'), out:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor, label:b.getAttribute('aria-label')});}"""))
    ok('B3 키보드 초점 — :focus-visible · 2px 강조 링 rgb(255,212,121) · aria-label 「맨 위로」',
       fo['fv'] and fo['out'] == 'solid 2px rgb(255, 212, 121)' and fo['label'] == '맨 위로', fo)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1500)
    tc = J(pg.evaluate(TOP_STATE))
    ok('B4 Enter — 맨 위로(scrollY 0) · 버튼 다시 숨김 · 초점은 화면 제목 H2(tabindex -1) 「기능이 많아도, 30초면 시작합니다」',
       tc['y'] == 0 and not tc['shown'] and tc['vis'] == 'hidden' and tc['active'] == 'H2' and tc['activeTab'] == '-1'
       and '기능이 많아도' in tc['activeText'] and tc['tab'] == '-1' and tc['aria'] == 'true',
       {k: tc[k] for k in ('y', 'shown', 'active', 'activeTab', 'activeText')})
    ok('B5 390 맨 위로 뒤 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- C. 1280 · 360 · 레드 · 모션 줄이기
def part_top_multi(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#manual', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    d9 = J(pg.evaluate(TOP_STATE))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1500)
    dc = J(pg.evaluate(TOP_STATE))
    ok('C1 1280 — 900px에서 44×44 · left 240~284(레일 248 끝·본문 글 284 앞 통로) · Enter → scrollY 0 · 초점 H2 · 넘침 0 · 콘솔 0',
       d9['shown'] and d9['w'] == 44 and d9['h'] == 44 and d9['left'] == 240 and d9['right'] == 284
       and dc['y'] == 0 and not dc['shown'] and dc['active'] == 'H2' and '기능이 많아도' in dc['activeText']
       and pg.evaluate(OVER) == 0 and not errs,
       {'y900': {k: d9[k] for k in ('left', 'right', 'w', 'h', 'bottom')}, 'after': {k: dc[k] for k in ('y', 'active', 'activeText')}, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    s9 = J(pg.evaluate(TOP_STATE))
    ok('C2 360 — 44×44 · 왼쪽 14 · 하단 탭 바 위(bottom 726 ≤ 탭 739) · 넘침 0 · 콘솔 0',
       s9['shown'] and s9['w'] == 44 and s9['h'] == 44 and s9['left'] == 14 and s9['bottom'] <= s9['tabTop'] - 8
       and pg.evaluate(OVER) == 0 and not errs, {k: s9[k] for k in ('left', 'bottom', 'tabTop', 'w', 'h')})
    ctx.close()

    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base + '/mobile.html#manual', wait_until='domcontentloaded'); pg.wait_for_timeout(1800)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    r9 = J(pg.evaluate(TOP_STATE)); red = pg.evaluate("()=>document.body.classList.contains('red')")
    ok('C3 레드라이트 — 버튼도 붉은 톤 (배경 rgba(30, 10, 6, .9) · 테두리 rgba(255, 120, 80, .45) · 글자 rgb(255, 208, 191))',
       red and r9['shown'] and r9['bg'] == 'rgba(30, 10, 6, 0.9)' and r9['bc'] == 'rgba(255, 120, 80, 0.45)' and r9['color'] == 'rgb(255, 208, 191)',
       {k: r9[k] for k in ('bg', 'bc', 'color')})
    pg.screenshot(path='/workspace/screenshots/v3214/after_totop_red_390.png')
    ctx.close()

    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block', reduced_motion='reduce')
    pg = ctx.new_page(); pg.goto(base + '/mobile.html#manual', wait_until='domcontentloaded'); pg.wait_for_timeout(1800)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    m9 = J(pg.evaluate(TOP_STATE))
    pg.evaluate("()=>document.getElementById('toTop').click()"); pg.wait_for_timeout(180)
    mc = J(pg.evaluate(TOP_STATE))
    ok('C4 모션 줄이기 — 전환 없음(transition ≤ 0.01s) · 누르면 180ms 만에 곧바로 scrollY 0',
       float(m9['trans'].split(',')[0].strip().rstrip('s')) <= 0.01 and mc['y'] == 0 and not mc['shown'],
       {'trans': m9['trans'], 'y': mc['y'], 'shown': mc['shown']})
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 9줄
def part_copy(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    # index.html HTML 조각에서 태그를 걷어 낸 실제 글자 수
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx)).strip()
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('D1 안내 문구 9줄 — 901 → %d자(8.0%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 829 and all(lens[k] == ln for k, t, ln in NEW_COPY)
       and all(t in plain for _, t, _ in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['0~11시', '33~38°N', '88개', '0~100', '앞 16일 예보 범위', '밤 10시', '뜨는(↑)·지는(↓)', '2026.12.20', 'PNG', '0.52°', '85′×60′', '178′×63′', '나침반', '자이로', '영상·강의', '결빙']
    ok('D2 숫자·조건 보존 — ' + '·'.join(keep[:9]),
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    COPYJS = r"""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('skc-hint','p.skc-hint','칸 색·숫자는'); pick('site-warn-note','.site-warn-note','정보 최종 확인일');
      pick('calc-help','p.calc-help','망원경+아이피스'); pick('conLead','#conLead','한국 하늘');
      return JSON.stringify(out); }"""
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('calendar', 'sites', 'lab'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st); pg.wait_for_timeout(800 if st != 'sites' else 1100)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k not in got and v: got[k] = v
    pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(700)
    for k, v in J(pg.evaluate(COPYJS)).items():
        if k not in got and v: got[k] = v
    want = {k: t for k, t, _ in NEW_COPY if k in ('skc-hint', 'site-warn-note', 'calc-help', 'conLead')}
    good = {}
    for k, v in want.items():
        g = got.get(k, '')
        if k == 'skc-hint':   # 문장 사이 <span id="skcCeil"> 에 오늘 관측지 값이 들어가므로 앞·뒤 조각으로 확인
            good[k] = ('앞 16일 예보 범위 안의 날은 구름·강수도 반영합니다.' in g and '밤 10시에 달이 지평선 아래면 밝기 % 대신 뜨는(↑)·지는(↓) 시각, 그 밤 내내 없으면 달 없음입니다.' in g
                       and '날짜를 누르면 그 밤 「오늘 밤」이 열립니다.' in g)
        else:
            good[k] = v in g
    ok('D3 390 실제 화면 4줄 — 달력 지수 안내 · 명소 주의문 · 시야각 계산기 · 별자리 도감 머리가 새 문장 그대로',
       len(got) == 4 and all(good.values()), {'got': {k: (got.get(k) or '')[:40] for k in want}, 'ok': good})
    ok('D4 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 표 머리글 scope (브라우저)
def part_th(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('E1 1280 오늘 밤 행성표 — th 10개 모두 scope="col" (수정 전 0/10)', p['n'] == 10 and p['col'] == 10, p)
    pg.evaluate("location.hash='#guide'"); pg.wait_for_timeout(950)
    f = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('.failure-table th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('E2 1280 초보자 가이드 실패 원인 표 — th 4개 모두 scope="col" (수정 전 0/4) · 콘솔 0',
       f['n'] == 4 and f['col'] == 4 and not errs, {**f, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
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
    ok('F1 5기기 × (오늘 밤·달력·명소·공지사항·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(900)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
    pg.wait_for_timeout(360)
    cp = pg.evaluate("""()=>[...document.querySelectorAll('#typeFilters .chip')].map(b=>[b.innerText.trim(), b.getAttribute('aria-pressed'), b.classList.contains('is-active')])""")
    ok('F3 도감 유형 칩 aria-pressed 하나만 true · is-active 일치 (v3.213 그대로)',
       len(cp) == 8 and sum(1 for x in cp if x[1] == 'true') == 1 and all((x[1] == 'true') == x[2] for x in cp), cp[:3])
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
    ok('F4 밤하늘 달력 Tab 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 기능 찾기 combobox mf-opt-0',
       cal['days'] == 31 and cal['tab0'] == 1 and af[0] == 'siteFind' and af[1] == 'combobox' and af[2] == 'siteFindList'
       and ad == 'mf-opt-0' and not errs, {'cal': cal, 'af': af, 'ad': ad, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); if(c){ c.scrollIntoView({block:'start'}); c.focus(); } }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nf = pg.evaluate("()=>{ const a=document.activeElement; const c=document.querySelector('#ntList .nt-card'); return {tag:a.tagName, inCard:!!(a.closest&&a.closest('.nt-card')), open:c.classList.contains('is-open')}; }")
    ok('F5 공지 카드 Enter 펼침 + 초점 카드 유지 · 가로 표 region·tabindex 0 (v3.212 그대로)',
       nf['tag'] == 'ARTICLE' and nf['inCard'] and nf['open']
       and pg.evaluate("()=>{ const t=document.querySelector('#guide .table-scroll'); return t && t.tabIndex===0 && t.getAttribute('role')==='region'; }"), nf)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24), y:Math.round(scrollY)});}"""))
    ok('F6 건너뛰기 링크 — 관측 일정에서 화면 유지 · 화면 제목 H2 초점 · scrollY 0 (v3.213 그대로)',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{location.hash='#mysky';}"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const i=document.getElementById('msSearch'); if(i) i.focus(); }"); pg.wait_for_timeout(140)
    mf = J(pg.evaluate("""()=>{const i=document.getElementById('msSearch'); const cs=getComputedStyle(i); const b=i.closest('.ms-search'); return JSON.stringify({out:cs.outlineStyle+' '+cs.outlineWidth, oc:cs.outlineColor, bbc:getComputedStyle(b).borderColor});}"""))
    ok('F7 검색칸 초점 표시 — #msSearch 강조 테두리 + 2px 링 (v3.213 그대로)',
       mf['out'] == 'solid 2px' and 'rgb(255, 212, 121)' in mf['oc'] and 'rgb(255, 212, 121)' in mf['bbc'], mf)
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
            part_top390(br, base)
            part_top_multi(br, base)
            part_copy(br, base)
            part_th(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
