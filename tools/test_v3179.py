#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.178 → v3.179 — 작은 글자 대비가 WCAG AA(4.5:1) 아래로 내려가던 다섯 자리

  12시 낮 정기 회차. 20개 화면 × 5기기는 겉이 깨끗해(가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0),
  **글자와 실제 배경 픽셀의 대비**를 화면 픽셀로 재어 모자란 자리를 찾았습니다.

    ① 🌙 「오늘」 달 위상 칸 — 날짜(3.85:1 · 레드라이트 4.04) · 달%(레드라이트 4.44)
       → 오늘 칸의 날짜·달%가 var(--accent) (9.74:1 · 5.26:1)
    ② 📘 학습관 활성 탭 설명 — 4.34:1 → var(--muted) 6.31:1 (레드라이트 5.18:1)
    ③ 📅 밤하늘 달력 — 레드라이트 양호(t3) 칸 3.58:1 · 최상(t4) 2.90:1, 일반 t4 3.90/4.13
       → t4 일반 #a8eadc · 레드라이트 t4 #ffd0b6 · t3 #f5b092 (6.6~7.0:1)
       · .skc-pct.is-none 의 opacity .9 가 4.88 → 4.27 로 낮추던 것 → opacity 1
    ④ 🔴 레드라이트 라이브 화각 값 #a94c37(3.68:1) → var(--faint)(5.53:1)
       · 데스크톱 레드라이트 「✕ 조작 닫기」 옛 #b05540(3.67:1) → var(--muted)(5.44:1)

  A 판·소스 계약   B 390 일반 — 픽셀 대비 실측   C 390 레드라이트   D 1280 데스크톱   E 전수

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3179.py
  실서버: python3 tools/test_v3179.py https://parallax-kr.vercel.app
