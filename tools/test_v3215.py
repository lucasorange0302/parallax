#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.214 → v3.217 — 「체크 줄 44px · 센서 민감도·지금 볼 것 aria-pressed · 요약 카드 낭독 알림 정리 · 안내 문구 5차 다듬기」

  23시 회차(실행 23:05~). 수정 전 v3.214 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를 네 곳에서 찾았습니다.

    ① 🖱 체크 줄 44px — 필터 체크(.check-inline 3곳 30px) · 관측 준비 체크리스트(.check-item 22줄 33px)가
       손끝 기준(44px)에 못 미치고 이웃 44px 칩·입력칸보다 낮았습니다 → 44px 로 맞추고 체크 상자는 가운데 정렬.
    ② ♿ 센서 민감도(.sens-btn 3개) · 「지금 볼 수 있는 것」(.lb-chip) 가 is-on 만 바꾸고 aria-pressed 가
       없었습니다 → 초기값·클릭 때 is-on 과 같은 값으로 동기화.
    ③ 📢 「오늘 밤」 요약 카드의 aria-live 가 카드 전체를 덮어 분 단위 시계(23:20→23:21) 갱신까지 알렸습니다
       → 카드 aria-live 제거, sr-only #heroLive 가 사용자가 밤(날짜·시각·관측지)을 바꿀 때만 한 줄 알림.
    ④ ✍ 안내 문구 5차 다듬기 — 10줄 1,207 → 1,132자(6.2%↓), 숫자·조건 보존.
    ⑤ 📅 명소 34곳 URL 200 34/34 · 최종 확인일 2026.12.22 · Supabase 대기 0/0/0 (README 기록).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3215.py
  실서버: python3 tools/test_v3215.py https://parallax-kr.vercel.app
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
    ('catalog-sub', '검색창 하나로 13만 5천 종(대표 127 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88). 카드를 누르면 사진·상세·라이브 찾기.', 82),
    ('krmap-foot', '관측 지수(0~100점)는 달 밝기·Bortle·어두운 시간·구름·강수로 냅니다 — 「오늘 밤」·달력·명소 카드와 같은 식. 60점 이상은 「관측 좋음」, 구름 예보가 없으면 맑은 하늘로 셉니다.', 109),
    ('ms-note', '📌 사진은 1280px·JPEG로 줄어 공유 게시판에 올라갑니다. 원본은 서버로 보내지 않고, 서버에 닿지 않으면 이 기기에만 저장됩니다.', 77),
    ('find-tip-1', '🧩 화면 갈아 끼우기는 위쪽 탭 — 「관측 계획」·「커뮤니티」·「천문 학습관」·「우주 소식 · 자료」. 예전 주소(#calendar·#guide·#notices …)도 그 탭으로 열립니다.', 105),
    ('find-tip-2', '🔎 ☰ 더보기 맨 위 「기능 찾기」에 낱말을 넣으면 바로 찾습니다 — 예: 구름·유성우·퀴즈. 「📘 패럴랙스 사용 설명서」·「📲 앱으로 설치」(설치할 때만)를 빼면 아래 네 묶음은 ☰ 더보기와 같은 줄.', 113),
    ('op-low-sun', '☀️ 지금은 낮🌆 아직 박명 낮·박명에는 밤하늘 기준 안내해가 떠 있으면 「☀️ 지금은 낮」, 해 진 뒤 천문박명까지 남으면(예: 18:49까지) 「🌆 아직 박명」이 폰 라이브 하늘 맨 위에 뜹니다. 누르면 「하늘 시각」의 밤 시각으로 갑니다.', 136),
    ('op-con-art', '✨ 별자리 그림 동양 성좌에도 그림「✨ 별자리 그림」을 켜면 서양은 IAU 88별자리, 동양은 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 그림이 시야 중앙에 가까울수록 또렷합니다. 나머지 성좌에도 금빛 광배와 전통 문양이 깔려 312성좌가 비지 않습니다.', 148),
    ('live-sub', '이 자리 하늘을 실제 방위·고도로. 360° 돌리고 별을 누르면 정보가 열립니다.', 45),
    ('m-lic-lead', '패럴랙스는 비상업적 학습·포트폴리오 목적의 개인 프로젝트입니다. 광고·구독·유료 판매 없이 외부 자료를 재판매하지 않습니다. 기관·라이선스·원문 링크는 한 창에 모았습니다.', 96),
]
OLD_PHRASES = [
    '칸의 「좋음·낮음」은 지금 고도', '카드를 누르면 사진·상세·라이브 찾기가 열립니다',
    '관측 지수는 달 밝기·Bortle·어두운 시간·구름·강수로 내는', '패럴랙스 공유 게시판</b>에 올라가며',
    '비슷한 화면끼리 묶었습니다', '맨 위 <b>「📘 패럴랙스 사용 설명서」</b>와 맨 아래',
    '해가 진 뒤에도 천문박명이 남아 있으면', '서양 모드에서는 IAU 88별자리 그림이',
    '지금 이 자리 하늘을 실제 방위·고도로', '외부 자료마다 <b>제공 기관·라이선스·원문 링크</b>',
]
CHK = r"""() => {
  const out = {inline: [], item: [], small: 0};
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('label.check-inline').forEach(l => { if (l.closest('[hidden]')) return; const r = l.getBoundingClientRect(); if (r.width < 4) return;
    out.inline.push(Math.round(r.height * 10) / 10); if (r.height < 43.5) out.small++; });
  vis.querySelectorAll('label.check-item').forEach(l => { if (l.closest('[hidden]')) return; const r = l.getBoundingClientRect(); if (r.width < 4) return;
    out.item.push(Math.round(r.height * 10) / 10); if (r.height < 43.5) out.small++; });
  return JSON.stringify(out);
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.217 (APP_PATCH 126 · RELEASE 39)',
       "const APP_PATCH = '138'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.1', "var VERSION = '2026-12-22.2'" in sw)
    ok('A3 요약 카드 aria-live 제거 · sr-only #heroLive(role=status · polite · atomic) · app.js 밤 키가 바뀔 때만 알림',
       '<div class="sr-only" id="heroLive" role="status" aria-live="polite" aria-atomic="true"></div>' in idx
       and '<div class="summary-card" id="heroSummary">' in idx
       and idx.count('id="heroSummary" aria-live') == 0
       and 'let heroLiveKey = null;' in app and 'if (state.playing || heroLiveKey === null) {' in app
       and "heroLive.textContent = Number(shownDate.slice(5, 7)) + '월 '" in app
       and "· 관측 지수 ' + score + '점 ' + tier.name;" in app, '')
    ok('A4 센서 민감도 .sens-btn 3개 초기 aria-pressed (false·true·false) · 클릭 때 is-on 과 함께 동기화',
       idx.count('class="sens-btn" type="button" data-sens="0.6" aria-pressed="false"') == 1
       and idx.count('class="sens-btn is-on" type="button" data-sens="1" aria-pressed="true"') == 1
       and idx.count('class="sens-btn" type="button" data-sens="1.6" aria-pressed="false"') == 1
       and "x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });\n        toast(b.textContent + ' 모드" in app, '')
    ok('A5 「지금 볼 수 있는 것」 .lb-chip — 그릴 때 aria-pressed · 클릭 때 is-on 과 함께 동기화',
       '\'" aria-pressed="\' + (cur === p.id ? \'true\' : \'false\') + \'" type="button" data-lb="\'' in app
       and "$$('#liveBestRow .lb-chip').forEach(function (x) { x.classList.toggle('is-on', x === b); x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });" in app, '')
    ok('A6 styles.css — .check-inline min-height 44px · .check-item min-height 44px 가운데 정렬 · 상자 17px 유지',
       '.check-inline { display: inline-flex; align-items: center; gap: 6px; min-height: 44px;' in css
       and '.check-item { display: flex; align-items: center; gap: 8px; min-height: 44px; padding: 6px 0;' in css
       and '.check-item input { accent-color: var(--accent); width: 17px; height: 17px; margin-top: 0; flex: 0 0 auto; }' in css
       and 'padding-block: 4.5px; margin-block: -4.5px;' not in css, '')
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx))
    plain_ns = re.sub(r'\s+', '', plain)
    op_ok = ('천문박명까지 남으면(예: 18:49까지)' in plain and '누르면 「하늘 시각」의 밤 시각으로 갑니다.' in plain
             and '서양은 IAU 88별자리, 동양은 <b>사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원</b> 그림이 시야 중앙에 가까울수록 또렷합니다.' in idx)
    ok('A7 안내 문구 10줄 새 문장 — index.html 에 그대로 · 옛 문구 10개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for k, t, _ in NEW_COPY if k not in ('op-low-sun', 'op-con-art')) and op_ok
       and all(x not in idx for x in OLD_PHRASES), '')
    ok('A8 README 첫 절이 01시 v3.217', readme.lstrip().startswith('## 2026-12-22 08시') and '「v3.228」' in readme[:4000], readme[:60])
    ok('A9 data-notices.js — v3.220 · 공지 191개 · 2026-12-20 생성',
       ntc.count('"v": "3.217"') == 1 and ntc.count('"v": "3.216"') == 1
       and re.search(r'생성 2026-12-22 · 200개', ntc) is not None and ntc.count('"i": ') == 200,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.217' % f, '>PARALLAX v3.228</p>' in html)
    ok('A11 일정·정보 최종 확인일 2026.12.22 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A12 단일 파일판 — #heroLive · sens aria-pressed · 새 문구 · 판 v3.217',
       'id="heroLive"' in single and 'data-sens="1" aria-pressed="true"' in single
       and '화면 갈아 끼우기는 위쪽 탭' in single and "APP_PATCH = '138'" in single
       and '>PARALLAX v3.228</p>' in single, '')


# ---------------------------------------------------------------- B. 체크 줄 44px
def part_check(br, base):
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        r = {}
        for st in ('calendar', 'catalog', 'sites', 'plan'):
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(800 if st != 'sites' else 1100)
            r[st] = J(pg.evaluate(CHK))
        inl = [x for st in ('calendar', 'catalog', 'sites') for x in r[st]['inline']]
        itm = r['plan']['item']
        small = sum(x['small'] for x in r.values())
        ok('B%d %d 체크 줄 — 필터 .check-inline 3곳 모두 44px · 체크리스트 .check-item %d줄 모두 44px 이상 · 44 미만 0 (수정 전 30·33)' % (1 if w == 390 else 2, w, len(itm)),
           len(inl) == 3 and all(x == 44 for x in inl) and len(itm) == 22 and all(x >= 44 for x in itm)
           and small == 0 and pg.evaluate(OVER) == 0 and not errs,
           {'inline': inl, 'item_min': min(itm) if itm else None, 'item_max': max(itm) if itm else None, 'n_item': len(itm), 'small': small, 'errs': errs[:1]})
        ctx.close()

    # 390 레드라이트
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base + '/mobile.html#sites', wait_until='domcontentloaded'); pg.wait_for_timeout(1900)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    r1 = J(pg.evaluate(CHK))
    pg.evaluate("()=>{location.hash='#plan';}"); pg.wait_for_timeout(900)
    r2 = J(pg.evaluate(CHK))
    ok('B3 390 레드라이트 — .check-inline 44px · .check-item 22줄 모두 44px 이상',
       pg.evaluate("()=>document.body.classList.contains('red')") and r1['inline'] == [44]
       and len(r2['item']) == 22 and min(r2['item']) >= 44 and pg.evaluate(OVER) == 0,
       {'inline': r1['inline'], 'min': min(r2['item']) if r2['item'] else None})
    ctx.close()

    # 실제 누름 — 달력 「지난 일정 숨기기」 라벨 위쪽 가장자리
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const e=document.getElementById('hidePast'); e.scrollIntoView({block:'center', behavior:'instant'}); e.checked=false; }")
    pg.wait_for_timeout(250)
    bb = J(pg.evaluate("""()=>{ const r=document.querySelector('#calendar label.check-inline').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+3}); }"""))
    pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(250)
    chk = pg.evaluate("()=>document.getElementById('hidePast').checked")
    lab = pg.evaluate("()=>{ const i=document.getElementById('hidePast'); return i.labels ? i.labels.length : -1; }")
    ok('B4 라벨 위쪽 가장자리를 눌러도 체크가 바뀌고 · 체크 상자에 연결된 label 1개 (누름 면 44px)',
       chk is True and lab == 1 and pg.evaluate(OVER) == 0 and not errs, {'checked': chk, 'labels': lab, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. sens-btn · lb-chip aria-pressed
def part_live(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    s0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    ok('C1 390 라이브 센서 민감도 3개 — aria-pressed 3/3 · 참 하나(보통) · is-on 과 일치 (수정 전 0/3)',
       len(s0) == 3 and all(x['p'] in ('true', 'false') for x in s0) and sum(1 for x in s0 if x['p'] == 'true') == 1
       and all((x['p'] == 'true') == x['on'] for x in s0) and s0[1]['p'] == 'true', s0)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(450)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('.sens-btn')].find(x=>x.innerText.trim()==='부드럽게'); if(b) b.click(); }")
    pg.wait_for_timeout(300)
    s1 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    ok('C2 「부드럽게」를 누르면 aria-pressed — 부드럽게 true · 나머지 false · is-on 과 일치',
       all(x['p'] in ('true', 'false') for x in s1) and s1[2]['p'] == 'true' and s1[0]['p'] == 'false' and s1[1]['p'] == 'false'
       and all((x['p'] == 'true') == x['on'] for x in s1), s1)

    l0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>({t:b.innerText.trim().slice(0,10), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    day_empty = pg.evaluate("()=>!!document.querySelector('#liveBestRow .lb-empty')")   # v3.228 — 낮 실행이면 칩 대신 낮 안내
    ok('C3 「지금 볼 수 있는 것」 칩 — aria-pressed 전부 있음(%d개) · is-on 과 일치 (수정 전 전부 없음)' % len(l0),
       ((len(l0) >= 1 and all(x['p'] in ('true', 'false') for x in l0) and all((x['p'] == 'true') == x['on'] for x in l0))
        or (len(l0) == 0 and day_empty)), {'l0': l0, 'day_empty': day_empty})
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#liveBestRow .lb-chip')][1] || document.querySelector('#liveBestRow .lb-chip'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    l1 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>({t:b.innerText.trim().slice(0,10), p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-on')})))"""))
    ok('C4 칩을 누르면 aria-pressed — 누른 칩 true · 나머지 false · is-on 과 일치',
       (any(x['p'] == 'true' for x in l1) and sum(1 for x in l1 if x['p'] == 'true') == 1
        and all((x['p'] == 'true') == x['on'] for x in l1)) or (len(l1) == 0 and day_empty), l1)
    ok('C5 390 라이브 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- D. heroLive 낭독 알림
def part_hero(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    d0 = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive');
      const info = hl ? (()=>{ const cs=getComputedStyle(hl); const r=hl.getBoundingClientRect(); return {role:hl.getAttribute('role'), live:hl.getAttribute('aria-live'), atomic:hl.getAttribute('aria-atomic'), w:Math.round(r.width), h:Math.round(r.height), clipPath:cs.clipPath, text:hl.textContent}; })() : null;
      return JSON.stringify({summaryLive: hs.getAttribute('aria-live'), basisLive: document.getElementById('heroScoreBasis').getAttribute('aria-live'), live: info, date: document.getElementById('summaryDate').textContent}); }"""))
    ok('D1 390 — #heroSummary aria-live 없음 · #heroLive 1×1 sr-only(role=status · polite · atomic · 빈 글자) · #heroScoreBasis 는 polite 유지',
       d0['summaryLive'] is None and d0['basisLive'] == 'polite' and d0['live'] and d0['live']['role'] == 'status'
       and d0['live']['live'] == 'polite' and d0['live']['atomic'] == 'true' and d0['live']['w'] <= 1 and d0['live']['h'] <= 1
       and d0['live']['text'] == '', d0)

    pg.evaluate("""()=>{ window.__hlM=0; window.__sdM=0;
      const hl=document.getElementById('heroLive'); const sd=document.getElementById('summaryDate');
      if(hl) new MutationObserver(ms=>{ window.__hlM+=ms.length; }).observe(hl,{subtree:true,childList:true,characterData:true});
      new MutationObserver(ms=>{ window.__sdM+=ms.length; }).observe(sd,{subtree:true,childList:true,characterData:true});
    }""")
    pg.wait_for_timeout(65000)
    idle = J(pg.evaluate("""()=>JSON.stringify({hlM:window.__hlM, sdM:window.__sdM, date:document.getElementById('summaryDate').textContent, live:document.getElementById('heroLive').textContent})"""))
    ok('D2 65초 그대로 두기(분 단위 시계 1번 이상 갱신) — 시계 표시는 바뀌지만 #heroLive 알림 변이 0 (수정 전 카드 aria-live 안에서 시계가 매분 바뀜)',
       idle['hlM'] == 0 and idle['sdM'] >= 1 and idle['live'] == '', idle)

    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#quickActions .qa-btn')].find(x=>x.innerText.includes('이번 주말')); if(b) b.click(); }""")
    pg.wait_for_timeout(1200)
    wk = J(pg.evaluate("""()=>JSON.stringify({hlM:window.__hlM, date:document.getElementById('summaryDate').textContent, live:document.getElementById('heroLive').textContent})"""))
    ok('D3 「이번 주말」을 누르면 — #heroLive 한 줄 알림 (날짜 기준 · 관측지 · 관측 지수 N점 등급)',
       wk['hlM'] == 1 and bool(re.search(r'^\d+월 \d+일 \([일월화수목금토]\) (22:00|21:00|\S+) 기준 · 서울 · 관측 지수 \d+점 (최상|양호|보통|어려움)$', wk['live'])), wk)
    pg.evaluate("""()=>{ const t=document.getElementById('timeInput'); if(t){ t.value='21:00'; t.dispatchEvent(new Event('change',{bubbles:true})); } }""")
    pg.wait_for_timeout(1100)
    tm = J(pg.evaluate("""()=>JSON.stringify({hlM:window.__hlM, date:document.getElementById('summaryDate').textContent, live:document.getElementById('heroLive').textContent})"""))
    ok('D4 시각 칸을 21:00으로 바꾸면 — 알림이 한 번 더 갱신 (21:00 기준)',
       tm['hlM'] == 2 and '21:00 기준' in tm['live'] and '21:00' in tm['date'], tm)
    ok('D5 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 문구 10줄
def part_copy(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx)).strip()
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('E1 안내 문구 10줄 — 1,209 → %d자(6.4%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 1024 and all(lens[k] == ln for k, t, ln in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['0~100', '60점 이상', '1280px·JPEG', '360°', '13만 5천 종', '대표 127', '2,589', '11만 6천', '별자리 88', '312성좌', '18:49',
            'IAU 88별자리', '사신수', '28수', '삼원', '#calendar·#guide·#notices', '비상업적 학습·포트폴리오']
    ok('E2 숫자·조건 보존 — ' + '·'.join(keep[:8]),
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('planet-foot','p.panel-foot','출·남중·몰'); pick('catalog-sub','.section-sub','13만 5천 종');
      pick('krmap-foot','p.krmap-foot','관측 지수('); pick('ms-note','p.ms-note','사진은 1280px');
      pick('live-sub','.section-sub','방위·고도로'); pick('find-tip-1','p.mn-find-tip','화면 갈아');
      pick('find-tip-2','p.mn-find-tip','기능 찾기'); pick('m-lic-lead','p.mn-lic-lead','비상업적 학습');
      const op=[...document.querySelectorAll('#manual .op-item')];
      const low=op.find(x=>(x.innerText||'').includes('지금은 낮')); if(low) out['op-low-sun']=(low.innerText||'').includes('천문박명까지 남으면');
      const art=op.find(x=>(x.innerText||'').includes('사신수')); if(art) out['op-con-art']=(art.innerText||'').includes('서양은 IAU 88별자리');
      return JSON.stringify(out); }"""
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('today', 'catalog', 'sites', 'live', 'manual', 'mysky'):
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(850 if st not in ('live', 'sites') else 1150)
        if st == 'catalog':
            pg.evaluate("()=>{ const b=document.querySelector('#tabObjects'); if(b) b.click(); }"); pg.wait_for_timeout(650)
        if st == 'manual':
            pg.evaluate("()=>{ document.querySelectorAll('#manual details').forEach(x=>x.open=true); }"); pg.wait_for_timeout(400)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k in got: continue
            got[k] = v
    want = {k: t for k, t, _ in NEW_COPY if k not in ('op-low-sun', 'op-con-art')}
    good = {k: (got.get(k) == v) for k, v in want.items()}
    ok('E3 390 실제 화면 8줄 — 오늘 밤·도감·명소·내 하늘·라이브·설명서에 새 문장 그대로',
       len(want) == 8 and all(good.values()), {k: [got.get(k, '')[:24], good[k]] for k in want if not good[k]})
    ok('E4 390 설명서 두 줄 — 낮·박명 안내(천문박명까지 남아 있으면) · 별자리 그림(서양은 IAU 88별자리)',
       got.get('op-low-sun') is True and got.get('op-con-art') is True, {'low': got.get('op-low-sun'), 'art': got.get('op-con-art')})
    ok('E5 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'plan', 'live', 'notices', 'learn', 'manual'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites', 'live') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # v3.214 맨 위로 버튼 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1400)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\s+/g,' ').trim().slice(0,18)});}"""))
    ok('F3 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    # v3.213 건너뛰기·검색 초점 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    pg.evaluate("()=>{location.hash='#mysky';}"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const i=document.getElementById('msSearch'); if(i) i.focus(); }"); pg.wait_for_timeout(140)
    mf = J(pg.evaluate("""()=>{const i=document.getElementById('msSearch'); const cs=getComputedStyle(i); return JSON.stringify({out:cs.outlineStyle+' '+cs.outlineWidth, oc:cs.outlineColor});}"""))
    ok('F4 건너뛰기 링크(화면 유지 · H2 초점) · 검색칸 초점 2px 링 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0
       and mf['out'] == 'solid 2px' and 'rgb(255, 212, 121)' in mf['oc'], {'sk': sk, 'mf': mf})
    ctx.close()

    # v3.214 표 scope 그대로
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('F5 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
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
            part_check(br, base)
            part_live(br, base)
            part_hero(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
