#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.176 → v3.177 — 🔴 레드라이트에 남아 있던 초록(민트) · 🎯 「가장 좋은 관측 시간」을 같은 점수 구간 끝까지

  00시 야간 회차. v3.176 이 레드라이트의 **파란** 빛을 걷어낸 뒤, 같은 방식으로 남아 있던
  **초록**을 찾았습니다. 민트 #7ee0c0 은 정상 모드의 보조 강조색(--accent-2)인데, 레드라이트에서
  --accent-2 는 #ff8a5c 로 바뀌어도 그림 10장은 그 색을 **문자열로 박아** 그려 초록이 그대로 남았습니다.
    ① 학습관 그림 10장(cmb-recomb · ladder · gravlens · onion-shell · pulsar-kilonova · lens-geometry ·
       kardashev · galaxy-merge · hubble-fork · nebula-cycle) — 민트 점·선·바탕 52곳 · 값 24종
    ② 지도(시·도·명소)의 독도 점 하나
  → 민트는 **금빛(#dcac63)** 으로. 한 그림에 파랑 계열(→주황 #e28766)과 민트 계열이 함께 나오므로
    색 계열을 나누고, 휘도 비율(0.74)은 파랑과 같게 두어 그림 안의 밝기 순서(민트 > 파랑)를 지킵니다.

  그리고 「가장 좋은 관측 시간」이 **정점에서 3시간에서 끊기던** 규칙을 고칩니다 — 19~24시가 모두
  75점인 밤에도 「19시 – 21시」로 잘려, 나머지 두 시간이 더 나쁜 것처럼 읽혔습니다.
  → 정점과 2점 안쪽인 옆 시간을 끝까지 붙여 「19시 – 00시 지수 75점」. 띠·막대의 강조도 같은 구간.

  A 판·소스 계약      — v3.177 · 캐시 2026-12-17.1 · 민트→금빛 24규칙 · 정점 ±2 확장
  B 🔴 35장 그림      — 390·1280 레드라이트에서 초록 fill/stroke 0 (예전 52곳)
  C 🔴 자리별 실측     — hubble-fork 타원·onion-shell C 껍질 행 바탕·독도 점이 실제로 금빛인가
  D 밝기 순서         — 금빛(민트) > 주황(파랑) 휘도 · 일반 모드 민트 그대로
  E 🎯 가장 좋은 시간 — 정점 ±2 확장 규칙(단위) · 12/31 고정 예보 「19시 – 00시」·띠·막대 강조 6칸
  F 전수             — 391·360·1280 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0 · 일반 모드 20화면 훼손 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3177.py
  실서버: python3 tools/test_v3177.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3177_remote' if REMOTE else 'v3177')
SHOT.mkdir(parents=True, exist_ok=True)
TAG = 'r_' if REMOTE else ''

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 예보 고정 — 2026-12-31 서울 밤(구름 0% · 비 없음) 스냅(test_v3175 와 같은 방식).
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
GREEN_FIGS = r"""(keys) => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs';
    host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:1;background:#000'; document.body.appendChild(host); }
  const green = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null; return (g > r + 25 && g > b + 10) ? String(c) : null; };
  const seen = {}; const perFig = {};
  keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    host.querySelectorAll('svg, svg *').forEach(el => {
      const cs = getComputedStyle(el);
      [['fill', cs.fill], ['stroke', cs.stroke]].forEach(p => { const v = green(p[1]);
        if (v) { const key = el.tagName + '|' + p[0] + '|' + v; seen[key] = (seen[key] || 0) + 1;
                 perFig[k] = (perFig[k] || 0) + 1; } });
    });
  });
  host.innerHTML = '';
  return JSON.stringify({ n: Object.keys(seen).length, seen: seen, perFig: perFig, figs: keys.length });
}
"""

GREEN_VIEWS = r"""() => {
  const green = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null; return (g > r + 25 && g > b + 10) ? String(c) : null; };
  const hits = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    ['color', 'backgroundColor', 'fill', 'stroke'].forEach(k => { const v = green(cs[k]);
      if (v) hits.push((el.getAttribute('class') || el.tagName) + ' ' + k + '=' + v); });
  });
  return JSON.stringify({ n: hits.length, hits: hits.slice(0, 6) });
}
"""

# 자리별 — 그림을 화면에 띄워 그 안의 민트 출신 요소를 실측
MINT_SPOTS = r"""() => {
  let h = document.getElementById('shotFig');
  if (!h) { h = document.createElement('div'); h.id = 'shotFig';
    h.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:9999;background:#080000'; document.body.appendChild(h); }
  const grab = (key, sel, prop) => {
    h.innerHTML = window.LearnFigs.html(key);
    const el = h.querySelector(sel);
    if (!el) return null;
    return { v: getComputedStyle(el)[prop], tag: el.tagName, attr: el.getAttribute(prop) };
  };
  const out = {
    forkStroke: grab('hubble-fork', '[stroke^="rgba(126,224,192"]', 'stroke'),
    forkFill: grab('hubble-fork', '[fill^="rgba(126,224,192"]', 'fill'),
    shellFill: grab('onion-shell', '[fill^="rgba(126,224,192"]', 'fill'),
    shellStroke: grab('onion-shell', '[stroke^="rgba(126,224,192"]', 'stroke'),
    mergeFill: grab('galaxy-merge', '[fill^="rgba(126,224,192"]', 'fill'),
    mergeStroke: grab('galaxy-merge', '[stroke^="rgba(126,224,192"]', 'stroke'),
    nebFill: grab('nebula-cycle', '[fill^="rgba(126,224,192"]', 'fill')
  };
  h.innerHTML = '';
  return JSON.stringify(out);
}
"""

# 일반 모드 — 같은 요소의 민트가 그대로인가
MINT_NORMAL = r"""() => {
  let h = document.getElementById('shotFig');
  if (!h) { h = document.createElement('div'); h.id = 'shotFig'; document.body.appendChild(h); }
  h.innerHTML = window.LearnFigs.html('hubble-fork');
  const el = h.querySelector('ellipse[stroke^="rgba(126,224,192"]');
  const v = el ? getComputedStyle(el).stroke : null;
  h.innerHTML = '';
  return JSON.stringify({ normal: v });
}
"""

DOKDO = r"""() => {
  const c = document.querySelector('#krMapSvg .kr-dokdo circle, .kr-dokdo circle');
  return JSON.stringify({ fill: c ? getComputedStyle(c).fill : null,
    ok: !!c });
}
"""

# 정점 ±2 확장 — 단위 시험(합성 목록)
WINDOW = r"""() => {
  const mk = (arr) => arr.map((s, i) => ({ abs: 18 + i, score: s }));
  const one = (arr) => { const w = OneulBam.bestHourWindow(mk(arr)); return w && {
    from: w.fromAbs, to: w.toAbs, len: w.len, mean: Math.round(w.mean * 100) / 100, flat: w.flat }; };
  return JSON.stringify({
    // 19~24시 75 · 25시 72 · 26~29시 57 → 정점 75, ±2(73) 안쪽인 19~24 만
    plateau: one([null, 75, 75, 75, 75, 75, 75, 72, 57, 57, 57, 57, null]),
    // 3점 낙차는 붙지 않는다
    drop3: one([null, 80, 79, 76, 70, 60, null, null, null, null, null, null, null]),
    // 한 시간만 높고 양옆이 3점 낮으면 그 한 시간
    peak1: one([null, 50, 50, 50, 50, 58, 55, 50, 50, 50, 50, 50, null]),
    // 밤새 같은 값 — flat
    flat: one([null, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, null])
  });
}
"""

HERO = r"""() => {
  const t = s => { const e = document.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
  return JSON.stringify({
    rec: t('.cc-recommend'),
    strip: [...document.querySelectorAll('#cloudChart .cc-sc')].map(e => ({
      abs: e.getAttribute('data-abs'), txt: (e.textContent || '').trim(), best: e.className.indexOf('is-best') >= 0 })),
    cols: [...document.querySelectorAll('#cloudChart .cc-col')].map(e => ({
      abs: e.getAttribute('data-abs'), best: e.className.indexOf('is-best') >= 0 })),
    card: (() => { const d = OneulBam.nightCardData(); return d && d.best ? d.best : null; })()
  });
}
"""

LUM = r"""(css) => {
  const lum = (c) => { const m = c.match(/[\d.]+/g); if (!m) return null;
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return +(0.2126 * f(+m[0]) + 0.7152 * f(+m[1]) + 0.0722 * f(+m[2])).toFixed(3); };
  return JSON.stringify({ gold: lum(css[0]), orange: lum(css[1]) });
}
"""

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
}
"""


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}
    nd = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    # v3.178 — 이 검사는 「이번 판이 v3.177 이상인가」만 봅니다(판이 오를 때마다 고치지 않게).
    _patch = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    _rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    T.ok('A1 app.js — 판 표기 v3.177 이상 (APP_PATCH ≥ 87)', (_rel > 39 or (_rel == 39 and _patch >= 87)) and 'v3.177' in app,
         {'rel': _rel, 'patch': _patch})
    _label = 'PARALLAX v%d.%d' % (_rel // 10, (_rel % 10) * 10 + _patch)
    T.ok('A2 네 판 모두 「%s」' % _label,
         all(_label in s for s in pages.values()) and _label in single,
         [p for p, s in pages.items() if _label not in s])
    # v3.184 — 뒤 회차가 날짜를 넘겨도 통과하도록 '연·월·일' 비교로 바꿨습니다.
    _m = re.search(r"var VERSION = '(\d{4})-(\d\d)-(\d\d)\.(\d+)'", sw)
    T.ok('A3 sw.js 캐시 2026-12-17.1 이상',
         bool(_m) and tuple(int(x) for x in _m.groups()) >= (2026, 12, 17, 1),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))

    rules = re.findall(r'body\.red svg \[(fill|stroke)="(rgba\(126,224,192[^"]*)"\] \{ \1: (rgba\(220,172,99,[^)]*\)); \}', css)
    T.ok('A4 styles.css — 민트 rgba(126,224,192,α) 24규칙 → 금빛(알파 유지)',
         len(rules) == 24 and all(r[2].startswith('rgba(220,172,99,') for r in rules),
         {'n': len(rules)})
    alphas_ok = True
    for attr, old, new in rules:
        a_old = re.search(r'([\d.]+)\)$', old).group(1)
        a_new = re.search(r'([\d.]+)\)$', new).group(1)
        if abs(float(a_old) - float(a_new)) > 1e-9:
            alphas_ok = False
    T.ok('A5 민트 규칙 24개 — 알파가 값마다 그대로(옅은 바탕은 옅게)', alphas_ok)
    T.ok('A6 단일 파일판에도 같은 규칙 24개 + 독도 점',
         len(re.findall(r'\[(?:fill|stroke)="rgba\(126,224,192', single)) >= 24
         and 'body.red .kr-dokdo circle { fill: #dcac63; }' in single)

    T.ok('A7 지도 독도 점 — body.red .kr-dokdo circle { fill: #dcac63; }',
         'body.red .kr-dokdo circle { fill: #dcac63; }' in css)

    T.ok('A8 app.js — bestScoreWindow 가 정점 ±2점까지 잇는다 (v3.177)',
         'const near = mx - 2;' in app
         and re.search(r'while \(a - 1 >= 0 && list\[a - 1\]\.score >= near\) a--;', app) is not None
         and re.search(r'while \(b \+ 1 < list\.length && list\[b \+ 1\]\.score >= near\) b\+\+;', app) is not None
         and 'v3.177 — 고른 구간(1~3시간) 양옆으로' in app)
    T.ok('A9 밤새 비슷한 밤 규칙(flat)은 그대로 — 임계 3점 · 4칸',
         'best.flat = (mx - mn) <= 3 && idx.length >= 4;' in app
         and '🌙 밤새 관측 지수가 비슷합니다' in app)

    # v3.178·v3.179 — 판이 오르면 최신 절이 위로 올라오므로 아래 절이 문서 어디에든 있으면 통과.
    T.ok('A10 README 에 v3.177 · 2026-12-17 00시 절이 있다',
         readme.lstrip().startswith('## ') and 'v3.177' in readme and '2026-12-17 00시' in readme,
         readme[:90])
    T.ok('A11 공지사항(data-notices)에 v3.177 항목이 있다', '"v": "3.177"' in nd,
         nd.split('items', 1)[1][:160])


# ------------------------------------------------------------------ B 🔴 35장 그림 초록
def part_b(br, base):
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#learn', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(1600)
        pg.keyboard.press('r')
        pg.wait_for_timeout(500)
        T.ok('B0 %dx%d 레드라이트가 켜졌다' % (w, h), pg.evaluate("() => document.body.classList.contains('red')") is True)
        keys = pg.evaluate("() => window.LearnFigs.keys")
        d = J(pg.evaluate(GREEN_FIGS, keys))
        T.ok('B1 %dx%d 학습관 그림 %d장 — 레드라이트 초록 fill/stroke 0 (예전 52곳 · 24값)' % (w, h, len(keys)),
           d['n'] == 0 and len(keys) >= 35, {'n': d['n'], 'seen': d['seen'], 'perFig': d['perFig']})
        bad = {}
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1700)
            g = J(pg.evaluate(GREEN_VIEWS))
            if g['n']:
                bad[v] = g['hits']
        T.ok('B2 %dx%d 20화면 레드라이트 — 초록 우세 0 (지도 독도 점 포함)' % (w, h), not bad, bad)
        T.ok('B3 %dx%d 과정 콘솔 오류 0' % (w, h), not errs, errs[:3])
        if w == 390:
            pg.evaluate("location.hash = '#learn'")
            pg.wait_for_timeout(900)
        ctx.close()


# ------------------------------------------------------------------ C 🔴 자리별 실측
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1500)
    pg.keyboard.press('r')
    pg.wait_for_timeout(400)
    d = J(pg.evaluate(MINT_SPOTS))

    def val(k):
        return (d.get(k) or {}).get('v')

    T.ok('C1 hubble-fork — 민트 타원 테두리가 금빛(알파 그대로)',
         val('forkStroke') is not None and val('forkStroke').startswith('rgba(220, 172, 99, 0.8'), d.get('forkStroke'))
    T.ok('C2 nebula-cycle — 민트 타원 바탕도 금빛(알파 그대로)',
         val('nebFill') is not None and val('nebFill').startswith('rgba(220, 172, 99, '), d.get('nebFill'))
    T.ok('C3 onion-shell — 「C 껍질」 행 바탕이 금빛(예전 민트)',
         val('shellFill') is not None and val('shellFill').startswith('rgba(220, 172, 99, '), d.get('shellFill'))
    T.ok('C4 galaxy-merge — 민트 타원·점이 금빛',
         val('mergeFill') is not None and val('mergeFill').startswith('rgba(220, 172, 99, ')
         and val('mergeStroke') is not None and val('mergeStroke').startswith('rgba(220, 172, 99, '),
         {'fill': d.get('mergeFill'), 'stroke': d.get('mergeStroke')})
    pg.evaluate("location.hash = '#sites'")
    pg.wait_for_timeout(2200)
    k = J(pg.evaluate(DOKDO))
    T.ok('C5 지도 독도 점 — 레드라이트에서 금빛 rgb(220, 172, 99)', k['ok'] and k['fill'] == 'rgb(220, 172, 99)', k)
    T.ok('C6 자리별 실측 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ D 밝기 순서·일반 모드
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1500)
    pg.keyboard.press('r')
    pg.wait_for_timeout(400)
    d = J(pg.evaluate(LUM, ['rgb(220, 172, 99)', 'rgb(226, 135, 102)']))
    T.ok('D1 레드라이트 — 금빛(민트 계열)이 주황(파랑 계열)보다 밝다: 밝기 순서 유지',
         d['gold'] is not None and d['orange'] is not None and d['gold'] > d['orange'] + 0.05, d)
    pg.keyboard.press('r')
    pg.wait_for_timeout(500)
    T.ok('D2 일반 모드로 돌아왔다', pg.evaluate("() => document.body.classList.contains('red')") is False)
    n = J(pg.evaluate(MINT_NORMAL))
    T.ok('D3 일반 모드 — 민트 rgba(126,224,192,α) 그대로',
         n['normal'] is not None and n['normal'].startswith('rgba(126, 224, 192, '), n)
    keys = pg.evaluate("() => window.LearnFigs.keys")
    g = J(pg.evaluate(GREEN_FIGS, keys))
    T.ok('D4 일반 모드 35장 — 민트 계열이 살아 있다(값 24종 · 52곳)', g['n'] >= 20, {'n': g['n']})
    T.ok('D5 일반 모드 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ E 🎯 가장 좋은 관측 시간
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra=WX_FIX)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1700)
    w = J(pg.evaluate(WINDOW))
    T.ok('E1 정점 ±2 확장 — 19~24시 75 · 25시 72 → 19~24시(6칸) 지수 75 (예전 19~21시)',
         w['plateau'] and w['plateau']['from'] == 19 and w['plateau']['to'] == 24
         and w['plateau']['len'] == 6 and abs(w['plateau']['mean'] - 75) < 0.01, w['plateau'])
    T.ok('E2 3점 낙차는 붙지 않는다 — 80·79 는 붙고 76(정점-4)은 끊긴다',
         w['drop3'] and w['drop3']['from'] == 19 and w['drop3']['to'] == 20, w['drop3'])
    T.ok('E3 한 시간만 높고 양옆이 3점 낮은 밤 — 그 한 시간만(58)',
         w['peak1'] and w['peak1']['from'] == 23 and w['peak1']['to'] == 23 and abs(w['peak1']['mean'] - 58) < 0.01,
         w['peak1'])
    T.ok('E4 밤새 같은 값 — flat(밤새 비슷합니다) 그대로', w['flat'] and w['flat']['flat'] is True, w['flat'])

    pg.evaluate("() => OneulBam.setViewDate('2026-12-31', '23:00')")
    pg.wait_for_timeout(1500)
    h = J(pg.evaluate(HERO))
    T.ok('E5 12/31 고정 예보 — 추천 줄 「가장 좋은 관측 시간 19시 – 00시 지수 75점 · 양호 · 구름 0%」',
         '19시 – 00시' in h['rec'] and '75점' in h['rec'] and '양호' in h['rec'] and '구름 0%' in h['rec']
         and '밤새' not in h['rec'], h['rec'])
    best = [x['abs'] for x in h['strip'] if x['best']]
    T.ok('E6 띠 강조 — 19~24시 6칸(25시 72 제외)', best == ['19', '20', '21', '22', '23', '24'], best)
    cols = [x['abs'] for x in h['cols'] if x['best']]
    T.ok('E7 막대 차트 강조도 같은 구간 — 19~24시', cols == ['19', '20', '21', '22', '23', '24'], cols)
    T.ok('E8 「오늘 밤 카드」도 같은 구간 — 19시~00시 · 6시간',
         h['card'] and h['card'].get('from') == '19시' and h['card'].get('to') == '00시'
         and h['card'].get('hours') == 6, h['card'])
    pg.evaluate("() => { const el=document.getElementById('cloudChart'); if(el) el.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(500)
    pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('show'); }")
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(SHOT / (TAG + 'm390_best_window.png')))
    T.ok('E9 가장 좋은 관측 시간 과정 콘솔 오류 0', not errs, errs[:3])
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