"""
import io
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots') / ('v3179_remote' if REMOTE else 'v3179')
SHOT.mkdir(parents=True, exist_ok=True)
TAG = 'r_' if REMOTE else ''

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def _lum(rgb):
    def f(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2])


def _ratio(a, b):
    La, Lb = _lum(a), _lum(b)
    return (max(La, Lb) + 0.05) / (min(La, Lb) + 0.05)


def _rgb(c):
    m = re.findall(r'[\d.]+', c)
    return tuple(int(float(x)) for x in m[:3])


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


def measure(pg, sel, tag='p'):
    """sel 첫 보이는 요소의 글자색·실제 배경 픽셀(글자를 투명으로 하고 스크린샷)→ 대비."""
    info = J(pg.evaluate("""([sel, tag]) => {
      document.querySelectorAll('[data-v3179-probe]').forEach(e => e.removeAttribute('data-v3179-probe'));
      const els = [...document.querySelectorAll(sel)].filter(e => {
        if (e.closest('[hidden]')) return false;
        const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; });
      if (!els.length) return JSON.stringify({ missing: true });
      const e = els[0];
      const cs = getComputedStyle(e);
      const out = { color: cs.color, fs: cs.fontSize, op: cs.opacity, txt: (e.textContent || '').trim().slice(0, 24),
                    n: els.length };
      e.setAttribute('data-v3179-probe', tag);
      e.dataset._c = e.style.color; e.dataset._op = e.style.opacity;
      e.style.setProperty('color', 'transparent', 'important');
      e.style.setProperty('text-shadow', 'none', 'important');
      e.style.setProperty('opacity', '0', 'important');
      e.scrollIntoView({ block: 'center' });
      return JSON.stringify(out);
    }""", [sel, tag]))
    if info.get('missing'):
        return {'missing': True, 'ratio': 0}
    pg.wait_for_timeout(90)
    png = pg.locator('[data-v3179-probe="%s"]' % tag).first.screenshot()
    im = Image.open(io.BytesIO(png)).convert('RGB')
    cols = im.getcolors(maxcolors=1000000)
    cols.sort(key=lambda t: -t[0])
    bg = cols[0][1]
    pg.evaluate("""(tag) => { document.querySelectorAll('[data-v3179-probe="' + tag + '"]').forEach(e => {
        e.style.color = e.dataset._c || ''; e.style.opacity = e.dataset._op || '';
        e.style.removeProperty('text-shadow'); e.removeAttribute('data-v3179-probe'); }); }""", tag)
    fg = _rgb(info['color'])
    return {'ratio': round(_ratio(fg, bg), 2), 'fg': info['color'], 'bg': bg,
            'fs': info['fs'], 'op': info['op'], 'txt': info['txt'], 'n': info['n']}


# ────────────────────────────────────────────── A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    nd = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    _patch = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    _rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    T.ok('A1 app.js — 판 표기 v3.179 이상 (APP_PATCH ≥ 89)',
         (_rel > 39 or (_rel == 39 and _patch >= 89)) and 'v3.179' in app, {'rel': _rel, 'patch': _patch})
    _label = 'PARALLAX v%d.%d' % (_rel // 10, (_rel % 10) * 10 + _patch)
    T.ok('A2 네 판 모두 「%s」' % _label,
         all(_label in s for s in pages.values()) and _label in single,
         [p for p, s in pages.items() if _label not in s])
    # v3.184 — 뒤 회차가 날짜를 넘겨도 통과하도록 '연·월·일·번호' 로 비교합니다.
    _m = re.search(r"var VERSION = '(\d{4})-(\d\d)-(\d\d)\.(\d+)'", sw)
    T.ok('A3 sw.js 캐시 2026-12-17.3 이상',
         bool(_m) and tuple(int(x) for x in _m.groups()) >= (2026, 12, 17, 3),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))

    T.ok('A4 ① 오늘 달 위상 칸 — .ms-cell.is-today .ms-date/.ms-pct → var(--accent)',
         '.ms-cell.is-today .ms-date, .ms-cell.is-today .ms-pct { color: var(--accent); }' in css)
    T.ok('A5 ② 학습관 활성 탭 설명 — .learn-tab.is-active small → var(--muted)',
         '.learn-tab.is-active small { color: var(--muted); }' in css)
    T.ok('A6 ③ 달력 단계 칸 — 일반 t4 #a8eadc · 레드 t4 #ffd0b6 · 레드 t3 #f5b092',
         '.skc-day.t4 .skc-d, .skc-day.t4 .skc-pct, .skc-day.t4 .skc-pct.is-none { color: #a8eadc; }' in css
         and 'body.red .skc-day.t4 .skc-d, body.red .skc-day.t4 .skc-pct, body.red .skc-day.t4 .skc-pct.is-none { color: #ffd0b6; }' in css
         and 'body.red .skc-day.t3 .skc-d, body.red .skc-day.t3 .skc-pct, body.red .skc-day.t3 .skc-pct.is-none { color: #f5b092; }' in css)
    T.ok('A7 is-none opacity 1 (예전 .9 → 4.27:1)',
         '.skc-pct.is-none { font-size: .5rem; color: #9aa6bd; opacity: 1; }' in css)
    T.ok('A8 ④ 레드라이트 화각 값·닫기 버튼 — 옛 #a94c37 · #b05540 사용 없음',
         'body.red .live-fov-val, body.red .live-help { color: var(--faint); }' in css
         and 'body.red .lc-close { background: rgba(255, 106, 61, .08); color: var(--muted); }' in css
         and 'color: #a94c37' not in css and 'color: #b05540' not in css)
    T.ok('A9 단일 파일판에도 같은 규칙 — 오늘 칸 · 활성 탭 · 달력 t4/t3 · is-none · live-fov',
         '.ms-cell.is-today .ms-date, .ms-cell.is-today .ms-pct { color: var(--accent); }' in single
         and '.learn-tab.is-active small { color: var(--muted); }' in single
         and '.skc-day.t4 .skc-d, .skc-day.t4 .skc-pct, .skc-day.t4 .skc-pct.is-none { color: #a8eadc; }' in single
         and 'body.red .skc-day.t3 .skc-d, body.red .skc-day.t3 .skc-pct, body.red .skc-day.t3 .skc-pct.is-none { color: #f5b092; }' in single
         and '.skc-pct.is-none { font-size: .5rem; color: #9aa6bd; opacity: 1; }' in single
         and 'body.red .live-fov-val, body.red .live-help { color: var(--faint); }' in single
         and 'body.red .lc-close { background: rgba(255, 106, 61, .08); color: var(--muted); }' in single)
    T.ok('A10 일반 팔레트 그대로 — --faint #7c88a3 · --muted #9aa6c0 · 레드 --faint #c96b45',
         '--faint: #7c88a3;' in css and '--muted: #9aa6c0;' in css and '--faint: #c96b45;' in css)
    # v3.180 — 판 고정 해제: README·공지에 v3.179 회차 기록이 남아 있으면 통과
    T.ok('A11 README 에 v3.179 회차 기록이 있다',
         readme.lstrip().startswith('## ') and '## 2026-12-17 12시 낮 정기 점검' in readme and '「v3.179」' in readme,
         readme[:90])
    T.ok('A12 공지사항(data-notices)에 v3.179 항목이 있다', '"v": "3.179"' in nd,
         nd.split('items', 1)[1][:160])


# ────────────────────────────────────────────── B 390 일반
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1500)

    d1 = measure(pg, '.ms-cell.is-today .ms-date', 'b1')
    T.ok('B1 일반 · 오늘 달 위상 칸 날짜 — %.2f:1 ≥ 4.5 (%s)' % (d1['ratio'], d1.get('fg')),
         d1['ratio'] >= 4.5 and d1.get('fg') == 'rgb(255, 212, 121)', d1)
    d2 = measure(pg, '.ms-cell.is-today .ms-pct', 'b2')
    T.ok('B2 일반 · 오늘 달 위상 칸 달%% — %.2f:1 ≥ 4.5' % d2['ratio'], d2['ratio'] >= 4.5, d2)
    d3 = measure(pg, '.ms-cell:not(.is-today) .ms-date', 'b3')
    T.ok('B3 일반 · 다른 날짜 글자는 그대로 --faint (위계 유지)', d3.get('fg') == 'rgb(124, 136, 163)', d3)
    try:
        pg.query_selector('#moonStrip').screenshot(path=str(SHOT / (TAG + 'm390_moonstrip_today.png')))
    except Exception:
        pass

    pg.evaluate("location.hash = '#learn'")
    pg.wait_for_timeout(1300)
    d4 = measure(pg, '.learn-tab.is-active small', 'b4')
    T.ok('B4 일반 · 학습관 활성 탭 설명 — %.2f:1 ≥ 4.5 (%s)' % (d4['ratio'], d4.get('fg')),
         d4['ratio'] >= 4.5 and d4.get('fg') == 'rgb(154, 166, 192)', d4)
    d5 = measure(pg, '.learn-tab:not(.is-active) small', 'b5')
    T.ok('B5 일반 · 비활성 탭 설명은 그대로 --faint', d5.get('fg') == 'rgb(124, 136, 163)', d5)
    try:
        pg.query_selector('.learn-tabs').screenshot(path=str(SHOT / (TAG + 'm390_learn_tabs_active.png')))
    except Exception:
        pass

    pg.evaluate("location.hash = '#calendar'")
    pg.wait_for_timeout(1500)
    g1 = measure(pg, '.skc-day.t3 .skc-d', 'g1')
    g2 = measure(pg, '.skc-day.t3 .skc-pct:not(.is-none)', 'g2')
    T.ok('B6 일반 · 달력 t3 칸 날짜 %.2f:1 · 달%% %.2f:1 ≥ 4.5' % (g1['ratio'], g2['ratio']),
         g1['ratio'] >= 4.5 and g2['ratio'] >= 4.5, {'d': g1, 'pct': g2})
    g3 = measure(pg, '.skc-pct.is-none', 'g3')
    T.ok('B7 일반 · is-none (없음) opacity 그대로 1 · 대비 %.2f:1 ≥ 4.5' % g3['ratio'],
         g3['ratio'] >= 4.5 and g3.get('op') == '1', g3)

    # t4(최상) 칸은 이 달 서울에 없음 → 같은 크기 칸을 t4 로 바꿔 스타일 실측
    pg.evaluate("""() => { window.__orig = [];
      document.querySelectorAll('.skc-day.t3').forEach(c => { if (c.className.includes('is-out') || c.className.includes('is-today')) return;
        window.__orig.push([c, c.className]); c.className = 'skc-day t4'; }); }""")
    pg.wait_for_timeout(200)
    g4 = measure(pg, '.skc-day.t4 .skc-d', 'g4')
    g5 = measure(pg, '.skc-day.t4 .skc-pct:not(.is-none)', 'g5')
    T.ok('B8 일반 · 달력 t4(최상) 칸 날짜 %.2f:1 · 달%% %.2f:1 ≥ 4.5' % (g4['ratio'], g5['ratio']),
         g4['ratio'] >= 4.5 and g5['ratio'] >= 4.5 and g4.get('fg') == 'rgb(168, 234, 220)',
         {'d': g4, 'pct': g5})
    pg.evaluate("() => { (window.__orig || []).forEach(([c, cls]) => { c.className = cls; }); }")
    T.ok('B9 일반 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ────────────────────────────────────────────── C 390 레드라이트
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1200)
    pg.keyboard.press('r')
    pg.wait_for_timeout(500)
    T.ok('C0 레드라이트가 켜졌다', pg.evaluate("() => document.body.classList.contains('red')") is True)

    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1200)
    c1 = measure(pg, '.ms-cell.is-today .ms-date', 'c1')
    c2 = measure(pg, '.ms-cell.is-today .ms-pct', 'c2')
    T.ok('C1 레드 · 오늘 달 위상 칸 날짜 %.2f:1 · 달%% %.2f:1 ≥ 4.5 (%s)' % (c1['ratio'], c2['ratio'], c1.get('fg')),
         c1['ratio'] >= 4.5 and c2['ratio'] >= 4.5 and c1.get('fg') == 'rgb(255, 106, 61)', {'d': c1, 'pct': c2})

    pg.evaluate("location.hash = '#live'")
    pg.wait_for_timeout(1800)
    c3 = measure(pg, '.live-fov-val', 'c3')
    T.ok('C2 레드 · 라이브 화각 값 — %.2f:1 ≥ 4.5 (%s)' % (c3['ratio'], c3.get('fg')),
         c3['ratio'] >= 4.5 and c3.get('fg') == 'rgb(201, 107, 69)', c3)
    try:
        pg.query_selector('.live-ctrl, .live-zoom').screenshot(path=str(SHOT / (TAG + 'm390_live_red_fov.png')))
    except Exception:
        pass

    pg.evaluate("location.hash = '#learn'")
    pg.wait_for_timeout(1100)
    c4 = measure(pg, '.learn-tab.is-active small', 'c4')
    T.ok('C3 레드 · 학습관 활성 탭 설명 — %.2f:1 ≥ 4.5' % c4['ratio'], c4['ratio'] >= 4.5, c4)

    pg.evaluate("location.hash = '#calendar'")
    pg.wait_for_timeout(1500)
    r1 = measure(pg, '.skc-day.t3 .skc-d', 'r1')
    r2 = measure(pg, '.skc-day.t3 .skc-pct:not(.is-none)', 'r2')
    T.ok('C4 레드 · 달력 t3 칸 날짜 %.2f:1 · 달%% %.2f:1 ≥ 4.5' % (r1['ratio'], r2['ratio']),
         r1['ratio'] >= 4.5 and r2['ratio'] >= 4.5 and r1.get('fg') == 'rgb(245, 176, 146)', {'d': r1, 'pct': r2})
    r3 = measure(pg, '.skc-pct.is-none', 'r3')
    T.ok('C5 레드 · is-none (없음) %.2f:1 ≥ 4.5' % r3['ratio'], r3['ratio'] >= 4.5, r3)
    try:
        pg.query_selector('#skcGrid').screenshot(path=str(SHOT / (TAG + 'm390_calendar_red_t3.png')))
    except Exception:
        pass

    pg.evaluate("""() => { window.__orig = [];
      document.querySelectorAll('.skc-day.t3, .skc-day.t2').forEach(c => { if (c.className.includes('is-out') || c.className.includes('is-today')) return;
        window.__orig.push([c, c.className]); c.className = 'skc-day t4'; }); }""")
    pg.wait_for_timeout(200)
    r4 = measure(pg, '.skc-day.t4 .skc-d', 'r4')
    r5 = measure(pg, '.skc-day.t4 .skc-pct:not(.is-none)', 'r5')
    T.ok('C6 레드 · 달력 t4(최상) 칸 날짜 %.2f:1 · 달%% %.2f:1 ≥ 4.5' % (r4['ratio'], r5['ratio']),
         r4['ratio'] >= 4.5 and r5['ratio'] >= 4.5 and r4.get('fg') == 'rgb(255, 208, 182)', {'d': r4, 'pct': r5})
    pg.evaluate("() => { (window.__orig || []).forEach(([c, cls]) => { c.className = cls; }); }")
    T.ok('C7 레드 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ────────────────────────────────────────────── D 1280 데스크톱
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
    pg.wait_for_timeout(1800)
    if not pg.evaluate("() => document.body.classList.contains('red')"):
        pg.keyboard.press('r')
        pg.wait_for_timeout(500)
    pg.evaluate("location.hash = '#live'")
    pg.wait_for_timeout(1600)
    d1 = measure(pg, '.lc-close', 'd1')
    T.ok('D1 데스크톱 레드 · 「✕ 조작 닫기」 — %.2f:1 ≥ 4.5 (%s)' % (d1['ratio'], d1.get('fg')),
         d1['ratio'] >= 4.5 and d1.get('fg') == 'rgb(208, 115, 76)', d1)
    try:
        pg.query_selector('.live-quick, .live-panel, .live-ctrl').screenshot(path=str(SHOT / (TAG + 'd1280_live_red_close.png')))
    except Exception:
        pass
    pg.keyboard.press('r')
    pg.wait_for_timeout(500)
    d2 = measure(pg, '.lc-close', 'd2')
    T.ok('D2 데스크톱 일반 · 「✕ 조작 닫기」 — %.2f:1 ≥ 4.5' % d2['ratio'], d2['ratio'] >= 4.5, d2)
    T.ok('D3 데스크톱 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ────────────────────────────────────────────── E 전수
def part_e(br, base):
    fails = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                    "localStorage.setItem('bw.cookie.hidden.v1','1');"
                    "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                    "}catch(e){}")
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
    T.ok('E1 20화면 × 3기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not fails, fails[:2])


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
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n=== %d/%d 통과%s' % (good, len(T.RES), ' (실서버 %s)' % BASE if REMOTE else ''))
    for r in T.RES:
        if not r['ok']:
            print(' FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:400])
    return 0 if good == len(T.RES) else 1


if __name__ == '__main__':
    sys.exit(main())
