#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.174 → v3.175 — 🌙 시각별 관측 지수의 달 비율 · 🧭 허브 탭 첫 칸 · 🍪 쿠키와 입력칸 글자

  19시 야간 회차. 「오늘 밤」의 시각별 관측 지수(18~30시 13칸)가 **그 한 시간의 달 상태**를
  밤 전체 길이로 나눠 셈하고 있었습니다.
  ① 🌙 시각별 관측 지수 — 달이 진 시간에도 달이 떠 있는 것처럼 감점
     · 2026-12-31 (달 42% · 01:41 월출 · 06:13 천문박명 끝, 서울 Bortle 8 · 구름 0%):
       달이 없는 19~01시 = 59점, 달이 뜬 02~05시 = 57점 — 2점 차이 · 밤 평균 70점.
     · 원인: nightHourCore 가 observingScore 에 밤 길이(mi.darkH 11.3h)는 그대로 넘기면서
       달 없는 시간만 그 한 시간의 값(out.moonless ≤ 1h)을 넘김 → moonUpFrac ≈ 0.91.
     · 고침: 그 한 시간의 어두운 몫 중 달이 없는 비율(out.moonless/darkIn)을 밤 길이 눈금으로 환산.
       → 19~01시 **75점** ↔ 02~05시 **57점** (01시 부분 72점) · 「가장 좋은 관측 시간 19시–21시 75점」.
     · 시각을 고르면(시각 칸·달력 날짜·프리셋·시각 띠) 「오늘 밤 관측 지수」도 같은 함수(그 한 시간)를 씁니다.
  ② 🧭 허브 탭 — 학습관 허브를 열면 첫 탭 「학습관」의 왼쪽 테두리가 14px 잘림
     · scroll-snap 이 왼쪽 여백 14px 을 건너뛰어 scrollLeft 14 · 탭 left 0.
     · scroll-padding-left: 14px → scrollLeft 0 · 탭 left 14 (다른 탭 이동도 그대로 보임).
  ③ 🍪 떠다니는 쿠키 — 입력칸의 placeholder·값 위를 40px 원(.42)으로 덮던 것
     · v3.174 글자 줄 판정은 글자 노드만 봐서 <input>·<textarea>·<select> 는 글자가 없었습니다.
     · 입력칸에 읽을 글자(값 또는 placeholder)가 있으면 본문 글자와 같이 0.45배 · .22.
     · 검증용 SpaceUI.cookieTextAt(x, y) 추가.

  A 판·소스 계약        — v3.175 · 캐시 2026-12-16.4 · 달 비율 환산 · scroll-padding · 입력칸 판정
  B 🌙 시각별 관측 지수 — 12/31 달 진 시 75 ↔ 달 뜬 시 57 · 부분 72 · 밤 평균 69 · 띠·추천·카드
  C 🧭 허브 탭          — 390·360 scrollLeft 0 · 탭 left 14 · 탭 이동 잘림 0 · 1280
  D 🍪 쿠키·입력칸      — 검색칸 placeholder 위 cookieTextAt · 0.45배·.22 · 입력칸 클릭 가능
  E 전수               — 20화면 × 3기기 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3175.py
  실서버: python3 tools/test_v3175.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3175_remote' if REMOTE else 'v3175')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 예보 고정 — 2026-12-31 서울 밤(구름 0% · 비 없음) 스냅을 캐시에 미리 넣습니다(Open-Meteo 호출 없이).
