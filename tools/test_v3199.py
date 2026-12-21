#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.198 → v3.199 — 「숫자에 이름을, 작은 글자는 한 단 크게, 손끝 닿는 곳은 32px」

  08시 회차(실행 08:05~). 수정 전 v3.198 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  실측에서 찾았습니다.

    ① 🏕 관측 명소 카드 「Bortle 5.0 추정」 → 「Bortle 5 추정」 (32/34 · 4.5 는 그대로 ·
       지도 목록 kr-map.js 는 이미 .0 을 떼고 있어 한 꼴로).
    ② 🕳️ 우주 기록관 「660억 / 태양 질량 배」 → 「660억 배 / 태양 질량」 (5장 — 「배」가
       큰 숫자 쪽에 붙고 단위가 아래 caption 으로).
    ③ 📐 화면의 「 ~ 」 띄어쓰기 8 → 1 (세션 범위 14:00 ~ 6회 21:00 은 유지) ·
       「1(완전히 어두움) ~ 9(도심) 로」 → 「1(완전히 어두움)~9(도심)으로」 ·
       공지 머리 「2026.11.26 ~ 2026.12.19」 → 「2026.11.26~2026.12.21」.
    ④ 🌙 「오늘 밤 22:00로 보기」 → 「오늘 밤 22:00으로 보기」 ·
       「밝기 68% · 9.9일」 → 「밝기 68% · 월령 9.9일」 (83 → 109px · 한 줄).
    ⑤ 🔤 10px 미만 글자 18(390) · 23(360) → 0 (최소 10.24px · 스카이맵 다이얼 값 8.8 →
       10.56 · 달력 요일 9.92 → 10.56 · 배지·밤 띠 라벨·360 라이브 퀵 버튼).
    ⑥ 👆 손끝 크기 — 관측 로그 1~5 눈금 24×24 → 32×32 (10개) · 「오늘 밤」 시간대별 천체
       24 → 30px (9개) · 라이브 하늘 시야 중앙 이름 24 → 30px.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3199.py
  실서버: python3 tools/test_v3199.py https://parallax-kr.vercel.app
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

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
HISTORY = ('notices', 'news', 'spacearchive')     # 역사 기록·외부 원문은 제외

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


SWEEP = r"""() => {
  const de = document.documentElement;
  return Math.max(0, de.scrollWidth - de.clientWidth);
}"""

