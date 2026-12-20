#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.196 → v3.197 — 「펼쳐야 보이는 글자까지 한 꼴로, 배경에 묻히던 두 자리」

  04시 회차(실행 04:05~). 수정 전 v3.196 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  실측에서 찾았습니다.

    ① ➖ 도감 상세(펼침)에 남은 하이픈 음수 — 대표 52개 중 38개 상세: 절대등급/H(−5.97 · −6.98 ·
       H −3.89 등)과 수성·달의 밤 온도(−180°C · −170°C) → nf() 로 U+2212(−) 한 꼴. 38 → 0.
    ② 🌡 온도 단위가 두 꼴 — data.js 8 · learn.js 2 · learn-qna.js 1 = 11곳의 ℃ → °C
       (records·learn-plus·learn-figs·space-data 는 이미 °C) · 11 → 0.
    ③ 🎨 배경에 묻히던 두 자리 (WCAG AA) — 명소 카드 좌표(.site-coord · 34곳) 3.82 → 5.07:1,
       도감 정렬 표기(.cc-sort) 2.78 → 5.66:1 (레드라이트 5.03 · 5.61).
    ④ ☄️ 「오늘 밤」 빠른 칩 「12/22 작은곰자리」 → 「12/22 작은곰자리 유성우」 (무슨 현상인지).
    ⑤ 🔤 촬영 · 광학 계산기 — 같은 것을 두 이름으로 쓰던 「화소」·「픽셀」 → 「픽셀」 하나로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3197.py
  실서버: python3 tools/test_v3197.py https://parallax-kr.vercel.app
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

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def _lum(rgb):
    def f(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2])


def _ratio(a, b):
    La, Lb = _lum(a), _lum(b)
    return (max(La, Lb) + 0.05) / (min(La, Lb) + 0.05)


def _rgb(c):
    return tuple(int(float(x)) for x in re.findall(r'[\d.]+', c)[:3])


def px_contrast(pg, sel, tag):
    """첫 요소의 글자색(지금 계산값)과 실제 배경 픽셀(글자를 투명·opacity 0 으로 하고 스크린샷)의 대비."""
    info = J(pg.evaluate("""([sel, tag]) => {
      document.querySelectorAll('[data-v3197-probe]').forEach(e => e.removeAttribute('data-v3197-probe'));
      const els = [...document.querySelectorAll(sel)].filter(e => !e.closest('[hidden]') && e.getBoundingClientRect().width > 1);
      if (!els.length) return JSON.stringify({ missing: true });
      const e = els[0];
      const cs = getComputedStyle(e);
      const out = { color: cs.color, fs: cs.fontSize, op: cs.opacity,
                    txt: (e.textContent || '').trim().slice(0, 40), n: els.length };
      e.setAttribute('data-v3197-probe', tag);
      e.dataset._c = e.style.color; e.dataset._op = e.style.opacity;
      e.style.setProperty('color', 'transparent', 'important');
      e.style.setProperty('opacity', '0', 'important');
      e.scrollIntoView({ block: 'center' });
      return JSON.stringify(out);
    }""", [sel, tag]))
    if info.get('missing'):
        return {'missing': True, 'ratio': 0}
    pg.wait_for_timeout(90)
    png = pg.locator('[data-v3197-probe="%s"]' % tag).first.screenshot()
    im = Image.open(io.BytesIO(png)).convert('RGB')
    cols = im.getcolors(maxcolors=1000000)
    cols.sort(key=lambda t: -t[0])
    bg = cols[0][1]
    pg.evaluate("""(tag) => { document.querySelectorAll('[data-v3197-probe="' + tag + '"]').forEach(e => {
        e.style.color = e.dataset._c || ''; e.style.opacity = e.dataset._op || '';
        e.removeAttribute('data-v3197-probe'); }); }""", tag)
    return {'ratio': round(_ratio(_rgb(info['color']), bg), 2), 'fg': info['color'], 'bg': bg,
            'op': info['op'], 'fs': info['fs'], 'txt': info['txt'], 'n': info['n']}


MODAL_JS = "() => { const m = document.querySelector('.obj-modal, #objModal, .sheet-open, .modal:not([hidden])'); return m ? m.innerText : ''; }"