WX_FIX = """try {
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: '2026-12-31', clock: a, cloud: 0, prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: '2027-01-01', clock: b, cloud: 0, prob: 0, mm: 0 });
  const snap = { status: 'ok', date: '2026-12-31', lat: 37.5665, lon: 126.978, series: series,
                 fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|2026-12-31', JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""


def J(x):
    return json.loads(x) if isinstance(x, str) else x


# ------------------------------------------------------------------ 계측 JS
HOUR = r"""() => {
  const st = OneulBam.state;
  const lat = 37.5665, lon = 126.978, bortle = 8, d = '2026-12-31';
  const h = (hr) => { const x = OneulBam.hourScoreAt(lat, lon, bortle, d, hr) || {};
    return { h: hr, score: x.score == null ? null : x.score, moon: x.moon, moonless: x.moonless == null ? null : +x.moonless.toFixed(2),
             darkIn: x.darkIn == null ? null : +x.darkIn.toFixed(2), cloud: x.cloud == null ? null : Math.round(x.cloud), tier: x.tier }; };
  const list = OneulBam.hourly(d).map(x => ({ abs: x.abs, hour: x.hour, score: x.score, moon: x.moon,
    moonless: x.moonless == null ? null : +x.moonless.toFixed(2), cloud: x.cloud == null ? null : Math.round(x.cloud), tier: x.tier }));
  const ns = OneulBam.nightScore(d);
  return JSON.stringify({ at: { h23: h(23), h19: h(19), h1: h(1), h2: h(2), h5: h(5) }, list: list,
    night: { score: ns.score, moonlessH: +ns.moonlessH.toFixed(2), darkH: +ns.darkH.toFixed(2), cloud: ns.cloud == null ? null : Math.round(ns.cloud) },
    state: { date: st.dateStr, time: st.timeStr } });
}"""

HERO = r"""() => {
  const t = s => { const e = document.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
  const chips = [...document.querySelectorAll('#cloudChart .cc-sc')];
  return JSON.stringify({
    hero: Number((document.getElementById('heroScoreNum') || {}).textContent),
    tier: t('#heroScoreTier'), basis: t('#heroScoreBasis'), date: t('#summaryDate'), time: (document.getElementById('timeInput') || {}).value,
    strip: chips.map(e => ({ abs: e.getAttribute('data-abs'), txt: (e.textContent || '').trim(), cls: e.className })),
    rec: t('.cc-recommend'), night: t('#cloudFoot'),
    state: { date: OneulBam.state.dateStr, time: OneulBam.state.timeStr } });
}"""

TABS = r"""() => {
  const row = [...document.querySelectorAll('.hub-tabs-in')].find(x => x.getBoundingClientRect().height > 0);
  if (!row) return JSON.stringify({ none: true });
  const act = row.querySelector('.hub-tab.is-active');
  const rr = row.getBoundingClientRect();
  const ar = act ? act.getBoundingClientRect() : null;
  return JSON.stringify({ sl: Math.round(row.scrollLeft), rowLeft: Math.round(rr.left), rowRight: Math.round(rr.right),
    sw: row.scrollWidth, cw: row.clientWidth,
    act: act ? act.getAttribute('data-hub-tab') : null,
    left: ar ? Math.round(ar.left) : null, right: ar ? Math.round(ar.right) : null,
    clipL: ar ? Math.max(0, Math.round(rr.left - ar.left)) : null,
    clipR: ar ? Math.max(0, Math.round(ar.right - rr.right)) : null,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""

COOKIE = r"""() => {
  const cf = document.getElementById('cookieFloat');
  if (!cf) return JSON.stringify({ none: true });
  const cs = getComputedStyle(cf);
  const btn = cf.querySelector('.cookie-float-btn');
  let sc = 1;
  if (btn) { const tr = getComputedStyle(btn).transform;
    if (tr && tr !== 'none') { const m = tr.match(/matrix\(([^)]+)\)/);
      if (m) { const f = m[1].split(',').map(Number); sc = Math.sqrt(f[0] * f[0] + f[1] * f[1]) || 1; } } }
  const r = cf.getBoundingClientRect();
  return JSON.stringify({ cls: cf.className, op: Number(cs.opacity), scale: Math.round(sc * 1000) / 1000,
    texts: SpaceUI.cookieFloat().texts, rect: { left: Math.round(r.left), top: Math.round(r.top), right: Math.round(r.right), bottom: Math.round(r.bottom) },
    display: cs.display });
}"""

PROBE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 70));
  });
  return JSON.stringify({ over: over, broken: broken });
}"""


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    # v3.176 — 뒷 회차에서도 회귀가 돌도록 「v3.175 이상」으로 고정 해제합니다.
    _patch = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    T.ok('A1 app.js — 판 표기 v3.175 이상 (APP_PATCH ≥ 85)', _patch >= 85 and 'v3.175' in app, _patch)
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}

    def _ver_ok(s):
        m = re.search(r'data-app-version[^>]*>PARALLAX v3[.](\d+)<', s)
        return bool(m) and int(m.group(1)) >= 175

    T.ok('A2 네 판 모두 「PARALLAX v3.175 이상」', all(_ver_ok(s) for s in pages.values()) and _ver_ok(single),
         [p for p, s in pages.items() if not _ver_ok(s)])
    _cache = re.search(r"var VERSION = '([0-9.-]+)';", sw).group(1)
    T.ok('A3 sw.js 캐시 2026-12-16.4 이상', _cache >= '2026-12-16.4', _cache)

    T.ok('A4 시각별 지수 — 달 없는 비율을 밤 길이 눈금으로 환산해 observingScore 에 넘긴다',
         'const moonlessNightEq = darkIn > 0' in app
         and 'mi.darkH * Math.max(0, Math.min(1, out.moonless / darkIn))' in app
         and 'A.observingScore(mi.illum, bortle, mi.darkH, out.cloud, out.rain, moonlessNightEq)' in app
         and 'moonlessNightEq' in single and 'out.moonless / darkIn' in single)
    T.ok('A5 밤 전체 지수(nightCore·darkPlan)는 그대로 — 밤의 달 없는 시간(mi.moonlessH)을 넘긴다',
         'A.observingScore(mi.illum, bortle, mi.darkH, hasWx ? cloud : null, hasWx ? rain : null, mi.moonlessH)' in app
         and 'A.observingScore(n.illum, bortle, n.darkHours, n.cloud, n.rain, n.moonlessH)' in app
         and 'out.moonless / darkIn' not in app.split('function nightCore(')[1].split('function nightScoreAt(')[0])
    mblocks = re.findall(r'\.hub-tabs-in\s*\{[^}]*\}', css, re.S)
    T.ok('A6 styles.css — .hub-tabs-in 에 scroll-padding-left: 14px (스냅 기준점을 여백 안쪽으로)',
         any('scroll-padding-left: 14px' in b for b in mblocks) and 'scroll-padding-left: 14px' in single,
         [b[:160] for b in mblocks][:3])
    T.ok('A7 space-ui.js — 입력칸(INPUT·TEXTAREA·SELECT)의 값·placeholder 를 글자 판정에 넣는다',
         "var tagU = String(e.tagName || '').toUpperCase();" in sui and "tagU === 'INPUT' || tagU === 'TEXTAREA' || tagU === 'SELECT'" in sui
         and "e.getAttribute('placeholder')" in sui and 'cookieTextAt: function (x, y)' in sui
         and 'cookieTextAt: function (x, y)' in single)
    T.ok('A8 README 에 이번 회차(v3.175) 기록', 'v3.175' in readme and '2026-12-16 19시' in readme)


# ------------------------------------------------------------------ B 🌙 시각별 관측 지수
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra=WX_FIX)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1600)
    d = J(pg.evaluate(HOUR))
    at = d['at']
    T.ok('B1 12/31 23시(달 진 시간) — 시각 지수 75 (예전 59)', at['h23']['score'] == 75 and at['h23']['moon'] == 'down'
         and at['h23']['cloud'] == 0, at['h23'])
    T.ok('B2 12/31 19시(달 진 시간) — 시각 지수 75', at['h19']['score'] == 75 and at['h19']['moon'] == 'down', at['h19'])
    T.ok('B3 12/31 02시·05시(달 떠 있는 시간) — 57 그대로', at['h2']['score'] == 57 and at['h5']['score'] == 57
         and at['h2']['moon'] == 'up', {'h2': at['h2'], 'h5': at['h5']})
    T.ok('B4 달 진 시간과 달 뜬 시간의 차이 ≥ 10점 (예전 2점)',
         at['h23']['score'] - at['h2']['score'] >= 10, {'down': at['h23']['score'], 'up': at['h2']['score']})
    T.ok('B5 01시(달 일부 뜸) — 57 과 75 사이', 57 < at['h1']['score'] < 75 and at['h1']['moon'] == 'part', at['h1'])
    down = [x for x in d['list'] if x['score'] is not None and x['moon'] == 'down']
    up = [x for x in d['list'] if x['score'] is not None and x['moon'] == 'up']
    T.ok('B6 13칸 전체 — 달 진 6칸 모두 75 · 달 뜬 4칸 모두 57 (구름 0% 고정)',
         len(down) == 6 and all(x['score'] == 75 for x in down) and len(up) == 4 and all(x['score'] == 57 for x in up),
         {'down': [x['abs'] for x in down], 'up': [(x['abs'], x['score']) for x in up]})
    T.ok('B7 밤 전체 지수는 그대로 — 69점 · 달 없는 시간 6.72h (밤 평균은 달 진 시간 비율로 셈)',
         d['night']['score'] == 69 and abs(d['night']['moonlessH'] - 6.72) < 0.2
         and d['night']['darkH'] > 11, d['night'])
    T.ok('B8 달 진 시각(75)이 밤 평균(69)보다 높다 — 시간별 칸과 밤 평균이 같은 식에서 나옴',
         at['h23']['score'] > d['night']['score'], {'hour': at['h23']['score'], 'night': d['night']['score']})

    # 시각을 고르면(23:00) 「오늘 밤 관측 지수」 = 그 시각 칸
    pg.evaluate("() => OneulBam.setViewDate('2026-12-31', '23:00')")
    pg.wait_for_timeout(1200)
    h = J(pg.evaluate(HERO))
    T.ok('B9 23:00 선택 — 「오늘 밤 관측 지수」 75 · 양호 · 근거에 「23시 구름 0%」',
         h['hero'] == 75 and h['tier'] == '양호' and '23시 구름 0%' in h['basis'] and h['time'] == '23:00',
         {'hero': h['hero'], 'tier': h['tier'], 'basis': h['basis'], 'time': h['time']})
    st = [x['txt'] for x in h['strip']]
    T.ok('B10 시각별 관측 지수 띠 — 18:「–」 · 19~24=75 · 25=72 · 26~29=57 · 30:「–」',
         st == ['–'] + ['75'] * 6 + ['72'] + ['57'] * 4 + ['–'], st)
    best = [x['abs'] for x in h['strip'] if 'is-best' in x['cls']]
    # v3.177 — 추천 구간이 정점 ±2점까지 이어집니다(19~24시가 모두 75점이라 6칸).
    T.ok('B11 가장 좋은 구간 — 19~24시가 밝게 표시되고 추천 줄 「가장 좋은 관측 시간 19시 – 00시」 75점 · 양호',
         best == ['19', '20', '21', '22', '23', '24'] and '가장 좋은 관측 시간' in h['rec'] and '75점' in h['rec']
         and '19시 – 00시' in h['rec'] and '밤새 관측 지수가 비슷합니다' not in h['rec'], {'best': best, 'rec': h['rec']})
    T.ok('B12 23시 기준 표시 — 띠 머리에 「23시 기준」', '23시 기준' in pg.evaluate("(document.querySelector('.cc-score-note')||{}).textContent||''"))

    pg.evaluate("() => { const el=document.getElementById('heroSummary'); if(el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 70); }")
    pg.wait_for_timeout(400)
    pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(SHOT / ('%sm390_dark_1231_hero.png' % ('r_' if REMOTE else ''))))
    pg.evaluate("() => { const el=document.getElementById('cloudChart'); if(el) el.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(SHOT / ('%sm390_dark_1231_strip.png' % ('r_' if REMOTE else ''))))
    T.ok('B13 시각별 지수 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ C 🧭 허브 탭
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1200)
    d = J(pg.evaluate(TABS))
    T.ok('C1 390 학습관 — 첫 탭 「학습관」 scrollLeft 0 · left 14 (예전 sl 14 · left 0)',
         d['act'] == 'learn' and d['sl'] == 0 and d['left'] == 14 and d['clipL'] == 0 and d['over'] == 0, d)
    T.ok('C2 390 학습관 — 탭 오른쪽도 화면 안(잘림 0)', d['clipR'] == 0 and d['right'] <= 390, d)
    pg.screenshot(path=str(SHOT / ('%sm390_learn_tabs.png' % ('r_' if REMOTE else ''))),
                  clip={'x': 0, 'y': 20, 'width': 390, 'height': 80})
    vis = []
    for tab in ('guide', 'glossary', 'science', 'records', 'learn'):
        pg.evaluate("(t) => { const a=document.querySelector('#hubLearn .hub-tab[data-hub-tab=\"'+t+'\"]'); if(a) a.click(); }", tab)
        pg.wait_for_timeout(900)
        x = J(pg.evaluate(TABS))
        vis.append((tab, x['act'], x['left'], x['right'], x['clipL'], x['clipR'], x['sl']))
    T.ok('C3 390 — 탭을 옮겨도 선택한 탭이 잘리지 않는다(좌우 잘림 0 · 화면 안)',
         all(v[1] == v[0] and v[4] == 0 and v[5] == 0 and v[2] >= 0 and v[3] <= 390 for v in vis), vis)
    T.ok('C4 탭 이동 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    ctx2, pg2, errs2 = T.open_page(br, base, 'mobile.html', '#learn', viewport=(360, 800), mobile=True)
    pg2.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg2.wait_for_timeout(1200)
    d2 = J(pg2.evaluate(TABS))
    T.ok('C5 360 학습관 — scrollLeft 0 · left 14 · 잘림 0', d2['sl'] == 0 and d2['left'] == 14
         and d2['clipL'] == 0 and d2['clipR'] == 0 and d2['over'] == 0, d2)
    ctx2.close()

    ctx3, pg3, errs3 = T.open_page(br, base, 'desktop.html', '#learn', viewport=(1280, 800), mobile=False)
    pg3.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg3.wait_for_timeout(1200)
    d3 = J(pg3.evaluate(TABS))
    T.ok('C6 1280 — 선택 탭 화면 안 · 가로 넘침 0', d3['act'] == 'learn' and d3['clipL'] == 0
         and d3['clipR'] == 0 and d3['over'] == 0, d3)
    ctx3.close()


# ------------------------------------------------------------------ D 🍪 쿠키와 입력칸
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#spacearchive', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1700)
    sb = pg.evaluate("""() => { const i=[...document.querySelectorAll('#spacearchive input')]
      .find(e => /성운|Webb|검색/.test(e.getAttribute('placeholder') || ''));
      if (!i) return null; const r = i.getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2, ph: i.getAttribute('placeholder') }; }""")
    T.ok('D1 우주 자료관 검색칸을 찾음(placeholder 있음)', bool(sb) and bool(sb['ph']), sb)
    hit = pg.evaluate("(p) => SpaceUI.cookieTextAt(p.x, p.y)", sb)
    T.ok('D2 검색칸 글자(placeholder) 위 — cookieTextAt 이 본문 글자로 판정(font ≤ 18)',
         bool(hit) and hit.get('font') <= 18 and hit['left'] <= sb['x'] <= hit['right'], hit)
    blank = pg.evaluate("""() => { for (let y = 560; y < 730; y += 6) for (let x = 24; x < 366; x += 6)
      if (!SpaceUI.cookieTextAt(x, y) && !SpaceUI.isControlAt) { return { x: x, y: y }; } return null; }""")
    if blank:
        bhit = pg.evaluate("(p) => SpaceUI.cookieTextAt(p.x, p.y)", blank)
        T.ok('D3 글자 없는 자리 — cookieTextAt null', bhit is None, {'blank': blank, 'hit': bhit})
    for _ in range(3):
        pg.evaluate("(p) => SpaceUI.moveCookieFloat(p.x - 17, p.y - 15)", sb)
        pg.wait_for_timeout(320)
    c = J(pg.evaluate(COOKIE))
    T.ok('D4 검색칸 위로 옮기면 — is-text · 불투명도 ≤ .30 (예전 40px · .42)',
         'is-text' in c['cls'] and c['op'] <= 0.30 and c['texts'] >= 1, c)
    T.ok('D5 보이는 원 0.45배(≤ 0.5) — 예전 scale 1', c['scale'] <= 0.5, c['scale'])
    T.ok('D6 쿠키가 떠 있어도 검색칸을 누를 수 있다(그 점 위 요소가 INPUT)',
         pg.evaluate("(p) => { const e=document.elementFromPoint(p.x, p.y); return e ? e.tagName : ''; }", sb) == 'INPUT')
    pg.screenshot(path=str(SHOT / ('%sm390_cookie_input.png' % ('r_' if REMOTE else ''))),
                  clip={'x': 0, 'y': 250, 'width': 390, 'height': 130})

    # 도감 검색창도 같은 판정
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(900)
    cat = pg.evaluate("""() => { const i=document.querySelector('#searchInput'); if(!i) return null;
      const r=i.getBoundingClientRect(); return { x:r.left+r.width/2, y:r.top+r.height/2 }; }""")
    chit = pg.evaluate("(p) => SpaceUI.cookieTextAt(p.x, p.y)", cat) if cat else None
    T.ok('D7 도감 검색창 위에서도 본문 글자로 판정(font ≤ 18)', bool(chit) and chit.get('font') <= 18, chit)
    T.ok('D8 쿠키·입력칸 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br, base):
    devs = [(390, 844, True, 'mobile.html'), (360, 800, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]
    bad, errall = [], []
    for (w, h, mob, page) in devs:
        ctx, pg, errs = T.open_page(br, base, page, '#' + VIEWS[0], viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1400)
            r = J(pg.evaluate(PROBE))
            if r['over'] > 0 or r['broken']:
                bad.append((w, h, v, r['over'], r['broken'][:2]))
        if errs:
            errall.append(((w, h), errs[:3]))
        ctx.close()
    T.ok('E1 20화면 × 3기기 — 가로 넘침 0 · 깨진 이미지 0', not bad, bad[:5])
    T.ok('E2 20화면 × 3기기 — 콘솔 오류 0', not errall, errall[:3])


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        part_a()
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            part_b(br, base)
            part_c(br, base)
            part_d(br, base)
            part_e(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n%s — %d/%d' % ('실서버' if REMOTE else '로컬', good, len(T.RES)))
    for r in T.RES:
        if not r['ok']:
            print('  FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])


if __name__ == '__main__':
    main()
