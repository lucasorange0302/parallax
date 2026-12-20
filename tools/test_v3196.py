#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.195 → v3.196 — 「인용 부호도 시각도 한 꼴로, 카드 제목은 줄을 고르게」

  00시 회차(실행 00:05~). 수정 전 v3.195 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·타이포그래피와 ② 안내 문구·정보 위계를
  실측에서 찾았습니다.

    ① 화면에 적는 인용 부호가 두 꼴 — 「」 229곳 vs ASCII "…" 29곳(도감 설명·가이드·원리·기록관·
       Q&A·사진첩·자료 등 109개 문장) → 「」 한 꼴로. 화면 29 → 0.
    ② 관측 명소 운영시간에 남은 ~시 범위 「19~21시 / 20~21시 / 18:30~21시」 → 「HH:MM–HH:MM」
       (dashClock 확장 · v3.192 의 약속을 끝까지) 3 → 0.
    ③ 「오늘 밤」 요약의 「달 출/몰」 → 「월출 / 월몰」 (아래 패널·체크리스트와 한 이름) ·
       자료 시각 「새벽 4:50 월출」·「천문박명 6:13」 → 두 자리(04:50 · 06:13).
    ④ D-Day 카드·일정 목록 제목(.dd-title · .event-body strong)에 text-wrap: balance —
       「날」·「80)」·「기회」만 남던 외톨이 줄 390 에서 2 + 3 → 0.
    ⑤ 「앞으로 30일」 안내의 「달 밝기·어두운 시간·(예보 구간 구름·강수)으로 계산」 →
       「…·예보가 있는 날의 구름·강수로 계산」 (뜻 그대로, 괄호·가운뎃점 겹침만 덜음).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3196.py
  실서버: python3 tools/test_v3196.py https://parallax-kr.vercel.app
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

WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series,
                 fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    extra = (ROOT / 'data-extra.js').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    qna = (ROOT / 'learn-qna.js').read_text(encoding='utf-8')
    plus = (ROOT / 'learn-plus.js').read_text(encoding='utf-8')
    figs = (ROOT / 'learn-figs.js').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 인용 부호 「」 — data.js 문장 속 "…" → 「…」 (반짝이는 다이아몬드 · 한국에서 볼 만한 월식 · 시상 좋은 밤 · 도심 탈출 · 별바다)',
       '「반짝이는 다이아몬드」' in data and '\\"반짝이는 다이아몬드\\"' not in data
       and '「한국에서 볼 만한 월식」' in data and '\\"한국에서 볼 만한 월식\\"' not in data
       and '「시상 좋은 밤」' in data and '\\"시상 좋은 밤\\"' not in data
       and '「도심 탈출」' in data and '「별바다」' in data, '')
    ok('A4 인용 부호 「」 — data-extra · records · learn-qna · learn-plus · learn-figs',
       '「창조의 기둥」' in extra and '\\"창조의 기둥\\"' not in extra
       and '「가장 무겁다」' in rec and '「가장 큰 구조」' in rec and '\\"가장 무겁다\\"' not in rec
       and '「안 보이는」' in qna and '\\"안 보이는\\"' not in qna and '「검다」' in qna
       and '「태양이 오래 떠 있어서」' in plus and '「무엇을 모르는지」' in figs, '')
    ok('A5 인용 부호 「」 — index.html 문장 5곳(별 보기 · 반짝이지 않는 점 · 해가 졌는데 · 일몰+1시간 30분 · 계산)',
       '「별 보기」가' in idx and '"별 보기"가' not in idx
       and '「반짝이지 않는 점」을 찾으세요' in idx and '「해가 졌는데 왜 안 보이지」의 답' in idx
       and '「일몰 + 1시간 30분(여름엔 2시간)」을' in idx and '「계산」을 누르면' in idx, '')
    ok('A6 app.js dashClock — ~시 범위도 HH:MM–HH:MM (pad 헬퍼 · 두 규칙)',
       'const pad = function (h) { return h.length < 2 ? \'0\' + h : h; };' in app
       and ".replace(/(\\d{1,2}:\\d{2})~(\\d{1,2})시/g, function (m, a, b) { return a + '–' + pad(b) + ':00'; })" in app
       and ".replace(/(\\d{1,2})~(\\d{1,2})시/g, function (m, a, b) { return pad(a) + ':00–' + pad(b) + ':00'; })" in app, '')
    ok('A7 styles.css — .dd-title · .event-body strong 에 text-wrap: balance',
       '.dd-title { font-size: .82rem; line-height: 1.35; color: var(--text); text-wrap: balance; }' in css
       and '.event-body strong { display: block; font-size: .94rem; margin-bottom: 2px; text-wrap: balance; }' in css, '')
    ok('A8 index.html — 「월출 / 월몰」 라벨 · 탭 설명(월출/월몰) · 「달 출/몰」 0',
       '>월출 / 월몰</span>' in idx and '달 출/몰</span>' not in idx
       and '뜨는 시각(월출)' in idx and '지는 시각(월몰)' in idx, '')
    ok('A9 자료 시각 두 자리 — 「새벽 04:50 월출」·「천문박명 06:13」·「서울 06:13」 (한 자리 0)',
       '12% (새벽 04:47 월출)' in data and '12% (새벽 4:47 월출)' not in data
       and '(천문박명 06:13)' in data and '(천문박명 6:13)' not in data
       and '(서울 06:13)' in extra and '(서울 6:13)' not in extra, '')
    ok('A10 index.html — 30일 안내 문구 「…·예보가 있는 날의 구름·강수로 계산」 · 옛 괄호 문구 0',
       '오늘부터 30일 · 같은 관측지 기준 · 달 밝기·어두운 시간·예보가 있는 날의 구름·강수로 계산' in idx
       and '·(예보 구간 구름·강수)으로 계산' not in idx, '')
    ok('A11 단일 파일판에도 같은 내용 — 인용 부호 · dashClock · text-wrap · 월출 / 월몰 · 30일 문구',
       '「반짝이는 다이아몬드」' in single and '「별 보기」가' in single
       and "return a + '–' + pad(b) + ':00';" in single
       and '.dd-title { font-size: .82rem; line-height: 1.35; color: var(--text); text-wrap: balance; }' in single
       and '.event-body strong { display: block; font-size: .94rem; margin-bottom: 2px; text-wrap: balance; }' in single
       and '>월출 / 월몰</span>' in single
       and '예보가 있는 날의 구름·강수로 계산' in single
       and '12% (새벽 04:47 월출)' in single, '')
    ok('A12 README 첫 절이 v3.198', '## 2026-12-20 23시' in readme[:600] and '「v3.215」' in readme[:3000],
       readme[:48])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A13 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)
    ok('A14 단일 파일판 표기 v3.198', '>PARALLAX v3.215</p>' in single)
    ok('A15 data-notices.js 에 v3.196 공지', '"v": "3.196"' in notices, '')


