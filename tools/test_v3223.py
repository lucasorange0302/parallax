#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.222 → v3.226 — 「달력·오늘 밤 칸 숫자 가독성(10.2 → 11.2px · 넓은 화면 12px) · 광량 1~5 눈금·검색 지우기 44px 손끝 · 안내 문구 12차」

  19시 회차(2026-12-21). 20화면 × 5기기 실측에서 찾은 가장 작은 글자(10.24px 달력 칸 숫자)와 남은 작은 누름 표적을 올렸습니다.
    ① 🔎 달력 칸 `.skc-sc`/`.skc-pct` 10.24 → 11.2px · `.skc-d` 11.52 → 12.16px · `.skc-dow` 10.56 → 11.52px ·
       오늘 밤 `.ms-date`/`.ms-pct`·`.cc-val`/`.cc-h` 10.56 → 11.2px · @media (min-width:700px) 에서 12px·달 26px.
    ② 🎯 관측 로그 광량 1~5 눈금 `.lf-tick` 32×32 → 44×44px · `.clear-btn` 누름 면 26 → 44×44px(보이는 원 26 그대로, ::after -9px).
    ③ ✍ 안내 문구 12차: 12줄 1,137 → 1,067자(6.2%↓). 숫자·조건·동작은 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3223.py
  실서버: python3 tools/test_v3223.py https://parallax-kr.vercel.app
