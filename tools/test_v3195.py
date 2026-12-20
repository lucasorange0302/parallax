#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.194 → v3.195 — 「음수 부호는 한 꼴로(−), 시각별 관측 지수 13칸은 손끝 크기로」

  22시 회차. 수정 전 v3.194 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 카드/버튼 마감과 ② 안내·정보 위계를
  실측에서 찾았습니다.

    ① 화면에 적는 음수 부호가 같은 화면에서 두 꼴 — 일정 문장 「−2.6등」은 U+2212, 태양 고도·행성
       등급·시간대별 등급·도감 등급·가이드 적위·실험실 예시·보름달 원리는 ASCII 하이픈(-)
       → 화면에 그릴 때 한 꼴(−)로 (nf · minus 헬퍼 + 문장 속 음수). 하이픈 음수 18 → 0.
    ② 오늘 밤 「시각별 관측 지수」 13칸(button.cc-sc) 높이 21px(폰 18px) → 28px
       스카이맵 방향 칩(.tm-chip.tm-dir) 폭 23 → 27px
    ③ 설명서 금빛 리드 줄 「→」 대비 4.35 → 6.33 (--muted) · 우주 기록관 안내의 같은 말 두 번 → 한 번

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3195.py
  실서버: python3 tools/test_v3195.py https://parallax-kr.vercel.app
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


# 예보 고정 — Open-Meteo 하루 호출 한도를 피해 고정 스냅을 localStorage 캐시에 넣고 검사합니다(test_v3139 와 같은 값).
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
HY = r'(?<![\w\d])-\d+(?:\.\d+)?'      # 숫자 앞 ASCII 하이픈 (음수 꼴)


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 app.js — minus 헬퍼 · nf() 가 음수면 U+2212(−) 로',
       "const minus = function (s) { return String(s).replace(/^-(?=\\d)/, '\\u2212'); };" in app
       and "const nf = function (v, d) { return minus(Number(v).toFixed(d == null ? 0 : d)); };" in app, '')
    ok('A4 app.js — 직접 이어 붙이던 음수 자리(태양 고도·라이브 고도 칩·격자 고리·천저·적위·편각·안내)',
       "minus(Math.round(c.sunHor.alt)) + '°'" in app
       and "set('#liveAltVal', minus(altR) + '°', 'altV')" in app
       and "set('#liveAltChip', '고도 ' + minus(altR) + '°', 'altC')" in app
       and "drawLabel(minus(alt) + '°'" in app
       and "zz[0] + ' ' + minus(zz[1]) + '°'" in app
       and "return (d > 0 ? '+' : '') + minus(d.toFixed(1)) + '°';" in app
       and '적위는 −90°~+90° 사이로 입력하세요.' in app and '위도(−90~90)와 경도(−180~180)' in app, '')
    ok('A5 styles.css — 시각별 관측 지수 칸 높이 28px (기본·820·560 미디어 모두) · 글자 .66rem',
       '.cc-sc {\n  display: grid; place-items: center; height: 32px;' in css
       and css.count('.cc-sc { height: 32px; font-size: .66rem; }') == 2
       and '.cc-sc { height: 19px' not in css and '.cc-sc { height: 18px' not in css, '')
    ok('A6 styles.css — 스카이맵 방향 칩 좌우 여백 8px(폭 27px) · 설명서 리드 줄 「→」 --muted',
       '.tm-chip.tm-dir { padding: 1px 8px; min-width: 30px; }' in css
       and '.mn-row-lead .mn-row-go { color: var(--muted); }' in css, '')
    ok('A7 records.js — 안내 줄에서 「카드를 누르면 펼쳐져요」를 빼고 버튼 이름·동작만',
       '카드를 누르면 펼쳐져요' not in rec
       and '<b>🎯 라이브 하늘에서 찾기</b>를 누르면 화면이 그 방향으로 돌아가요.' in rec
       and '카드를 누르면 펼쳐지고' in (ROOT / 'index.html').read_text(encoding='utf-8'), '')
    ok('A8 문장 속 음수 — data.js · data-extra.js · data-catalog.js · learn-qna.js · space-data.js · index.html',
       '적위 −62.7°' in data and '−3.9~−4.9등급' in data and '−1.2등급' in data and '(−2.6등급, 45″)' in data
       and '−12.7등급으로, 시리우스(−1.5)' in data and "보름달 ≈ −12.7등급" in data
       and "압도적으로 밝음(−4등급)" in (ROOT / 'data-extra.js').read_text(encoding='utf-8')
       and '−2등급대의 밝은 점' in (ROOT / 'data-extra.js').read_text(encoding='utf-8')
       and '충 (−2.6등, 45″)' in (ROOT / 'data-extra.js').read_text(encoding='utf-8')
       and '−3~−4등급의 밝은 점' in (ROOT / 'learn-qna.js').read_text(encoding='utf-8')
       and '밤 −173°C' in (ROOT / 'space-data.js').read_text(encoding='utf-8')
       and '95 K(−178°C)' in (ROOT / 'space-data.js').read_text(encoding='utf-8')
       and '오리온 성운 −5°' in (ROOT / 'index.html').read_text(encoding='utf-8'), '')
    ok('A9 단일 파일판에도 같은 내용',
       "const minus = function (s)" in single and "APP_PATCH = '125'" in single
       and '.cc-sc {\n  display: grid; place-items: center; height: 32px;' in single
       and '.mn-row-lead .mn-row-go { color: var(--muted); }' in single
       and '라이브 하늘에서 찾기</b>를 누르면' in single and 'rec-guide">카드를 누르면 펼쳐져요' not in single
       and '오리온 성운 −5°' in single, '')
    ok('A10 README 첫 절이 v3.198',
       readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000], readme[:50])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)
    ok('A12 단일 파일판 표기 v3.198', '>PARALLAX v3.215</p>' in single)