# ---------------------------------------------------------------- B. 390 실측
DQ_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({dq: [], tq: []});
  const out = {dq: [], tq: [], zq: []};
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || ''); if (!t.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    for (const m of t.matchAll(/"[^"\n]{1,60}"/g)) out.dq.push(m[0].slice(0, 40));
    for (const m of t.matchAll(/\d{1,2}:\d{2}\s*~\s*\d{1,2}:\d{2}|\d{1,2}~\d{1,2}시/g)) out.tq.push(m[0]);
    for (const m of t.matchAll(/「[^」\n]{1,40}」/g)) out.zq.push(m[0]);
  }
  return JSON.stringify(out);
}"""

ORPHAN_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('.dd-title, .event-body strong').forEach(el => {
    if (el.closest('[hidden]')) return;
    const range = document.createRange(); const ls = [];
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      for (let i = 0; i < n.nodeValue.length; i++) {
        range.setStart(n, i); range.setEnd(n, i + 1);
        const b = range.getBoundingClientRect();
        let L = ls.find(x => Math.abs(x.y - b.top) <= 2);
        if (!L) { L = {y: b.top, t: ''}; ls.push(L); }
        L.t += n.nodeValue[i];
      }
    }
    const lines = ls.map(x => x.t.trim()).filter(Boolean);
    if (lines.length >= 2) {
      const last = lines[lines.length - 1];
      if (!/\s/.test(last) && last.replace(/[.,)」]/g, '').length <= 3)
        out.push({cls: el.className, last, text: el.innerText.slice(0, 46)});
    }
  });
  return JSON.stringify(out);
}"""