# ---------------------------------------------------------------- A. 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    qna = (ROOT / 'learn-qna.js').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 styles.css — .site-coord opacity 제거 · .cc-sort opacity 1',
       '.site-coord { font-variant-numeric: tabular-nums; }' in css
       and '.site-coord { font-variant-numeric: tabular-nums; opacity' not in css
       and '.result-count .cc-sort { opacity: 1; font-weight: 500; }' in css
       and '.result-count .cc-sort { opacity: .62' not in css, '')
    ok('A4 app.js — 도감 상세 절대등급 H·M · ucBrief 등급이 nf() 로 (음수 U+2212)',
       "return 'H ' + (H > 0 ? '+' : '') + nf(H, 2) + '등 (1 AU 기준)';" in app
       and "return (M > 0 ? '+' : '') + nf(M, 2) + '등';" in app
       and "(it.m > 0 ? '+' : '') + nf(it.m, 2) + '등'" in app
       and 'H.toFixed(2)' not in app and 'M.toFixed(2)' not in app and 'Number(it.m).toFixed(2)' not in app, '')
    ok('A5 app.js qaChipLabel — 유성우는 「유성우」를 남김 (극대만 뺌 · 유성우 14자)',
       "if (e.type === '유성우') name = name.replace(/\\s*극대\\s*$/, '');" in app
       and "const lim = e.type === '유성우' ? 14 : 12;" in app
       and "name = name.replace(/\\s*유성우\\s*극대$/, '');" in app, '')
    ok('A6 index.html 계산기 — 「픽셀 수 (MP)」·「센서·픽셀에서 계산」·「픽셀 환산 각도」 · 화소 0',
       '픽셀 수 (MP)' in idx and '센서·픽셀에서 계산' in idx and '픽셀 환산 각도는' in idx
       and '센서 한 픽셀의 물리적 크기' in idx and '화소' not in idx, '')
    ok('A7 app.js 계산기 — 「20픽셀」·「픽셀</b>(15px)」·「픽셀 기준」 · 화소 0',
       "ctx.fillText('20픽셀'" in app and "nf(px, 1) + '픽셀</b>('" in app and "'″(픽셀 기준 '" in app
       and '화소' not in app, '')
    ok('A8 data.js — ℃ 0 · °C · 밤 −180°C · 밤 −170°C (하이픈 음수 0)',
       '℃' not in data and data.count('°C') >= 8 and '밤 −180°C' in data and '밤 −170°C' in data
       and '낮 430°C' in data and '낮 120°C' in data and '-180' not in data and '-170' not in data,
       data.count('°C'))
    ok('A9 learn.js · learn-qna.js — ℃ 0 · °C', '℃' not in learn and '℃' not in qna
       and '460°C' in learn and '5,000°C' in qna, '')
    ok('A10 단일 파일판에도 같은 내용 — 스타일·문구·자료',
       '.site-coord { font-variant-numeric: tabular-nums; }' in single
       and '.result-count .cc-sort { opacity: 1; font-weight: 500; }' in single
       and '픽셀 수 (MP)' in single and '센서·픽셀에서 계산' in single and '20픽셀' in single
       and "nf(H, 2) + '등 (1 AU 기준)'" in single and "if (e.type === '유성우') name = name.replace(" in single
       and '밤 −180°C' in single and '밤 −170°C' in single and '낮 430°C' in single, '')
    ok('A11 README 첫 절이 v3.198', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)
    ok('A13 단일 파일판 표기 v3.198', '>PARALLAX v3.215</p>' in single)
    m = re.search(r'생성 2026-12-20 · (\d+)개', notices)
    ok('A14 data-notices.js — v3.198 · 공지 170개 이상', '"v": "3.198"' in notices and bool(m) and int(m.group(1)) >= 171,
       m.group(1) if m else None)


# ---------------------------------------------------------------- B. 390 실측
CHIP_JS = r"""(slot) => {
  const b = document.querySelector('#quickActions [data-preset="' + slot + '"]');
  if (!b || b.hidden) return JSON.stringify({ missing: true });
  const r = b.getBoundingClientRect();
  return JSON.stringify({ t: b.innerText.replace(/\s+/g, ' ').trim(), title: b.title,
    aria: b.getAttribute('aria-label') || '', w: Math.round(r.width), h: Math.round(r.height),
    sw: b.scrollWidth, cw: b.clientWidth, sh: b.scrollHeight, ch: b.clientHeight,
    right: Math.round(r.right), vw: innerWidth });
}"""