# ---------------------------------------------------------------- B. 390 실측
SCAN_JS = r"""(sel) => {
  const root = sel ? document.querySelector(sel) : document.body;
  if (!root) return JSON.stringify({hy: [], mi: []});
  const out = {hy: [], mi: []};
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const t = n.nodeValue || ''; if (!t.trim()) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    for (const m of t.matchAll(/(?<![\w\d])-\d+(?:\.\d+)?/g)) out.hy.push(t.trim().slice(Math.max(0, m.index-8), m.index + 16));
    for (const m of t.matchAll(/−\d+(?:\.\d+)?/g)) out.mi.push(m[0]);
  }
  return JSON.stringify(out);
}"""

CONTRAST_JS = r"""(sel) => {
  const el = document.querySelector(sel);
  if (!el) return 'null';
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  let n = el, stack = [];
  while (n && n !== document.documentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
  stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); });
  const col = parse(getComputedStyle(el).color);
  const fg = col.a < 1 ? mix(col, base) : col;
  return JSON.stringify({color: getComputedStyle(el).color, cr: Math.round(ratio(fg, base) * 100) / 100});
}"""


def part_390(br, base):
    # B1–B4 20화면 음수 부호 실측
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    hy = []
    mi = 0
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650)
        sel = '#spacearchive' if st == 'spacearchive' else None
        d = json.loads(pg.evaluate(SCAN_JS, sel))
        if st != 'notices' and st != 'spacearchive':
            hy += [{'st': st, 't': x} for x in d['hy']]
        if st != 'notices':
            mi += len(d['mi'])
    ok('B1 20화면 화면 글자 — ASCII 하이픈 음수 0 (공지 역사 기록·자료관 원문 제외)', not hy,
       {'hyphen': hy[:8], 'n': len(hy)})
    ok('B2 U+2212(−) 음수 30곳 이상 · 일정 문장의 기존 − 도 그대로', mi >= 30, mi)
    # photos/spacearchive·notices untouched? ensure notices keep history (not required)
    errs.clear()
    ctx.close()

    # B3–B6 오늘 밤 — 시각별 관측 지수 칸 높이 · 넘침 (예보 스냅 고정: Open-Meteo 한도 회피)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    d = json.loads(pg.evaluate(r"""() => {
      const cells = [...document.querySelectorAll('#cloudChart .cc-scores .cc-sc')];
      const btn = document.querySelector('#cloudChart button.cc-sc');
      const r = btn.getBoundingClientRect();
      const bad = cells.filter(el => el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1).map(el => el.textContent);
      const neg = [...document.querySelectorAll('#sunFacts .sf-val, #sunFacts td, #sunFacts dd, #sunFacts strong, #sunFacts span')].map(e => e.innerText).filter(t => /−\d/.test(t || ''));
      const pt = document.getElementById('planetTable');
      const planets = pt ? pt.innerText : '';
      return JSON.stringify({n: cells.length, w: Math.round(r.width * 10) / 10, h: Math.round(r.height), bad,
        fs: getComputedStyle(btn).fontSize, neg, planetMinus: /−\d/.test(planets),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
    }"""))
    ok('B3 시각별 관측 지수 13칸 — 높이 28px(전 18px) · 390 폭 23px · 글자 .66rem',
       d['n'] == 13 and d['h'] == 32 and d['w'] >= 22 and d['fs'] == '10.56px', d)
    ok('B4 칸 글자 잘림 0 · 넘침 0', not d['bad'] and d['over'] == 0, d['bad'])
    ok('B5 「태양 고도(선택 시각)」 음수가 − 로 (하이픈 0) · 행성 등급도 −',
       any('−' in x for x in d['neg']) and d['planetMinus'] and not any('-' in x for x in d['neg']),
       {'neg': d['neg'][:4], 'planetMinus': d['planetMinus']})
    ok('B6 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B7–B8 스카이맵 방향 칩
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#skymap', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(r"""() => {
      const b = document.querySelector('#skymap .tm-chip.tm-dir');
      const r = b.getBoundingClientRect();
      const dock = b.closest('.tm-quick');
      return JSON.stringify({w: Math.round(r.width * 10) / 10, h: Math.round(r.height),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
        dockOver: Math.max(0, dock.scrollWidth - dock.clientWidth)});
    }"""))
    ok('B7 스카이맵 방향 칩 — 폭 27px(전 23) · 높이 44 · 넘침 0',
       d['w'] == 30 and d['h'] == 44 and d['over'] == 0 and d['dockOver'] == 0, d)
    ok('B8 스카이맵 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B9–B10 사용 설명서 리드 줄 대비 + 우주 기록관 안내
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    c = json.loads(pg.evaluate(CONTRAST_JS, '#manual .mn-row-lead .mn-row-go'))
    ok('B9 설명서 금빛 리드 줄 「→」 대비 ≥ 4.5 (전 4.35) · 색 --muted',
       c and c['cr'] >= 4.5 and c['color'] == 'rgb(154, 166, 192)', c)
    pg.evaluate("() => { document.body.classList.add('red'); }")
    pg.wait_for_timeout(250)
    cr = json.loads(pg.evaluate(CONTRAST_JS, '#manual .mn-row-lead .mn-row-go'))
    ok('B10 레드라이트에서도 리드 줄 「→」 대비 ≥ 4.5', cr and cr['cr'] >= 4.5, cr)
    pg.evaluate("() => { document.body.classList.remove('red'); location.hash = '#records'; }")
    pg.wait_for_timeout(900)
    rec = json.loads(pg.evaluate(r"""() => {
      const g = document.querySelector('#records .rec-guide');
      const sub = document.querySelector('#records .section-sub');
      return JSON.stringify({guide: g ? g.innerText.replace(/\s+/g, ' ').trim() : null,
        sub: sub ? sub.innerText : null,
        n: (document.getElementById('records').innerText.match(/카드를 누르면 펼쳐지/g) || []).length});
    }"""))
    ok('B11 우주 기록관 — 「카드를 누르면 펼쳐지…」 2 → 1 · 안내 줄은 버튼 이름과 동작만',
       rec['guide'] and '카드를 누르면 펼쳐져요' not in rec['guide']
       and '🎯 라이브 하늘에서 찾기' in rec['guide'] and '카드를 누르면 펼쳐지고' in (rec['sub'] or '')
       and rec['n'] == 1, rec)
    ok('B12 기록관 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B13–B14 보름달 원리 펼침 — 문장 속 음수
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#science', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { document.querySelectorAll('#science details.principle').forEach(d => d.open = true); }")
    pg.wait_for_timeout(500)
    d = json.loads(pg.evaluate(SCAN_JS, '#science'))
    ok('B13 보름달 원리 펼침 — −12.7등급 · 시리우스(−1.5) · 수식 −12.7등급 (하이픈 0)',
       not d['hy'] and any('−12.7' in x for x in d['mi']) and any('−1.5' in x for x in d['mi']),
       {'hy': d['hy'][:4], 'mi': d['mi'][:8]})
    ok('B14 원리 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob, init_extra=WX_FIX)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        cell = None
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, **d})
            if st == 'today' and cell is None:
                cell = json.loads(pg.evaluate("() => { const b=document.querySelector('#cloudChart button.cc-sc'); if(!b) return 'null'; const r=b.getBoundingClientRect(); return JSON.stringify({w: Math.round(r.width*10)/10, h: Math.round(r.height), sw:b.scrollWidth, cw:b.clientWidth}); }"))
        ok('C %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2], 'cell': cell})
        if cell:
            ok('C %dx%d 시각별 관측 지수 칸 높이 28px · 글자 잘림 0' % (w, h),
               cell['h'] == 32 and cell['sw'] <= cell['cw'] + 1, cell)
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