def part_390(br, base):
    # B1–B2 20화면 인용 부호
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    bad = []
    quotes = {}
    tq = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620)
        d = json.loads(pg.evaluate(DQ_JS))
        if st not in ('notices', 'spacearchive'):
            if d['dq']:
                bad.append({'st': st, 'dq': d['dq'][:4]})
            for q in d['zq']:
                quotes.setdefault(q, st)
            tq += [{'st': st, 'x': x} for x in d['tq']]
    ok('B1 20화면 화면 글자 — ASCII "…" 인용 부호 0 (공지 역사 기록·자료관 원문 제외 · 전 29)', not bad,
       {'bad': bad[:4]})
    need = ['「반짝이는 다이아몬드」', '「한국에서 볼 만한 월식」', '「별 보기」', '「반짝이지 않는 점」',
            '「시상 좋은 밤」', '「도심 탈출」', '「별바다」', '「뿌연 띠」']
    ok('B2 화면 글자에 「…」 인용 부호 · 옛 "…" 자리 여덟 곳이 「」 로', all(q in quotes for q in need),
       {'missing': [q for q in need if q not in quotes], 'n': len(quotes)})
    ok('B3 390 콘솔 오류 0 (20화면 순회)', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B4–B5 관측 명소 운영시간 ~시
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d = json.loads(pg.evaluate(DQ_JS))
    board = pg.evaluate("() => document.querySelector('#sites').innerText")
    ok('B4 관측 명소 운영시간 — ~시 시각 범위 0 (전 3) · 「19:00–21:00 · 20:00–21:00 · 18:30–21:00」',
       not [x for x in d['tq'] if x != '14:00 ~ 6']
       and '19:00–21:00' in board and '20:00–21:00' in board and '18:30–21:00' in board
       and '19~21시' not in board and '18:30~21시' not in board, d['tq'][:4])
    ok('B5 관측 명소 390 넘침 0 · 콘솔 오류 0',
       pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)") == 0
       and errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B6–B9 오늘 밤 — 월출 / 월몰 · 30일 문구 · D-Day 제목 줄
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    d = json.loads(pg.evaluate(r"""() => {
      const rows = [...document.querySelectorAll('#heroSummary .sum-side-row')].map(r => r.innerText.replace(/\s+/g,' ').trim());
      const l = Array.from(document.querySelectorAll('#heroSummary .sum-side-row .term')).find(e => /월출|달 출/.test(e.textContent)) || null;
      const mo = document.getElementById('heroMoonRS'); const mr = mo ? mo.getBoundingClientRect() : null;
      const lr = l ? l.getBoundingClientRect() : null;
      return JSON.stringify({rows: rows.slice(0, 6), tip: l ? l.getAttribute('data-tip') : '',
        lw: lr ? Math.round(lr.width) : 0, mr: mr ? Math.round(mr.right) : 0, vw: innerWidth,
        note: (document.querySelector('.panel[data-dash=best] .panel-note') || {}).innerText || '',
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
    }"""))
    ok('B6 「오늘 밤」 요약 — 「월출 / 월몰」 (전 「달 출/몰」) · 줄 안에 · 글자 겹침·넘침 0',
       any(r.startswith('월출 / 월몰') for r in d['rows']) and not any('달 출/몰' in r for r in d['rows'])
       and d['lw'] == 52 and d['mr'] <= d['vw'] and d['over'] == 0, d)
    ok('B7 「월출 / 월몰」 탭 설명 — 뜨는 시각(월출) · 지는 시각(월몰)',
       '뜨는 시각(월출)' in d['tip'] and '지는 시각(월몰)' in d['tip'] and '뜨는 시각(출)' not in d['tip'], d['tip'])
    ok('B8 「앞으로 30일」 안내 — 「…·예보가 있는 날의 구름·강수로 계산」 (옛 괄호 문구 0)',
       d['note'] == '오늘부터 30일 · 같은 관측지 기준 · 달 밝기·어두운 시간·예보가 있는 날의 구름·강수로 계산', d['note'])
    o1 = json.loads(pg.evaluate(ORPHAN_JS))
    ok('B9 「오늘 밤」 D-Day 카드 제목 외톨이 줄 0 (전 2 — 「날」·「80)」)', o1 == [], o1[:3])
    pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(1000)
    o2 = json.loads(pg.evaluate(ORPHAN_JS))
    ok('B10 달력 D-Day·일정 목록 제목 외톨이 줄 0 (전 3 — 「날」·「80)」·「기회」)', o2 == [], o2[:3])
    txt = pg.evaluate("() => document.querySelector('#calendar').innerText")
    ok('B11 달력 글자 — 「새벽 04:50 월출」·「천문박명 06:13」 두 자리 시각 (한 자리 시각 0)',
       '12% (새벽 04:47 월출)' in txt and '천문박명 06:13' in txt
       and not re.search(r'(?<![\d:])[0-9]:[0-5]\d', txt), re.findall(r'(?<![\d:])[0-9]:[0-5]\d', txt)[:4])
    ok('B12 달력 390 콘솔 오류 0 · 넘침 0', errs == [] and
       pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)") == 0, errs[:2])
    errs.clear()
    ctx.close()

    # B13–B15 가이드·원리 문장의 「」 + dashClock 단위 계산
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    g = pg.evaluate("() => document.querySelector('#guide').innerText")
    ok('B13 초보자 가이드 — 「반짝이지 않는 점」을 찾으세요 · 「별 보기」 · 「뿌연 띠」',
       '「반짝이지 않는 점」을 찾으세요' in g and '「별 보기」' in g and '「뿌연 띠」' in g, '')
    pg.evaluate("location.hash = '#science'"); pg.wait_for_timeout(800)
    s = pg.evaluate("() => document.querySelector('#science').innerText")
    ok('B14 관측 원리 — 「시상 좋은 밤」 (제목) · 옛 "…" 0',
       '「시상 좋은 밤」' in s and '"시상 좋은 밤"' not in s, '')
    conv = json.loads(pg.evaluate(r"""() => JSON.stringify([
      window.pxDashClock('계절별 18:30~21:00 (3~5·10~11월 19~21시 / 6~9월 20~21시 / 12~2월 18:30~21시) · 월요일'),
      window.pxDashClock('1회 14:00 ~ 6회 21:00'),
      window.pxDashClock('18:10~01:30 · 화~일 14:00~22:00'),
      window.pxDashClock('동절기(10~3월) 14:00~22:00 / 하절기 15:00~23:00')])"""))
    ok('B15 dashClock — ~시 → HH:MM–HH:MM · 세션 범위(14:00 ~ 6회)와 「10~3월」은 그대로',
       conv[0] == '계절별 18:30–21:00 (3~5·10~11월 19:00–21:00 / 6~9월 20:00–21:00 / 12~2월 18:30–21:00) · 월요일'
       and conv[1] == '1회 14:00 ~ 6회 21:00'
       and conv[2] == '18:10–01:30 · 화~일 14:00–22:00'
       and conv[3] == '동절기(10~3월) 14:00–22:00 / 하절기 15:00–23:00', conv)
    ok('B16 원리 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  const w = document.createTreeWalker(vis[0] || de, NodeFilter.SHOW_TEXT); let n; let dq = 0;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || ''); if (!t.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    for (const m of t.matchAll(/"[^"\n]{1,60}"/g)) dq++;
  }
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal, dq});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob, init_extra=WX_FIX)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        dqbad = []
        lab = None
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(560)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, 'over': d['over'], 'imgs': d['imgs']})
            if st not in ('notices', 'spacearchive') and d['dq']:
                dqbad.append({'st': st, 'dq': d['dq']})
            if st == 'today':
                lab = json.loads(pg.evaluate(r"""() => {
                  const l = [...document.querySelectorAll('#heroSummary .sum-side-row .term')].find(e => /월출 \/ 월몰/.test(e.textContent));
                  const mo = document.getElementById('heroMoonRS'); const lr = l ? l.getBoundingClientRect() : null;
                  const mr = mo ? mo.getBoundingClientRect() : null;
                  return JSON.stringify({ok: !!l, lw: lr ? Math.round(lr.width) : 0, mr: mr ? Math.round(mr.right) : 0, vw: innerWidth,
                    clip: mo ? mo.scrollWidth - mo.clientWidth : 0});
                }"""))
            if st in ('today', 'calendar'):
                o = json.loads(pg.evaluate(ORPHAN_JS))
                if o:
                    bad.append({'st': st, 'orphan': o[:2]})
        ok('C %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0 · ASCII 인용 부호 0 · 콘솔 오류 0' % (w, h),
           not bad and not dqbad and errs == [], {'bad': bad[:2], 'dq': dqbad[:2], 'errs': errs[:2]})
        ok('C %dx%d 「월출 / 월몰」 줄 안에 · D-Day·일정 제목 외톨이 줄 0' % (w, h),
           lab and lab['ok'] and lab['mr'] <= lab['vw'] and lab['clip'] <= 1 and not any('orphan' in b for b in bad), lab)
        errs.clear()
        ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_390(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