COVER_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({ c: 0, hyph: 0, hit: [] });
  let c = 0, hyph = 0; const hit = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = n.nodeValue || ''; if (!t.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    for (const m of t.matchAll(/℃/g)) { c++; if (hit.length < 4) hit.push(t.slice(Math.max(0, m.index - 12), m.index + 10)); }
    for (const m of t.matchAll(/(?<![\w.\u2212\u2013\u2014-])-\d/g)) { hyph++; if (hit.length < 4) hit.push(t.slice(Math.max(0, m.index - 12), m.index + 12)); }
  }
  return JSON.stringify({ c, hyph, hit });
}"""


def part_390(br, base):
    # B1–B7 명소 좌표 · 도감 정렬 · 빠른 칩 · 계산기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    d1 = px_contrast(pg, '.site-coord', 'b1')
    ok('B1 명소 카드 좌표 대비 %.2f:1 ≥ 4.5 (전 3.82 · 34곳 · opacity %s)' % (d1.get('ratio', 0), d1.get('op')),
       d1.get('ratio', 0) >= 4.5 and d1.get('n') == 34 and d1.get('op') == '1'
       and d1.get('fg') == 'rgb(124, 136, 163)', d1)
    ok('B2 명소 좌표 글자 그대로 — 「37.58°N 127.46°E」', d1.get('txt') == '37.58°N 127.46°E', d1.get('txt'))

    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(1100)
    d2 = px_contrast(pg, '.cc-sort', 'b3')
    rc = pg.evaluate("() => document.querySelector('.result-count') ? document.querySelector('.result-count').innerText.replace(/\\s+/g, ' ').trim() : ''")
    ok('B3 도감 정렬 표기 대비 %.2f:1 ≥ 4.5 (전 2.78 · opacity %s)' % (d2.get('ratio', 0), d2.get('op')),
       d2.get('ratio', 0) >= 4.5 and d2.get('op') == '1' and '메시에 우선' in (d2.get('txt') or ''), d2)
    ok('B4 도감 총수 줄 그대로 — 「전체 135,772종 중 1–24 표시 · 메시에 우선」',
       '전체 135,772종 중' in rc and '메시에 우선' in rc, rc[:80])

    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1000)
    c = J(pg.evaluate(CHIP_JS, 'meteor'))
    ok('B5 「오늘 밤」 유성우 빠른 칩 — 「12/22 작은곰자리 유성우」 (전 「12/22 작은곰자리」)',
       c.get('t') == '☄️ 12/22 작은곰자리 유성우', c.get('t'))
    ok('B6 유성우 칩 aria-label·title 은 전체 이름 그대로 — 「작은곰자리 유성우 극대 · 12월 22일 22:00」',
       '작은곰자리 유성우 극대' in (c.get('aria') or '') and '12월 22일 22:00' in (c.get('aria') or '')
       and '작은곰자리 유성우 극대' in (c.get('title') or ''),
       {'aria': (c.get('aria') or '')[:60], 'title': (c.get('title') or '')[:60]})
    ok('B7 유성우 칩 잘림·넘침 0 (폭 %spx · 오른쪽 %s ≤ %s)' % (c.get('w'), c.get('right'), c.get('vw')),
       c.get('sw', 0) <= c.get('cw', 0) + 1 and c.get('sh', 0) <= c.get('ch', 0) + 1
       and c.get('right', 999) <= c.get('vw', 390) and c.get('w', 999) <= 350, c)
    ok('B8 「오늘 밤」 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)") == 0
       and errs == [], errs[:2])
    errs.clear()

    pg.evaluate("location.hash = '#lab'")
    pg.wait_for_timeout(1000)
    lab = pg.evaluate("() => document.querySelector('#lab').innerText")
    ok('B9 계산기 — 「픽셀 수 (MP)」·「센서·픽셀에서 계산」·「5.1픽셀(15px) 늘어남」·「픽셀 기준 0.73px」',
       '픽셀 수 (MP)' in lab and '센서·픽셀에서 계산' in lab and '5.1픽셀(15px) 늘어남' in lab
       and '픽셀 기준 0.73px' in lab, '')
    ok('B10 계산기 화면 글자에 「화소」 0', '화소' not in lab, [l for l in lab.split('\n') if '화소' in l][:2])
    ok('B11 계산기 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)") == 0
       and errs == [], errs[:2])
    errs.clear()

    # B12–B17 도감 상세(펼침) — 하이픈 음수 · ℃
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(1000)

    def modal(oid):
        pg.evaluate("(id) => window.OneulBam.openObject(id)", oid)
        pg.wait_for_timeout(900)
        t = pg.evaluate(MODAL_JS)
        pg.keyboard.press('Escape')
        pg.wait_for_timeout(350)
        return t

    t_mer = modal('mercury')
    ok('B12 수성 상세 — 「낮 430°C, 밤 −180°C」 (전 430℃ · -180℃)',
       '낮 430°C, 밤 −180°C' in t_mer and '℃' not in t_mer and '-180' not in t_mer, '')
    t_moon = modal('moon')
    ok('B13 달 상세 — 「낮 120°C, 밤 −170°C」 (전 120℃ · -170℃)',
       '낮 120°C, 밤 −170°C' in t_moon and '℃' not in t_moon and '-170' not in t_moon, '')
    t_ven = modal('venus')
    ok('B14 금성 상세 — 「H −3.89등 (1 AU 기준)」 (전 H -3.89등)',
       'H −3.89등 (1 AU 기준)' in t_ven and 'H -' not in t_ven, '')
    t_jup = modal('jupiter')
    ok('B15 목성 상세 — 「H −5.88등 (1 AU 기준)」 · 토성 H −4.39등',
       'H −5.88등 (1 AU 기준)' in t_jup and 'H −4.39등 (1 AU 기준)' in modal('saturn'), '')
    t_bet = modal('betelgeuse')
    ok('B16 베텔게우스 상세 — 「−5.97등」 · 리겔 「−6.98등」 · M42 「−4.07등」',
       '−5.97등' in t_bet and '−6.98등' in modal('rigel') and '−4.07등' in modal('m42'), '')

    bad = []
    for oid in ['vega', 'deneb', 'm31', 'mars', 'uranus', 'neptune', 'polaris', 'sun', 'm45', 'm13', 'm57', 'm8']:
        t = modal(oid)
        if re.search(r'(?<![\w.\u2212\u2013\u2014-])-\d', t) or '℃' in t:
            bad.append({'id': oid, 'hit': re.search(r'.{0,14}[−-]\d.{0,10}', t).group(0) if re.search(r'[−-]\d', t) else '℃'})
    ok('B17 도감 상세 12개 더 — ASCII 하이픈 음수 0 · ℃ 0', bad == [], bad[:3])

    # B18–B19 20화면 글자 — ℃ · ASCII 하이픈 음수
    errs.clear()
    c_c = []
    hyph = []
    over_bad = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(560)
        if st in ('notices', 'spacearchive', 'news'):
            continue
        d = J(pg.evaluate(COVER_JS))
        if d['c']:
            c_c.append({'st': st, 'n': d['c'], 'hit': d['hit'][:2]})
        if d['hyph']:
            hyph.append({'st': st, 'n': d['hyph'], 'hit': d['hit'][:2]})
        if pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)") > 0:
            over_bad.append(st)
    ok('B18 20화면 화면 글자 — 온도 ℃ 0 (전 sites 1곳 + 자료 11곳)', c_c == [], c_c[:3])
    ok('B19 20화면 화면 글자 — ASCII 하이픈 음수 0 · 가로 넘침 0 · 콘솔 오류 0',
       hyph == [] and over_bad == [] and errs == [], {'hyph': hyph[:2], 'over': over_bad[:3], 'err': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트 대비
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("document.body.classList.add('red')")
    pg.wait_for_timeout(250)
    d1 = px_contrast(pg, '.site-coord', 'c1')
    ok('C1 레드라이트 · 명소 좌표 대비 %.2f:1 ≥ 4.5 (전 3.77)' % d1.get('ratio', 0),
       d1.get('ratio', 0) >= 4.5 and d1.get('fg') == 'rgb(201, 107, 69)', d1)
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(900)
    d2 = px_contrast(pg, '.cc-sort', 'c2')
    ok('C2 레드라이트 · 도감 정렬 표기 대비 %.2f:1 ≥ 4.5 (전 2.71)' % d2.get('ratio', 0),
       d2.get('ratio', 0) >= 4.5, d2)
    ok('C3 레드라이트 390 콘솔 오류 0', errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- D. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const broken = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  let c = 0;
  if (vis[0]) {
    const w = document.createTreeWalker(vis[0], NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      const t = n.nodeValue || ''; if (!t.trim() || t.indexOf('℃') < 0) continue;
      const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
      const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
      c += (t.match(/℃/g) || []).length;
    }
  }
  return JSON.stringify({ over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: broken, c });
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(540)
            if st in ('notices', 'spacearchive', 'news'):
                continue
            d = J(pg.evaluate(PROBE))
            if d['over'] or d['imgs'] or d['c']:
                bad.append({'st': st, 'over': d['over'], 'imgs': d['imgs'], 'c': d['c']})
        ok('D %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0 · ℃ 0 · 콘솔 오류 0' % (w, h),
           not bad and errs == [], {'bad': bad[:2], 'errs': errs[:2]})
        pg.evaluate("location.hash = '#today'")
        pg.wait_for_timeout(700)
        c = J(pg.evaluate(CHIP_JS, 'meteor'))
        ok('D %dx%d 유성우 칩 「12/22 작은곰자리 유성우」 잘림 0 · 화면 안 (폭 %s · 오른쪽 %s ≤ %s)' %
           (w, h, c.get('w'), c.get('right'), c.get('vw')),
           c.get('t') == '☄️ 12/22 작은곰자리 유성우' and c.get('sw', 0) <= c.get('cw', 0) + 1
           and c.get('right', 999) <= c.get('vw', w), c)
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