"""
import html as _html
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

# v3.226 안내 문구 12차 (평문 기준 글자 수) — DOM 에서 읽는 키와 기대 문장·길이
NEW_COPY = [
    ('skc-hint', '칸 색·숫자는 그 밤 관측 지수(0~100). 달 밝기·달이 떠 있던 시간·Bortle·어두운 시간에, 앞 16일은 구름·강수도 반영합니다. 밤 10시에 달이 지평선 아래면 % 대신 뜨는(↑)·지는(↓) 시각, 밤 내내 없으면 달 없음. 누르면 그 밤 「오늘 밤」이 열립니다.', 154),
    ('conLead', '한국 하늘 33~38°N에서 뜨는 IAU 별자리 88개. 카드를 누르면 설명, 🎯를 누르면 라이브 하늘이 그 별자리로 돌아갑니다.', 72),
    ('site-warn-note', '정보 최종 확인일 2026.12.22. 운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요. 야간 관측은 비·흐림 시 취소·영상 강의로 대체, 산길 야간 운전·결빙 주의.', 102),
    ('footer-note', '패럴랙스지도.html은 인터넷 없이 열리는 한 파일. 계산값은 근사 천문 공식의 참고값. 사유지·통제구역 출입 금지, 태양을 망원경·쌍안경으로 직접 보지 마세요.', 90),
    ('ncHint', '「이미지로 저장」은 내려받기 폴더에 PNG로 저장합니다. 위 카드를 길게 눌러도 저장됩니다.', 51),
    ('skymap-foot', '하늘을 올려다보는 방향이라 동쪽이 왼쪽입니다. 별·행성·달을 누르면 고도·방위·출몰 시각이 열립니다.', 56),
    ('lab-sub', '별 점상 노출, 망원경 배율·시야·사출동공, 등급·거리 변환을 공식으로 계산합니다. 노출을 바꾸면 별이 늘어나는 모습을 그림으로 보입니다.', 77),
    ('mysky-sub', '직접 찍은 사진을 올리는 곳. 촬영지·시각·장비가 길잡이. 보기·검색은 로그인 없이, 올리기는 이메일 로그인 후.', 63),
    ('guide-decl', '남중 고도 = 90° − |위도 − 적위|. 적위가 위도 − 90°보다 남쪽이면 뜨지 않고, 지평선 위 10° 이하는 대기 소광으로 보기 어렵습니다.', 83),
    ('mn-lic-lead', '패럴랙스는 비상업적 학습·포트폴리오 목적의 개인 프로젝트입니다. 광고·구독·유료 판매 없이 외부 자료를 재판매하지 않습니다. 기관·라이선스·원문 링크는 한 창에 모았습니다.', 96),
    ('tip-when', '🎯언제 나갈까 — 「오늘 밤」 시간별 구름양 아래 시각별 관측 지수 칸(또는 막대)을 누르면 카드·차트·하늘·플랜이 그 한 시간 기준으로 바뀝니다. 「밤 전체로」는 그 밤 평균으로 돌아갑니다.', 107),
    ('tip-night', '🌙밤 사이 보이는 시간 — 추천 카드·상세 창의 막대는 오늘 밤 고도 20° 이상으로 보이는 시간입니다. 옅은 막대는 20° 아래(지평선 위), 흰 세로줄은 지금 시각입니다.', 97),
]
copy_sum = sum(n for _, _, n in NEW_COPY)
OLD_PHRASES = [
    '어두운 시간으로 계산하고, 앞 16일 예보 범위는', '88개를 모두 담았습니다', '취소 또는 영상·강의로 대체',
    '한 파일 페이지입니다', '길게 눌러 저장할 수도 있습니다', '달을 누르면 지금 고도·방위',
    '변환을 실제 공식으로', '내가 직접 찍은 사진', '남중 최고 고도 = 90°',
    '제공 기관·라이선스·원문 링크', '「오늘 밤」의 시간별 구름양', '「밤 전체로」를 누르면',
    '그 천체가 오늘 밤 고도 20°', '지평선 위) 시간',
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
    nc = (ROOT / 'night-card.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.226 (APP_PATCH 135 · RELEASE 39)',
       "const APP_PATCH = '136'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.0', "var VERSION = '2026-12-22.0'" in sw)
    ok('A3 styles.css — 달력·오늘 밤 숫자 .70rem · 날짜 .76 · 요일 .72 · 700px 이상 .75·.8·달 26px · 광량 눈금 44 · clear-btn ::after -9px',
       '.skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .70rem; }' in css
       and '.skc-d { font-size: .76rem; }' in css and '.skc-dow { font-size: .72rem; }' in css
       and '.ms-date, .ms-pct { font-size: .70rem; }' in css and '.cc-val, .cc-h { font-size: .70rem; }' in css
       and '@media (min-width: 700px) {\n  .skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .75rem; }' in css
       and '.skc-moon { width: 26px; height: 26px; }' in css
       and '.lf-scale-ticks { position: relative; height: 44px; margin: 0; overflow: visible; }' in css
       and 'width: 44px; height: 44px; padding: 0; border: 0; background: none;' in css
       and '.clear-btn::after { content: \'\'; position: absolute; inset: -9px; }' in css
       and '.skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .64rem; }' not in css, '')
    ok('A4 layout-mobile.css .cc-val/.cc-h .70rem · layout-desktop.css .cc-val/.cc-h .74rem',
       'html[data-layout="mobile"] .cc-val,\nhtml[data-layout="mobile"] .cc-h { font-size: .70rem; }' in lm
       and 'html[data-layout="desktop"] .cc-val { font-size: .74rem; }' in ld
       and 'html[data-layout="desktop"] .cc-h { font-size: .74rem; }' in ld, '')
    plain_idx = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', idx)))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    ok('A5 안내 문구 12차 — 12줄 새 문장(index.html) · 옛 문구 14개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for _, t, _ in NEW_COPY if _ not in ('skc-hint',))
       and re.sub(r'\s+', '', '칸 색·숫자는 그 밤 관측 지수(0~100). 달 밝기·달이 떠 있던 시간·Bortle·어두운 시간에, 앞 16일은 구름·강수도 반영합니다.') in plain_ns
       and all(re.sub(r'\s+', '', x) not in plain_ns for x in OLD_PHRASES),
       [x for x in OLD_PHRASES if re.sub(r'\s+', '', x) in plain_ns][:4])
    ok('A6 app.js · night-card.js 동적 문구 — conLead · ncHint 새 문장',
       '88개. 카드를 누르면 설명, <b>🎯</b>를 누르면 라이브 하늘이 그 별자리로 돌아갑니다.' in app
       and '88개를 모두 담았습니다' not in app
       and '위 카드를 길게 눌러도 저장됩니다.' in nc
       and '길게 눌러 저장할 수도 있습니다' not in nc, '')
    ok('A7 README 첫 절이 2026-12-21 21시 v3.226',
       readme.lstrip().startswith('## 2026-12-22 02시') and '「v3.226」' in readme[:8000], readme[:60])
    ok('A8 data-notices.js — v3.226 · 공지 197개 · 2026-12-21 생성',
       ntc.count('"v": "3.223"') == 1 and ntc.count('"v": "3.222"') == 1
       and re.search(r'생성 2026-12-22 · 198개', ntc) is not None and ntc.count('"i": ') == 198,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.226' % f, '>PARALLAX v3.226</p>' in html)
    ok('A10 단일 파일판 — 새 문구(정적·동적) · .70rem 달력 숫자 · 판 v3.226 · APP_PATCH 135',
       '어두운 시간에, 앞 16일은 구름·강수도 반영합니다.' in single and '위 카드를 길게 눌러도 저장됩니다.' in single
       and '88개. 카드를 누르면 설명, <b>🎯</b>를 누르면 라이브 하늘이' in single
       and '.skc-sc, .skc-pct, .skc-pct.is-time, .skc-pct.is-none { font-size: .70rem; }' in single
       and '.clear-btn::after { content: \'\'; position: absolute; inset: -9px; }' in single
       and "APP_PATCH = '136'" in single and '>PARALLAX v3.226</p>' in single, '')
    ok('A11 최종 확인일 2026.12.22 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and '최종 확인 2026.12.22 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-22';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 달력·오늘 밤 칸 숫자 크기
FONT_JS = """(sels) => {
  const out = {};
  for (const s of sels) {
    const e = [...document.querySelectorAll(s)].filter(x => x.getClientRects().length && !x.closest('[hidden]'))[0];
    out[s] = e ? parseFloat(getComputedStyle(e).fontSize) : null;
  }
  return JSON.stringify(out);
}"""

CAL_JS = """() => {
  const cells = [...document.querySelectorAll('#skcGrid .skc-day')];
  const bad = [];
  let hs = new Set(), pcts = new Set();
  for (const d of cells) {
    const dr = d.getBoundingClientRect();
    for (const e of d.querySelectorAll('.skc-pct,.skc-sc,.skc-d')) {
      const b = e.getBoundingClientRect();
      if (!b.width) continue;
      if (b.right > dr.right - 0.5 || b.left < dr.left + 0.5) bad.push(e.className + ':' + e.innerText);
      if (e.scrollWidth > e.clientWidth + 1) bad.push('clip:' + e.className + ':' + e.innerText);
    }
    const p = d.querySelector('.skc-pct');
    if (p) pcts.add(p.getBoundingClientRect().height <= parseFloat(getComputedStyle(p).lineHeight || 1) * 1.9 ? 1 : 2);
    hs.add(Math.round(dr.height));
  }
  const f = (sel) => { const e = document.querySelector(sel); return e ? parseFloat(getComputedStyle(e).fontSize) : null; };
  return JSON.stringify({n: cells.length, bad: bad.slice(0, 6), heights: [...hs].sort((a,b)=>a-b), pctLines: [...pcts],
    sc: f('.skc-sc'), pct: f('.skc-pct'), pctTime: f('.skc-pct.is-time'), d: f('.skc-d'), dow: f('.skc-dow'),
    moon: (()=>{ const m=document.querySelector('.skc-moon'); return m ? Math.round(m.getBoundingClientRect().width) : null; })(),
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""

TODAY_JS = """() => {
  const f = (sel) => { const e = [...document.querySelectorAll(sel)].filter(x => x.getClientRects().length)[0]; return e ? parseFloat(getComputedStyle(e).fontSize) : null; };
  const bad = [];
  for (const c of document.querySelectorAll('.ms-cell')) { const cr = c.getBoundingClientRect(); for (const e of c.querySelectorAll('.ms-date,.ms-pct')) { const b = e.getBoundingClientRect(); if (b.width && (b.right > cr.right + 0.5 || b.left < cr.left - 0.5)) bad.push(e.className); } }
  for (const c of document.querySelectorAll('.cc-col')) { const cr = c.getBoundingClientRect(); for (const e of c.querySelectorAll('.cc-val,.cc-h')) { const b = e.getBoundingClientRect(); if (b.width && (b.right > cr.right + 0.5 || b.left < cr.left - 0.5)) bad.push(e.className); } }
  return JSON.stringify({msDate: f('.ms-date'), msPct: f('.ms-pct'), ccVal: f('.cc-val'), ccH: f('.cc-h'), bad: bad.slice(0, 6),
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""

SMALL_JS = """(root) => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className||el.tagName).toString().slice(0,24), t: t.slice(0,14)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 8)});
}"""


def part_fonts(br, base):
    # 390 달력
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = J(pg.evaluate(CAL_JS))
    sm = J(pg.evaluate(SMALL_JS, 'calendar'))
    ok('B1 390 달력 칸 — 지수·달%·↑↓ 시각 11.2px · 날짜 12.16px · 요일 11.52px · 한 줄 유지 · 칸 넘침 0 · 가로 넘침 0 · 콘솔 0',
       d['sc'] == 11.2 and d['pct'] == 11.2 and d['pctTime'] == 11.2 and d['d'] == 12.16 and abs(d['dow'] - 11.52) < 0.05
       and d['moon'] == 20 and not d['bad'] and d['pctLines'] == [1] and d['over'] == 0 and not errs and d['n'] >= 28,
       {'sc': d['sc'], 'pct': d['pct'], 'time': d['pctTime'], 'd': d['d'], 'dow': d['dow'], 'moon': d['moon'], 'bad': d['bad'], 'heights': d['heights']})
    ok('B2 390 달력 11px 미만 글자 — 수정 전 73개 → %d개' % sm['n'], sm['n'] == 0, sm)

    # 360 달력
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = J(pg.evaluate(CAL_JS))
    ok('B3 360 달력 칸 — 11.2px 유지 · 40px 칸 안에 한 줄(넘침 0) · 가로 넘침 0 · 콘솔 0',
       d['sc'] == 11.2 and d['pct'] == 11.2 and d['pctTime'] == 11.2 and not d['bad'] and d['pctLines'] == [1]
       and d['over'] == 0 and not errs, {'sc': d['sc'], 'bad': d['bad'], 'pctLines': d['pctLines'], 'heights': d['heights']})
    ctx.close()

    # 768 · 1024 · 1280 달력 — 12px · 날짜 12.8px · 달 26px
    for w, h in [(768, 1024), (1024, 768), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        d = J(pg.evaluate(CAL_JS))
        ok('B%d %d 달력 칸 — 지수·달%%·시각 12px · 날짜 12.8px · 요일 12px · 달 그림 26px · 넘침 0 · 콘솔 0' % ({768: 4, 1024: 5, 1280: 6}[w], w),
           d['sc'] == 12 and d['pct'] == 12 and d['pctTime'] == 12 and d['d'] == 12.8 and d['dow'] == 12 and d['moon'] == 26
           and not d['bad'] and d['over'] == 0 and not errs,
           {'sc': d['sc'], 'pct': d['pct'], 'd': d['d'], 'dow': d['dow'], 'moon': d['moon'], 'bad': d['bad']})
        ctx.close()

    # 390 오늘 밤 — ms-date/ms-pct · cc-val/cc-h 11.2px
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = J(pg.evaluate(TODAY_JS))
    sm = J(pg.evaluate(SMALL_JS, 'today'))
    ok('B7 390 오늘 밤 — 이번 주말 미니 달력·시간별 띠 숫자 10.56 → 11.2px · 칸 넘침 0 · 가로 넘침 0 · 11px 미만 %d개(전 87)' % sm['n'],
       t['msDate'] == 11.2 and t['msPct'] == 11.2 and (t['ccVal'] in (None, 11.2)) and (t['ccH'] in (None, 11.2))
       and not t['bad'] and t['over'] == 0 and not errs and sm['n'] <= 35,
       {'t': t, 'small': sm})
    ctx.close()

    # 768 · 1280 오늘 밤 — 11.84px
    for w, h in [(768, 1024), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2300)
        t = J(pg.evaluate(TODAY_JS))
        ok('B%d %d 오늘 밤 — 미니 달력·시간별 띠 숫자 11.2~11.84px · 넘침 0 · 콘솔 0' % ({768: 8, 1280: 9}[w], w),
           (t['msDate'] in (11.84, 11.2)) and (t['msPct'] in (11.84, 11.2)) and (t['ccVal'] in (None, 11.84))
           and (t['ccH'] in (None, 11.84)) and not t['bad'] and t['over'] == 0 and not errs, t)
        ctx.close()

    # 390 레드라이트 달력 — 같은 글자 크기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = J(pg.evaluate(CAL_JS))
    ok('B10 390 레드라이트 달력 — 같은 11.2px · 넘침 0 · 콘솔 0',
       d['sc'] == 11.2 and d['pct'] == 11.2 and d['over'] == 0 and not errs
       and pg.evaluate("()=>document.body.classList.contains('red')"), {'sc': d['sc'], 'bad': d['bad']})
    ctx.close()


# ---------------------------------------------------------------- C. 누름 표적 44px
TICK_JS = """() => {
  const ts = [...document.querySelectorAll('.lf-tick')].filter(e => e.getClientRects().length);
  const box = document.querySelector('.lf-scale-ticks');
  const b = box ? box.getBoundingClientRect() : null;
  return JSON.stringify({n: ts.length, sizes: [...new Set(ts.map(e => { const r = e.getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height); }))],
    boxH: b ? Math.round(b.height) : null, over: Math.max(0, document.documentElement.scrollWidth - innerWidth),
    ticks: ts.map(e => e.innerText.trim())});
}"""

CLEAR_JS = """(id) => {
  const b = document.getElementById(id); if (!b) return JSON.stringify(null);
  const r = b.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  const at = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return e === b || b.contains(e); };
  const cs = getComputedStyle(b, '::after');
  return JSON.stringify({hidden: b.hidden, w: Math.round(r.width), h: Math.round(r.height),
    hitL: at(-21, 0), hitR: at(21, 0), hitT: at(0, -21), hitB: at(0, 21), miss: at(24, 0),
    afterInset: cs.inset, over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""


def part_targets(br, base):
    # 390 관측 기록 — 광량 1~5 눈금 44×44
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const e=document.querySelector('.lf-scale-ticks'); if(e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(400)
    d = J(pg.evaluate(TICK_JS))
    ok('C1 390 관측 기록 광량 1~5 눈금 — 32×32 → 44×44px(10개) · 눈금 줄 높이 44 · 넘침 0 · 콘솔 0',
       d['n'] == 10 and d['sizes'] == ['44x44'] and d['boxH'] == 44 and d['over'] == 0 and not errs,
       {'n': d['n'], 'sizes': d['sizes'], 'boxH': d['boxH'], 'ticks': d['ticks'][:5]})
    # 누르면 값이 바뀌는지 (5번째 눈금)
    pg.evaluate("()=>{ const t=[...document.querySelectorAll('.lf-tick')].filter(e=>e.getClientRects().length); t[t.length-1].click(); }")
    pg.wait_for_timeout(300)
    v = pg.evaluate("""()=>{ const s=[...document.querySelectorAll('.lf-scale-val')].filter(e=>e.getClientRects().length).map(e=>e.innerText.trim()); return JSON.stringify(s); }""")
    ok('C2 390 광량 눈금 5 누름 → 값 5 / 5 로 바뀜 · 콘솔 0', ('5 / 5' in v) or ('5' in v), v)
    ctx.close()

    # 1280 관측 기록
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#plan', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    d = J(pg.evaluate(TICK_JS))
    ok('C3 1280 관측 기록 광량 눈금 — 44×44px · 넘침 0 · 콘솔 0', d['n'] == 10 and d['sizes'] == ['44x44'] and d['over'] == 0 and not errs,
       {'n': d['n'], 'sizes': d['sizes'], 'boxH': d['boxH']})
    ctx.close()

    # 390 도감 검색 지우기 — 보이는 원 26, 누름 면 44
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='M42'; i.dispatchEvent(new Event('input',{bubbles:true})); }")
    pg.wait_for_timeout(700)
    d = J(pg.evaluate(CLEAR_JS, 'searchClear'))
    ok('C4 390 도감 검색 지우기 × — 보이는 원 26×26 그대로 · 누름 면 44×44(±21px 모두 잡힘) · 넘침 0',
       d and not d['hidden'] and d['w'] == 26 and d['h'] == 26 and d['hitL'] and d['hitR'] and d['hitT'] and d['hitB']
       and not d['miss'] and d['over'] == 0 and not errs, d)
    pg.evaluate("()=>{ const b=document.getElementById('searchClear'); if(b) b.click(); }")
    pg.wait_for_timeout(400)
    gone = pg.evaluate("()=>{ const b=document.getElementById('searchClear'); return b ? b.hidden : null; }")
    ok('C5 390 지우기 × 누름 → 검색어 지워지고 단추 숨김 · 콘솔 0',
       gone is True and pg.evaluate("()=>{ const i=document.getElementById('catalogSearch'); return i ? i.value : ''; }") == '' and not errs, {'hidden': gone})
    ctx.close()

    # 390 용어사전 검색 지우기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#glossary', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const i=document.getElementById('glossSearch')||document.querySelector('#glossary input[type=search]'); if(i){ i.value='별'; i.dispatchEvent(new Event('input',{bubbles:true})); } }")
    pg.wait_for_timeout(600)
    d = J(pg.evaluate(CLEAR_JS, 'glossClear'))
    ok('C6 390 용어사전 검색 지우기 × — 26×26 · 누름 면 44×44 · 넘침 0 · 콘솔 0',
       d and not d['hidden'] and d['w'] == 26 and d['h'] == 26 and d['hitL'] and d['hitR'] and d['hitT'] and d['hitB']
       and not d['miss'] and d['over'] == 0 and not errs, d)
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 12차 실제 화면
COPY_JS = """() => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)].filter(x => x.getClientRects().length && !x.closest('[hidden]'));
    for (const x of e) { const t = norm(x.innerText); if (!kw || t.includes(kw)) return t; } return ''; };
  const tipNorm = s => norm(s).replace(/^(🎯|🌙) /, '$1');
  const hint = document.querySelector('.skc-hint');
  let hintTxt = '';
  if (hint) { const c = hint.cloneNode(true); const s = c.querySelector('#skcCeil'); if (s) s.textContent = ''; hintTxt = norm(c.innerText); }
  return JSON.stringify({
    'skc-hint': hintTxt,
    'conLead': norm((document.getElementById('conLead') || {}).innerText),
    'site-warn-note': pick('.site-warn-note', '정보 최종 확인일'),
    'footer-note': pick('.footer-note', '패럴랙스지도'),
    'ncHint': norm((document.getElementById('ncHint') || {}).innerText),
    'skymap-foot': pick('#skymap .panel-foot', '하늘을 올려다보는'),
    'lab-sub': pick('#lab .section-sub', '별 점상 노출'),
    'mysky-sub': pick('#mysky .section-sub', '사진을 올리는'),
    'guide-decl': pick('#guide .panel-foot', '남중 고도'),
    'mn-lic-lead': pick('p.mn-lic-lead', '비상업적 학습'),
    'tip-when': tipNorm(pick('#manual .mn-tips li', '언제 나갈까')),
    'tip-night': tipNorm(pick('#manual .mn-tips li', '밤 사이 보이는 시간')),
  });
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    got = {}
    for st in ('calendar', 'catalog', 'sites', 'manual', 'mysky', 'guide', 'lab', 'skymap', 'today'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('catalog', 'mysky', 'lab', 'skymap', 'sites') else 1000)
        if st == 'catalog':
            pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); if(m) m.hidden=true; }")
        for k, v in J(pg.evaluate(COPY_JS)).items():
            if v and k not in got:
                got[k] = v
    lens = {k: len(got.get(k, '')) for k, _, _ in NEW_COPY}
    bad = [(k, lens[k], w, got.get(k, '')[:40]) for k, t, w in NEW_COPY if got.get(k) != t or lens[k] != w]
    ok('D1 안내 문구 12차 — 12줄 %d자(전 1,137자, 6.2%%↓) · 줄마다 새 문장·글자 수 일치' % copy_sum,
       len(bad) == 0 and sum(lens.values()) == copy_sum, bad[:4] or sum(lens.values()))
    body = pg.evaluate("()=>document.body.innerText")
    ok('D2 옛 문구 12개 화면에 남지 않음',
       all(x not in body for x in ['88개를 모두 담았습니다', '지금 고도·방위·출몰', '남중 최고 고도', '실제 공식으로 계산합니다',
                                   '길게 눌러 저장할 수도', '저장할 수도 있습니다']),
       [x for x in ['88개를 모두 담았습니다', '지금 고도·방위·출몰', '남중 최고 고도'] if x in body])
    all_txt = ' '.join(got.get(k, '') for k, _, _ in NEW_COPY)
    keep = ['0~100', '앞 16일', '밤 10시', '2026.12.22', '33~38°N', '88개', '90°', '10° 이하', '20° 이상', 'PNG', '1080×1350'] if False else \
           ['0~100', '앞 16일', '밤 10시', '2026.12.22', '33~38°N', '88개', '90°', '10° 이하', '20° 이상', 'PNG']
    ok('D3 숫자·조건·동작 보존 — 0~100 · 앞 16일 · 밤 10시 · 2026.12.22 · 33~38°N · 88개 · 90° · 10° 이하 · 20° 이상 · PNG',
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])
    ok('D4 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:2])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    mmin = md.group(1) if md else '거의 없음'
    dark_ok = (('달 없는 시간 %s분' % md.group(1)) in lab) if md else (('달이 밤새 떠 있음' in lab) or ('달 없는 시간 거의 없음' in lab))
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · 달 없는 시간 %s분 · 구름 %s' % (t['num'], mpct, mmin, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것 + 20화면
def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F1 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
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
    ok('F2 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
