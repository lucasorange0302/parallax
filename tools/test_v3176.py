#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.175 → v3.176 — 🔴 레드라이트 모드에 파란 빛이 남아 있던 다섯 곳

  21시 야간 회차. 레드라이트는 간상세포(로돕신)를 지키려고 파란 빛을 없애는 화면인데,
  색을 변수(--text·--muted·--accent-3 …)로 쓰지 않고 값으로 박아 둔 자리는 붉게 바뀌지
  않아 어두운 곳에서 혼자 파랗게 빛나고 있었습니다. 실브라우저 20화면 실측:
    ① 「오늘 밤」 시간별 구름·강수 — 비 오는 시각 이름표(#a8c8ff) + 빗줄기의 푸른 빛(box-shadow)
    ② 밤하늘 달력 — 달 뜨고 짐 시각(.skc-pct #9fabc4) · 달 SVG 의 어두운 원판(#151d30)
    ③ 학습관 그림 35장 — 값으로 박힌 파란 점·선·바탕(rgba(138,182,255,α) · #9db4ff · #b79cff)
    ④ 행성 표 — 파란 두 행성(천왕성·해왕성)의 색 점
  → 붉은 기운으로(그림은 **밝기(휘도)를 지키고 색만** 옮겨 위계 유지). 20화면 파란 우세 118 → 0.
  남긴 것: 「반사성운은 왜 파란가」 도해의 옅은 고리(불투명도 .05~.15) — 그것이 가르치는 내용.

  A 판·소스 계약      — v3.176 · 캐시 2026-12-16.5 · 다섯 곳 규칙 · moon-dark 클래스
  B 🔴 20화면          — 390·1280 레드라이트에서 파란 우세 0 (계산값 휘도·색 검사)
  C 🔴 자리별 실측      — 달력 시각·달 원판·비 오는 시각 이름표·빗줄기 빛이 실제로 따뜻한가
  D 🔴 학습관 그림      — 35장 전부 파란 fill/stroke 0 · 밝기 순서 유지(분광형 O~M)
  E ⚪ 일반 모드        — 색이 그대로(파랑 유지) · 20화면 × 3기기 넘침·깨짐·오류 0
  F 전수              — 390·360·1280 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3176.py
  실서버: python3 tools/test_v3176.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3176_remote' if REMOTE else 'v3176')
SHOT.mkdir(parents=True, exist_ok=True)
TAG = 'r_' if REMOTE else ''

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def J(x):
    return json.loads(x) if isinstance(x, str) else x


# ------------------------------------------------------------------ 계측 JS
# 레드라이트에서 「파란 우세」 계산값 — 필터로 칠하는 .tw-bar 는 계산값이 아니라 픽셀로 확인합니다.
BLUE = r"""() => {
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null; return (b > r + 25 && b > g + 10) ? String(c) : null; };
  const hits = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const list = [];
    ['color', 'backgroundColor', 'fill', 'stroke'].forEach(k => { const v = bluish(cs[k]); if (v) list.push(k + '=' + v); });
    if (cs.boxShadow && cs.boxShadow !== 'none') (cs.boxShadow.match(/rgb[a]?\([^)]+\)/g) || []).forEach(x => { if (bluish(x)) list.push('shadow=' + x); });
    if (list.length) hits.push({ cls: (el.className || el.tagName).toString().slice(0, 36), v: list.slice(0, 2) });
  });
  return JSON.stringify({ n: hits.length, hits: hits.slice(0, 6), red: document.body.classList.contains('red') });
}"""

# 자리별 실측 — 달력 시각 · 달 원판 · 비 오는 시각 이름표 · 빗줄기 빛
SPOTS = r"""() => {
  const one = s => document.querySelector(s);
  const col = s => { const e = one(s); return e ? getComputedStyle(e).color : null; };
  const moon = one('.sum-moon svg circle, #skcGrid .skc-moon svg circle');
  const rain = one('.cc-bar .cc-rain');
  const wet = one('.cc-col.is-wet .cc-h');
  const pct = one('#skcGrid .skc-pct');
  return JSON.stringify({
    moonFill: moon ? getComputedStyle(moon).fill : null,
    moonStroke: moon ? getComputedStyle(moon).stroke : null,
    pct: pct ? getComputedStyle(pct).color : null,
    wet: wet ? getComputedStyle(wet).color : null,
    rainShadow: rain ? getComputedStyle(rain).boxShadow : null,
    muted: getComputedStyle(document.body).getPropertyValue('--muted').trim(),
    red: document.body.classList.contains('red')
  });
}"""

FIGS = r"""(keys) => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs';
    host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:1;background:#000'; document.body.appendChild(host); }
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null; return (b > r + 25 && b > g + 10) ? String(c) : null; };
  const seen = {};
  keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    host.querySelectorAll('svg *').forEach(el => {
      const cs = getComputedStyle(el);
      [['fill', cs.fill], ['stroke', cs.stroke]].forEach(p => { const v = bluish(p[1]);
        if (v) { const key = el.tagName + '|' + p[0] + '|' + v; seen[key] = (seen[key] || 0) + 1; } });
    });
  });
  host.innerHTML = '';
  return JSON.stringify(seen);
}"""

SPECTRAL = r"""() => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs'; document.body.appendChild(host); }
  host.innerHTML = window.LearnFigs.html('spectral');
  const bars = [...host.querySelectorAll('rect')].slice(0, 7).map(r => {
    const cs = getComputedStyle(r);
    const m = cs.fill.match(/[\d.]+/g) || [0, 0, 0];
    const L = 0.2126 * (+m[0] / 255) + 0.7152 * (+m[1] / 255) + 0.0722 * (+m[2] / 255);
    return { fill: cs.fill, lum: Math.round(L * 1000) / 1000 };
  });
  host.innerHTML = '';
  return JSON.stringify(bars);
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
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}

    T.ok('A1 app.js — 판 표기 v3.176 이상 (APP_PATCH 86 이상)',
         int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1)) >= 86, re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    def _v(s):
        m = re.search(r'data-app-version[^>]*>PARALLAX v3[.](\d+)<', s)
        return int(m.group(1)) if m else -1
    T.ok('A2 네 판 모두 「PARALLAX v3.176 이상」',
         all(_v(s) >= 176 for s in list(pages.values()) + [single]),
         [p for p, s in pages.items() if _v(s) < 176] + ['single=%d' % _v(single)])
    T.ok('A3 sw.js 캐시 2026-12-16.5 이상',
         re.search(r"var VERSION = '([0-9.-]+)';", sw).group(1) >= '2026-12-16.5',
         re.search(r"var VERSION = '([0-9.-]+)';", sw).group(1))
    T.ok('A4 비 오는 시각 이름표 — body.red .cc-col.is-wet .cc-h 가 따뜻한 색',
         'body.red .cc-col.is-wet .cc-h { color: #ffb08a; }' in css
         and 'body.red .cc-col.is-wet .cc-h { color: #ffb08a; }' in single)
    T.ok('A5 빗줄기 빛 — body.red .cc-bar .cc-rain 의 box-shadow 가 붉은 기운',
         re.search(r'body\.red \.cc-bar \.cc-rain \{[^}]*box-shadow: 0 0 6px rgba\(255, 150, 110, \.5\)', css) is not None
         and 'rgba(255, 150, 110, .5)' in single)
    T.ok('A6 달의 어두운 원판 — moonSvg 에 class="moon-dark" · body.red .moon-dark fill #2a1410',
         'class="moon-dark"' in app and 'body.red .moon-dark { fill: #2a1410;' in css
         and 'moon-dark' in single)
    T.ok('A7 달력 시각 — body.red .skc-pct 가 --muted(붉은 회색)',
         'body.red .skc-pct, body.red .skc-pct.is-none { color: var(--muted); }' in css
         and 'body.red .skc-pct, body.red .skc-pct.is-none { color: var(--muted); }' in single)
    T.ok('A8 학습관 그림 — 파란 값들을 body.red svg [fill/stroke=…] 로 따뜻하게(29+7규칙)',
         len(re.findall(r'body\.red svg \[(fill|stroke)="', css)) >= 38
         and 'body.red svg [fill="rgba(138,182,255,.28)"] { fill: rgba(226,135,102,0.28); }' in css
         and 'body.red svg [fill="#9db4ff"] { fill: #e48967; }' in css
         and len(re.findall(r'body\.red svg \[(fill|stroke)="', single)) >= 38)
    T.ok('A9 행성 표 — 파란 두 행성(천왕성·해왕성)의 색 점만 따뜻하게',
         'dot-color[style*="9fe8e0"]' in css and 'dot-color[style*="9db8ff"]' in css and 'background: #ff9a72 !important' in css)
    T.ok('A10 README 에 이번 회차(v3.176) 기록', 'v3.176' in readme and '2026-12-16 21시' in readme)


# ------------------------------------------------------------------ B 🔴 20화면 파란 우세
def part_b(br, base):
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(1200)
        pg.keyboard.press('r')
        pg.wait_for_timeout(500)
        st = pg.evaluate("() => document.body.classList.contains('red')")
        T.ok('B0 %dx%d 레드라이트가 켜졌다' % (w, h), st is True, st)
        bad = {}
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1700)
            d = J(pg.evaluate(BLUE))
            if d['n']:
                bad[v] = d['hits']
        T.ok('B1 %dx%d 20화면 레드라이트 — 파란 우세 0곳 (예전 118곳)' % (w, h), not bad, bad)
        if w == 390:
            pg.evaluate("location.hash = '#today'")
            pg.wait_for_timeout(900)
            el = pg.query_selector('.cc-scores')
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(400)
            pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(SHOT / (TAG + 'm390_red_hours.png')))
        if w == 1280:
            pg.evaluate("location.hash = '#calendar'")
            pg.wait_for_timeout(1200)
            el = pg.query_selector('#skcGrid')
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(400)
            pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(SHOT / (TAG + 'd1280_red_calendar.png')))
        T.ok('B2 %dx%d 레드라이트 과정 콘솔 오류 0' % (w, h), not errs, errs[:3])
        ctx.close()


# ------------------------------------------------------------------ C 🔴 자리별 실측
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1400)
    pg.keyboard.press('r')
    pg.wait_for_timeout(500)
    pg.evaluate("location.hash = '#calendar'")
    pg.wait_for_timeout(1600)
    d = J(pg.evaluate(SPOTS))
    # v3.179 — 단계 배경(t3·t4) 칸은 대비를 위해 조금 더 밝은 살구색(각 #f5b092 · #ffd0b6), 나머지 칸은 --muted.
    T.ok('C1 달력 — 달 뜨고 짐 시각이 붉은 계열 보조 색(--muted 또는 t3·t4 밝은 살구)',
         d['pct'] in ('rgb(208, 115, 76)', 'rgb(245, 176, 146)', 'rgb(255, 208, 182)'),
         {'pct': d['pct'], 'muted': d['muted']})
    T.ok('C2 달의 어두운 원판 — #2a1410 (파란 기운 0)', d['moonFill'] is not None and d['moonFill'] == 'rgb(42, 20, 16)',
         d['moonFill'])
    pg.screenshot(path=str(SHOT / (TAG + 'm390_red_calendar.png')))
    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1500)
    d2 = J(pg.evaluate(SPOTS))
    T.ok('C3 비 오는 시각 이름표 — #ffb08a (예전 #a8c8ff)', d2['wet'] is None or d2['wet'] == 'rgb(255, 176, 138)',
         d2['wet'])
    T.ok('C4 빗줄기 빛 — box-shadow 가 붉은 기운(파란 rgba(120,170,255) 아님)',
         d2['rainShadow'] is None or ('120, 170, 255' not in d2['rainShadow'] and '255, 150, 110' in d2['rainShadow']),
         d2['rainShadow'])
    el = pg.query_selector('.cc-scores')
    if el:
        el.scroll_into_view_if_needed()
        pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / (TAG + 'm390_red_hours_zoom.png')))
    T.ok('C5 자리별 실측 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ D 🔴 학습관 그림 35장
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1600)
    pg.keyboard.press('r')
    pg.wait_for_timeout(400)
    keys = pg.evaluate("() => window.LearnFigs.keys")
    seen = J(pg.evaluate(FIGS, keys))
    T.ok('D1 학습관 그림 %d장 — 레드라이트에서 파란 fill·stroke 0 (예전 62곳)' % len(keys), not seen, seen)
    bars = J(pg.evaluate(SPECTRAL))

    def L(rgb):
        r, g, b = [v / 255.0 for v in rgb]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    def rgb_of(c):
        m = re.findall(r'[\d.]+', c or '')
        return [int(float(x)) for x in m[:3]] if len(m) >= 3 else [0, 0, 0]

    cols = [rgb_of(b['fill']) for b in bars]
    bluish = [c for c in cols if c[2] > c[0] + 25 and c[2] > c[1] + 10]
    lums = [L(c) for c in cols]
    # 원래 O < B < A(흰색) 의 밝기 순서가 남아 있는가
    order_ok = lums[0] < lums[1] < lums[2] and abs(lums[2] - 0.85) < 0.1
    T.ok('D2 분광형 O~M 띠 — 파랑 없이 따뜻한 색 7개 · O < B < A 밝기 순서 유지(A 는 흰색 그대로)',
         len(bars) == 7 and not bluish and order_ok,
         {'fills': [b['fill'] for b in bars], 'lum': [round(x, 3) for x in lums]})
    pg.evaluate("""() => { let h = document.getElementById('shotFig');
      if (!h) { h = document.createElement('div'); h.id = 'shotFig';
        h.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:9999;background:#080000;padding:6px'; document.body.appendChild(h); }
      h.innerHTML = window.LearnFigs.html('spectral'); }""")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / (TAG + 'm390_red_fig_spectral.png')))
    pg.evaluate("() => { const h = document.getElementById('shotFig'); if (h) h.remove(); }")
    T.ok('D3 그림 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ E ⚪ 일반 모드
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1600)
    d = J(pg.evaluate(SPOTS))
    T.ok('E1 일반 모드 — 달력 시각 #9fabc4 그대로', d['pct'] == 'rgb(159, 171, 196)', d['pct'])
    T.ok('E2 일반 모드 — 달의 어두운 원판 #151d30 그대로', d['moonFill'] == 'rgb(21, 29, 48)', d['moonFill'])
    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1400)
    d2 = J(pg.evaluate(SPOTS))
    T.ok('E3 일반 모드 — 비 오는 시각 이름표 #a8c8ff 그대로', d2['wet'] is None or d2['wet'] == 'rgb(168, 200, 255)', d2['wet'])
    T.ok('E4 일반 모드 — 빗줄기 빛 rgba(120,170,255,.55) 그대로',
         d2['rainShadow'] is None or '120, 170, 255' in d2['rainShadow'], d2['rainShadow'])
    T.ok('E5 일반 모드 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ F 전수
def part_f(br, base):
    fails = []
    for (w, h, mob) in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        bad = {}
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
            r = J(pg.evaluate(PROBE))
            if r['over'] > 0 or r['broken']:
                bad[v] = r
        if bad:
            fails.append((w, h, bad))
        if errs:
            fails.append((w, h, {'errs': errs[:3]}))
        ctx.close()
    T.ok('F1 20화면 × 3기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not fails, fails[:2])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br, base)
            part_c(br, base)
            part_d(br, base)
            part_e(br, base)
            part_f(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()

    good = sum(1 for r in T.RES if r['ok'])
    print('\n=== %d/%d 통과%s' % (good, len(T.RES), ' (실서버 %s)' % BASE if REMOTE else ''))
    for r in T.RES:
        if not r['ok']:
            print(' FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])
    return 0 if good == len(T.RES) else 1


if __name__ == '__main__':
    sys.exit(main())