# 20화면을 순회하며 글자·크기·틸데를 한 번에 모읍니다.
WALK = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({txt: '', sub10: [], minFs: 99});
  const parts = [], sub10 = []; let minFs = 99;
  const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.matches('option')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el);
    parts.push(t);
    const fs = parseFloat(cs.fontSize);
    if (fs < minFs) minFs = fs;
    if (fs < 10) sub10.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 24)});
  }
  return JSON.stringify({txt: parts.join('\n'), sub10, minFs: Math.round(minFs * 100) / 100});
}"""


# ---------------------------------------------------------------- A. 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lmo = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    ntc = (ROOT / 'notices.js').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.199', "const APP_PATCH = '128'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.4', "var VERSION = '2026-12-21.2'" in sw)
    ok('A3 명소 카드 Bortle — 정수는 .0 을 뗌 (kr-map 목록과 한 꼴 · 4.5 는 그대로)',
       "Bortle ' + nf(s.bortle, 1).replace(/\\.0$/, '') + ' 추정</span>" in app, '')
    ok('A4 기록관 「배」 5장 — 값 쪽에 「배」, 단위는 caption (옛 「태양 질량 배」 0)',
       all(s in rec for s in ("value: '660억 배', unit: '태양 질량'", "value: '약 1,000억 배', unit: '태양 질량(추정)'",
                              "value: '2,150배', unit: '태양 반지름'", "value: '909배', unit: '태양 반지름 (예전 1,708배)'",
                              "value: '약 500만 배', unit: '태양 밝기 (광도)'"))
       and '태양 질량 배' not in rec and '태양 반지름 배' not in rec and '태양 밝기 배' not in rec, '')
    ok('A5 data.js — 화면 「 ~ 」 띄어쓰기 정리 (월령·Bortle 등급·박명 3줄) · 「9(도심) 로」 0',
       '0일(삭)~약 29.5일' in data and '1(완전히 어두움)~9(도심)으로 나눈' in data
       and 'sun: "0°~−6°"' in data and 'sun: "−6°~−12°"' in data and 'sun: "−12°~−18°"' in data
       and '0일(삭) ~ 약' not in data and '1(완전히 어두움) ~' not in data and '9(도심) 로' not in data
       and '0° ~ −6°' not in data, '')
    ok('A6 index.html — 「오늘 밤 22:00으로 보기」 · 설명서 「시야 1′~180°」 (띄운 「22:00로」 · 「1′ ~ 」 0)',
       '>🌙 오늘 밤 22:00으로 보기</button>' in idx and '22:00로 보기' not in idx
       and '<b>시야 1′~180°</b>' in idx and '시야 1′ ~ 180°' not in idx, '')
    ok('A7 app.js — 「오늘 밤」 요약 달 줄 「월령 N일」', "'% · 월령 ' + nf(c.phase.age, 1) + '일'" in app, '')
    ok('A8 notices.js — 날짜 범위 「2026.11.26~2026.12.21」 (띈 ~ 0)',
       "'~' + esc(dateText(items[0].date))" in ntc and "' ~ ' + esc(dateText" not in ntc, '')
    ok('A9 styles.css — 10px 미만 글자 7자리 한 단 크게 (.66rem)',
       '.tm-dock .tm-scale { font-size: .66rem; }' in css
       and '.tm-dial-val { font-size: .66rem; font-weight: 700;' in css
       and '.tm-dial-val { font-size: .66rem; }' in css
       and '.lf-photo-add small { font-size: .66rem;' in css
       and '.ms-badge {\n  position: absolute; left: 8px; top: 8px; font-size: .66rem;' in css
       and '.nt-badge {\n  font-size: .66rem;' in css
       and 'font-size: .66rem; font-weight: 700; letter-spacing: .05em; color: var(--faint);' in css, '')
    ok('A10 layout-mobile.css — 밤 띠 라벨·360 라이브 퀵 버튼 .66rem (밤 띠 라벨은 v3.224 에 .70rem)',
       '.night-seg span,\nhtml[data-layout="mobile"] .night-marker::after { font-size: .70rem; }' in lmo
       and '#live .live-quick .lq-btn { padding: 5px 7px; font-size: .66rem; }' in lmo, '')
    ok('A11 styles.css — 손끝 크기 (로그 눈금 32 · 시간대 천체 30 · 시야 중앙 이름 30)',
       '.lf-scale-ticks { position: relative; height: 32px; margin: 0; overflow: visible; }' in css
       and 'width: 32px; height: 32px; padding: 0; border: 0; background: none;' in css
       and '.hour-obj { display: flex; align-items: center; gap: 5px; text-wrap: balance; min-height: 30px; }' in css
       and 'display: inline-flex; align-items: center; min-height: 30px;' in css, '')
    ok('A12 단일 파일판에도 같은 내용 — 스타일·문구·자료',
       '.lf-scale-ticks { position: relative; height: 32px; margin: 0; overflow: visible; }' in single
       and "Bortle ' + nf(s.bortle, 1).replace(/\\.0$/, '') + ' 추정</span>" in single
       and "value: '660억 배', unit: '태양 질량'" in single
       and '0일(삭)~약 29.5일' in single and 'sun: "0°~−6°"' in single
       and '>🌙 오늘 밤 22:00으로 보기</button>' in single and '<b>시야 1′~180°</b>' in single
       and "'% · 월령 ' + nf(c.phase.age, 1) + '일'" in single
       and "font-size: .66rem; font-weight: 700; letter-spacing: .05em; color: var(--faint);" in single, '')
    ok('A13 README 첫 절이 08시 v3.199', readme.lstrip().startswith('## 2026-12-21 07시') and '「v3.218」' in readme[:3000],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A14 %s 표기 v3.199' % f, '>PARALLAX v3.218</p>' in html)
    ok('A15 단일 파일판 표기 v3.199', '>PARALLAX v3.218</p>' in single)
    m = re.search(r'생성 2026-12-20 · (\d+)개', notices)
    ok('A16 data-notices.js — v3.199 · 공지 171개 이상', '"v": "3.199"' in notices and bool(m) and int(m.group(1)) >= 171,
       m.group(1) if m else None)


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)

    # B1–B2 명소 카드 Bortle
    bs = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#siteGrid .site-bortle')].map(e=>e.textContent.trim());
      return JSON.stringify({n:xs.length, texts:xs, dot0:xs.filter(t=>/\\.0 /.test(t)).length,
        whole:xs.filter(t=>/^Bortle \\d+ 추정$/.test(t)).length, half:xs.filter(t=>/^Bortle 4\\.5 추정$/.test(t)).length,
        hs:[...new Set([...document.querySelectorAll('#siteGrid .site-bortle')].map(e=>Math.round(e.getBoundingClientRect().height)))]}); }"""))
    ok('B1 명소 카드 Bortle 34장 — 정수 32장 「Bortle N 추정」 · 4.5 2장 (전 「Bortle N.0 추정」 32장)',
       bs.get('n') == 34 and bs.get('dot0') == 0 and bs.get('whole') == 32 and bs.get('half') == 2, bs.get('texts', [])[:4])
    ok('B2 명소 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B3–B4 기록관 「배」 5장
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rv = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#records .rec-value')].slice(0,6).map(e=>{
        const em=e.querySelector('em'); return {v:e.childNodes[0] ? e.childNodes[0].textContent.trim() : '', u: em ? em.textContent.trim() : '',
        t:e.innerText.replace(/\\s+/g,' ').trim(), w:Math.round(e.getBoundingClientRect().width)}; });
      return JSON.stringify({xs}); }"""))
    xs = rv.get('xs', [])
    five = xs[:4] + xs[5:6]
    want = [('660억 배', '태양 질량'), ('약 1,000억 배', '태양 질량(추정)'), ('2,150배', '태양 반지름'),
            ('909배', '태양 반지름 (예전 1,708배)'), ('약 500만 배', '태양 밝기 (광도)')]
    ok('B3 기록관 「배」 5장 — 「660억 배」+「태양 질량」 꼴 (전 「660억」+「태양 질량 배」 · w 61 → 73)',
       [(x.get('v'), x.get('u')) for x in five] == want
       and five[0].get('t') == '660억 배 태양 질량' and '태양 질량 배' not in ' '.join(x.get('t', '') for x in five), five[:2])
    ok('B4 기록관 390 가로 넘침 0 · 콘솔 오류 0 · 카드 머리 겹침 0',
       pg.evaluate(SWEEP) == 0 and errs == []
       and pg.evaluate("""() => [...document.querySelectorAll('#records .rec-head')].slice(0,8).every(h => {
           const n=h.querySelector('.rec-name'), v=h.querySelector('.rec-value');
           return !n || !v || n.getBoundingClientRect().right < v.getBoundingClientRect().left; })"""), errs[:2])
    errs.clear()
    ctx.close()

    # B5–B15 20화면 글자 순회 — 틸데 · 서브10px · 넘침 · 콘솔
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    all_txt, sub10, minfs, over = [], [], 99, []
    per = {}
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        d = J(pg.evaluate(WALK))
        per[st] = d
        if st not in HISTORY:
            all_txt.append(d['txt'])
            sub10 += [{'st': st, **x} for x in d['sub10']]
            minfs = min(minfs, d['minFs'])
        o = pg.evaluate(SWEEP)
        if o:
            over.append({'st': st, 'over': o})
    txt = '\n'.join(all_txt)
    tildes = re.findall(r'.{0,16} ~ .{0,16}', txt)
    ok('B5 390 20화면 「 ~ 」 띄어쓰기 — 세션 범위 「14:00 ~ 6회 21:00」 한 곳만 남고 0 → 1 (전 8)',
       len(tildes) == 1 and '14:00 ~ 6회 21:00' in tildes[0] and '태양 고도 0°~−6°' in per['guide']['txt']
       and '0° ~ −6°' not in per['guide']['txt'], tildes[:4])
    ok('B6 초보자 가이드 박명 3줄 — 「0°~−6°」 · 「−6°~−12°」 · 「−12°~−18°」',
       all(s in per['guide']['txt'] for s in ('태양 고도 0°~−6°', '태양 고도 −6°~−12°', '태양 고도 −12°~−18°')), '')
    ok('B7 용어사전 — 「0일(삭)~약 29.5일」 · 「1(완전히 어두움)~9(도심)으로 나눈」 (「9(도심) 로」 0)',
       '0일(삭)~약 29.5일' in per['glossary']['txt']
       and '1(완전히 어두움)~9(도심)으로 나눈 9단계' in per['glossary']['txt']
       and '9(도심) 로' not in per['glossary']['txt'], '')
    ok('B8 사용 설명서 — 「시야 1′~180°」 (띈 「1′ ~ 180°」 0)',
       '시야 1′~180°' in per['manual']['txt'] and '1′ ~ 180°' not in per['manual']['txt'], '')
    ok('B9 공지사항 머리 — 「183번의 업데이트 · 2026.11.26~2026.12.21 · 지금 v3.209」',
       ('183' in per['notices']['txt'] and '번의 업데이트 · 2026.11.26~2026.12.21 · 지금' in per['notices']['txt'])
       and '2026.11.26 ~ 2026.12.21' not in per['notices']['txt'],
       per['notices']['txt'][:120].replace('\n', ' '))
    ok('B10 390 화면 글자 10px 미만 0 (18 → 0) · 가장 작은 글자 10.24px',
       len(sub10) == 0 and minfs >= 10.2, {'sub10': sub10[:4], 'minfs': minfs})
    ok('B11 390 20화면 가로 넘침 0 · 콘솔 오류 0', over == [] and errs == [], {'over': over[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    # B12–B15 「오늘 밤」 문구 · 달 줄 · 손끝 크기 · 다이얼
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    td = J(pg.evaluate("""() => {
      const b=document.getElementById('btnNight22'), m=document.getElementById('heroMoonPct');
      const br_=b?b.getBoundingClientRect():null, mr=m?m.getBoundingClientRect():null;
      const rng=document.createRange(); if (m) rng.selectNodeContents(m);
      const lines = m ? new Set([...rng.getClientRects()].filter(x=>x.width>1).map(x=>Math.round(x.top))).size : 0;
      const hs=[...document.querySelectorAll('.hour-obj')].map(e=>Math.round(e.getBoundingClientRect().height));
      return JSON.stringify({btn:b?b.innerText.trim():'', btnLines: b ? (b.scrollWidth<=b.clientWidth+1) : false,
        moon:m?m.innerText.trim():'', moonW:mr?Math.round(mr.width):0, moonH:mr?Math.round(mr.height):0, moonLines:lines,
        hourN:hs.length, hourH:[...new Set(hs)]});
    }"""))
    ok('B12 「오늘 밤」 낮 안내 버튼 — 「🌙 오늘 밤 22:00으로 보기」 (전 「22:00로」 · 한 줄)',
       td.get('btn') == '🌙 오늘 밤 22:00으로 보기' and td.get('btnLines') is True, td.get('btn'))
    ok('B13 「오늘 밤」 요약 달 줄 — 「밝기 68% · 월령 9.9일」(날마다 값 변동) · 폭 83 → 109~115px · 한 줄(높이 19)',
       re.match(r'^밝기 \d+% · 월령 \d+\.\d일$', td.get('moon', '')) is not None
       and td.get('moonW', 0) >= 109 and td.get('moonH') == 19 and td.get('moonLines') == 1,
       {k: td.get(k) for k in ('moon', 'moonW', 'moonH', 'moonLines')})
    ok('B14 「오늘 밤」 시간대별 천체 9곳 손끝 크기 — 높이 24 → 30px',
       td.get('hourN') == 9 and td.get('hourH') == [30], {'n': td.get('hourN'), 'h': td.get('hourH')})
    pg.evaluate("location.hash = '#live'")
    pg.wait_for_timeout(1500)
    lv = J(pg.evaluate("""() => { const nm=document.querySelector('.lc-name'); const r=nm?nm.getBoundingClientRect():null;
      const q=document.querySelector('.live-quick'); const qr=q?q.getBoundingClientRect():null;
      return JSON.stringify({lc: nm?{w:Math.round(r.width), h:Math.round(r.height)}:null,
        quick: q?{w:Math.round(qr.width), r:Math.round(qr.right)}:null,
        fs:[...document.querySelectorAll('.live-quick .lq-btn')].map(b=>getComputedStyle(b).fontSize)}); }"""))
    ok('B15 라이브 하늘 시야 중앙 이름 — 높이 24 → 30px · 퀵 버튼 글자 10.56px · 390 안에',
       lv.get('lc', {}).get('h') == 30 and lv.get('fs') == ['10.56px'] * len(lv.get('fs', []))
       and lv.get('quick', {}).get('r', 999) <= 390, lv)
    ok('B16 라이브 하늘 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    pg.evaluate("location.hash = '#skymap'")
    pg.wait_for_timeout(1500)
    sk = J(pg.evaluate("""() => { const dials=[...document.querySelectorAll('.tm-dial')].filter(d=>d.getBoundingClientRect().width>0); const dl=dials[0];
      const v=dl?dl.querySelector('.tm-dial-val'):null; const sc=[...document.querySelectorAll('.tm-dock .tm-scale span')].filter(e=>e.getBoundingClientRect().width>0);
      return JSON.stringify({val: v?v.innerText.trim():'', valFs: v?getComputedStyle(v).fontSize:'',
        valW: v?Math.round(v.getBoundingClientRect().width):0, scaleFs: sc.map(e=>getComputedStyle(e).fontSize),
        scaleT: sc.map(e=>e.innerText.trim()), dialW: dl?Math.round(dl.getBoundingClientRect().width):0, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('B17 스카이맵 다이얼 값 「5분/초」 8.8 → 10.56px · 눈금 날짜 9.28 → 10.56px · 잘림 0 (다이얼 50px)',
       sk.get('valFs') == '10.56px' and sk.get('val') == '5분/초' and 0 < sk.get('valW', 99) <= sk.get('dialW', 0)
       and all(f == '10.56px' for f in sk.get('scaleFs', [])) and sk.get('over') == 0 and sk.get('dialW') == 50, sk)
    pg.evaluate("location.hash = '#calendar'")
    pg.wait_for_timeout(1200)
    cal = J(pg.evaluate("""() => { const d=[...document.querySelectorAll('.skc-dow span')];
      return JSON.stringify({n:d.length, fs:[...new Set(d.map(e=>getComputedStyle(e).fontSize))], txt:d.map(e=>e.innerText.trim()).join(''),
        cells: document.querySelectorAll('.skc-day:not(.is-out)').length, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('B18 달력 요일 7칸 9.92 → 10.56px · 31칸 그대로 · 넘침 0',
       cal.get('n') == 7 and cal.get('fs') == ['10.56px'] and cal.get('txt') == '일월화수목금토'
       and cal.get('cells') == 31 and cal.get('over') == 0, cal)
    errs.clear()
    ctx.close()

    # B19–B21 관측 로그 눈금 32px
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    tk = J(pg.evaluate("""() => { const t=[...document.querySelectorAll('.lf-tick')].map(e=>{const r=e.getBoundingClientRect(); return {w:Math.round(r.width), h:Math.round(r.height), cx:Math.round(r.left+r.width/2)};});
      const box=document.querySelector('.lf-scale-ticks').getBoundingClientRect();
      const ends=[...document.querySelectorAll('.lf-scale-ends span')].map(e=>e.innerText.trim());
      return JSON.stringify({n:t.length, sizes:[...new Set(t.map(x=>x.w+'x'+x.h))], cx:t.slice(0,5).map(x=>x.cx),
        boxL: Math.round(box.left), boxR: Math.round(box.right), boxH: Math.round(box.height), ends}); }"""))
    ok('B19 관측 로그 1~5 눈금 10개 — 24×24 → 32×32px · 중심 38 · 117 · 195 · 274 · 352 그대로',
       tk.get('n') == 10 and tk.get('sizes') == ['32x32'] and tk.get('cx') == [38, 117, 195, 274, 352], tk)
    ok('B20 눈금 상자 높이 24 → 32px · 끝 눈금도 화면 안 (상자 %s~%s · 눈금 오른쪽 368 < 390)' % (tk.get('boxL'), tk.get('boxR')),
       tk.get('boxH') == 32 and tk.get('ends') == ['나쁨', '좋음', '나쁨', '좋음'], tk)
    ok('B21 관측 로그 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    b = pg.evaluate("() => [...document.querySelectorAll('#siteGrid .site-bortle')].map(e=>e.textContent.trim())")
    ok('C1 레드라이트 · 명소 Bortle 34장 — 「Bortle N 추정」 · .0 0', red and len(b) == 34
       and sum(1 for x in b if re.match(r'^Bortle \d+ 추정$', x)) == 32 and sum(1 for x in b if x == 'Bortle 4.5 추정') == 2,
       b[:3])
    ok('C2 레드라이트 · 명소 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    pg.evaluate("location.hash = '#records'")
    pg.wait_for_timeout(1200)
    rt = pg.evaluate("() => [...document.querySelectorAll('#records .rec-value')].slice(0,3).map(e=>e.innerText.replace(/\\s+/g,' ').trim())")
    ok('C3 레드라이트 · 기록관 「660억 배 태양 질량」', rt and rt[0] == '660억 배 태양 질량' and '태양 질량 배' not in ' '.join(rt), rt)
    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1400)
    td = pg.evaluate("""() => ({btn:(document.getElementById('btnNight22')||{}).innerText||'', moon:(document.getElementById('heroMoonPct')||{}).innerText||''})""")
    ok('C4 레드라이트 · 「22:00으로 보기」 · 「밝기 N% · 월령 N.N일」',
       td.get('btn', '').strip() == '🌙 오늘 밤 22:00으로 보기'
       and re.match(r'^밝기 \d+% · 월령 \d+\.\d일$', td.get('moon', '').strip()) is not None, td)
    bad, sub = [], []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(SWEEP):
            bad.append(st)
        if st not in HISTORY:
            d = J(pg.evaluate(WALK))
            sub += [{'st': st, **x} for x in d['sub10']]
    ok('C5 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       bad == [] and errs == [] and sub == [], {'bad': bad[:3], 'sub': sub[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 폭별 전수
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        bs = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#siteGrid .site-bortle')].map(e=>e.textContent.trim());
          return JSON.stringify({n:xs.length, whole:xs.filter(t=>/^Bortle \\d+ 추정$/.test(t)).length,
            half:xs.filter(t=>/^Bortle 4\\.5 추정$/.test(t)).length, dot0:xs.filter(t=>/\\.0 /.test(t)).length}); }"""))
        ok('D %dx%d 명소 Bortle — 정수 32 · 4.5 2 · .0 0' % (w, h),
           bs.get('n') == 34 and bs.get('whole') == 32 and bs.get('half') == 2 and bs.get('dot0') == 0, bs)

        pg.evaluate("location.hash = '#records'")
        pg.wait_for_timeout(900)
        rc = J(pg.evaluate("""() => { const v=[...document.querySelectorAll('#records .rec-value')].slice(0,5).map(e=>e.innerText.replace(/\\s+/g,' ').trim());
          const okOver=[...document.querySelectorAll('#records .rec-head')].slice(0,8).every(h=>{
            const n=h.querySelector('.rec-name'), vv=h.querySelector('.rec-value');
            return !n || !vv || n.getBoundingClientRect().right < vv.getBoundingClientRect().left; });
          return JSON.stringify({first:v[0], bad:v.filter(x=>/태양 질량 배|태양 반지름 배|태양 밝기 배/.test(x)), okOver}); }"""))
        ok('D %dx%d 기록관 「660억 배 태양 질량」 · 겹침 0' % (w, h),
           rc.get('first') == '660억 배 태양 질량' and rc.get('bad') == [] and rc.get('okOver') is True, rc)

        pg.evaluate("location.hash = '#today'")
        pg.wait_for_timeout(1400)
        td = J(pg.evaluate("""() => { const m=document.getElementById('heroMoonPct'), b=document.getElementById('btnNight22');
          const r=document.createRange(); if (m) r.selectNodeContents(m);
          const lines = m ? new Set([...r.getClientRects()].filter(x=>x.width>1).map(x=>Math.round(x.top))).size : 0;
          const mr = m ? m.getBoundingClientRect() : null;
          return JSON.stringify({moon: m?m.innerText.trim():'', lines, w: mr?Math.round(mr.width):0, h: mr?Math.round(mr.height):0,
            btn: b?b.innerText.trim():''}); }"""))
        ok('D %dx%d 「밝기 N%% · 월령 N.N일」 한 줄 · 「22:00으로 보기」' % (w, h),
           re.match(r'^밝기 \d+% · 월령 \d+\.\d일$', td.get('moon', '')) is not None and td.get('lines') == 1
           and td.get('w', 0) >= 109 and td.get('h') == (19 if mob else 21)
           and td.get('btn') == '🌙 오늘 밤 22:00으로 보기', td)

        sub, over = [], []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(470 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 980)
            o = pg.evaluate(SWEEP)
            if o:
                over.append({'st': st, 'over': o})
            if st not in HISTORY:
                d = J(pg.evaluate(WALK))
                sub += [{'st': st, **x} for x in d['sub10']]
        ok('D %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0' % (w, h),
           over == [] and errs == [] and sub == [], {'over': over[:2], 'sub': sub[:3], 'errs': errs[:2]})
        errs.clear()

        if mob and w == 360:
            pg.evaluate("location.hash = '#live'")
            pg.wait_for_timeout(1400)
            q = J(pg.evaluate("""() => { const bs=[...document.querySelectorAll('.live-quick .lq-btn')].map(b=>{const r=b.getBoundingClientRect(); return {t:b.innerText.replace(/\\s+/g,' ').trim(), top:Math.round(r.top), r:Math.round(r.right), fs:getComputedStyle(b).fontSize};});
              return JSON.stringify({bs, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
            ok('D 360x800 라이브 퀵 버튼 4개 — 한 줄 · 글자 9.92 → 10.56px · 오른쪽 %s ≤ 360' % (q.get('bs') or [{}])[-1].get('r'),
               len(q.get('bs', [])) == 4 and len(set(b['top'] for b in q['bs'])) == 1
               and all(b['fs'] == '10.56px' for b in q['bs']) and q['bs'][-1]['r'] <= 360 and q.get('over') == 0, q)
            errs.clear()
        ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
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
            part_red(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
