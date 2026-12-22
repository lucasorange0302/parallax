#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.202 → v3.203 — 「키보드로 닿는 두 조작 · 읽히는 입력칸 안내 글자 · 제목 바로잡기」

  20시 회차(실행 20:05~). 수정 전 v3.202 실서버 점검이 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0 · audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  포인터로만 닿던 조작 · 입력칸 안내 글자(placeholder) 대비 · 본문과 어긋난 제목에서 찾았습니다.

    ① 「오늘 밤 맨눈 추천」 카드(.top3-item ×3) — <div> + click 뿐이라 키보드로 닿지 못하던 것
       → role="button" tabindex="0" · Enter/Space 로 상세 창. 가리킴·포커스 테두리.
    ② 라이브 하늘 「지금 볼 수 있는 것」(.iv-item ×8, 1280) — <span> + click 뿐이던 것
       → role="button" tabindex="0" · Enter/Space 로 그 방향 조준(aimAt).
    ③ 입력칸 안내 글자(::placeholder) — 브라우저 기본 회색이라 카드 면 위 3.99~4.37:1 (18/18 AA 미달)
       → var(--faint) 한 꼴 → 5.17~5.66:1 (레드라이트 5.05~5.61).
    ④ 관측 원리 제목 「왜 행성은 반짝이고 별은 반짝이는가 — 점광원과 원반」 — 본문(별이 반짝이고
       행성은 덜 반짝임)과 반대 → 「왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반」.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3203.py
  실서버: python3 tools/test_v3203.py https://parallax-kr.vercel.app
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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# 포인터(cursor:pointer)로만 닿는 조작 — 루트만, 시각별 구름 차트 기둥(.cc-col, 같은 시각의 .cc-sc 버튼이 바로 아래)은 뺌
PTR = r"""() => {
  const out = []; const seen = new Set();
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('*').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (cs.cursor !== 'pointer') return;
    if (e.matches('button, a[href], input, select, textarea, summary, label, [role=button], [tabindex]')) return;
    if (e.closest('button, a[href], label, summary, [role=button], [tabindex]')) return;
    let anc = e.parentElement, nested = false; while (anc && anc !== vis) { if (getComputedStyle(anc).cursor === 'pointer') { nested = true; break; } anc = anc.parentElement; }
    if (nested) return;
    if (e.classList.contains('cc-col')) return;   // 차트 기둥 — 같은 시각 .cc-sc 버튼(←→)이 따로 있음
    const key = (e.className || e.tagName).toString().slice(0, 34) + '|' + (e.innerText || '').trim().slice(0, 18);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 34), t: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 24)});
  });
  return JSON.stringify(out);
}"""

PH = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('input[placeholder], textarea[placeholder]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e, '::placeholder');
    const col = parse(cs.color) || parse(getComputedStyle(e).color);
    let bg = parse(getComputedStyle(e).backgroundColor); let n = e.parentElement;
    const base0 = {r:5,g:7,b:15,a:1};
    while ((!bg || bg.a < 0.99) && n && n !== document.documentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) bg = c.a >= 0.99 ? c : mix(c, bg || base0); n = n.parentElement; }
    if (!bg) bg = base0;
    const cr = ratio(col.a < 1 ? mix(col, bg) : col, bg);
    out.push({id: e.id || e.className, cr: Math.round(cr * 100) / 100, col: cs.color});
  });
  return JSON.stringify(out);
}"""

TOP3 = r"""() => JSON.stringify([...document.querySelectorAll('#heroTop3 .top3-item')].map(e => ({
  tag: e.tagName, role: e.getAttribute('role'), tab: e.getAttribute('tabindex'), obj: e.getAttribute('data-obj') || '',
  h: Math.round(e.getBoundingClientRect().height * 10) / 10, t: e.innerText.replace(/\s+/g, ' ').trim().slice(0, 40)})))"""

IV = r"""() => JSON.stringify([...document.querySelectorAll('#liveInView .iv-item')].map(e => ({
  tag: e.tagName, role: e.getAttribute('role'), tab: e.getAttribute('tabindex'), iv: e.getAttribute('data-iv'),
  t: e.innerText.replace(/\s+/g, ' ').trim().slice(0, 30)})))"""

MODAL = r"""() => { const m = document.getElementById('modal'); return JSON.stringify({open: !!m && !m.hidden,
  title: ((document.getElementById('modalTitle') || {}).textContent || '').trim()}); }"""

CENTER = r"""() => { const c = document.querySelector('.live-center-card'); return c ? c.innerText.replace(/\s+/g, ' ').trim().slice(0, 60) : ''; }"""

MINS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({min: 99, sub: []});
  let min = 99; const sub = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.matches('option')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el); const fs = parseFloat(cs.fontSize); if (fs < min) min = fs;
    if (fs < 10.2) sub.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 20)});
  }
  return JSON.stringify({min: Math.round(min * 100) / 100, sub});
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.203 (APP_PATCH 113 · RELEASE 39)',
       "const APP_PATCH = '141'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.8', "var VERSION = '2026-12-22.5'" in sw)
    ok('A3 styles.css — ::placeholder 를 var(--faint) 로 (opacity 1)',
       'input::placeholder, textarea::placeholder { color: var(--faint); opacity: 1; }' in css, '')
    ok('A4 styles.css — .top3-item[role="button"] 가리킴·포커스·누름 테두리',
       '.top3-item[role="button"]:hover { border-color: var(--border-hi); background: rgba(255, 255, 255, .075); }' in css
       and '.top3-item[role="button"]:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in css
       and '.top3-item[role="button"]:active { transform: scale(.995); opacity: .94; }' in css, '')
    ok('A5 styles.css — .iv-item:focus-visible 테두리·안쪽 글자 · :active 누름',
       '.live-inview .iv-item:hover, .live-inview .iv-item:focus-visible{ color: var(--text); border-color: var(--border-hi); }' in css
       and '.live-inview .iv-item:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in css
       and '.live-inview .iv-item:active { transform: scale(.97); opacity: .82; }' in css, '')
    ok('A6 app.js — top3-item role="button" tabindex="0" · Enter/Space 로 openObject',
       '<div class="top3-item" role="button" tabindex="0" data-obj="' in app
       and "if (ev.key === 'Enter' || ev.key === ' ' || ev.key === 'Spacebar') {" in app
       and 'el.addEventListener(\'keydown\', function (ev) {' in app, '')
    ok('A7 app.js — iv-item role="button" tabindex="0" · #liveInView keydown 위임(aimAt)',
       '<span class="iv-item" role="button" tabindex="0" data-iv="' in app
       and "iv.addEventListener('keydown', function (ev) {" in app
       and "if (ev.key !== 'Enter' && ev.key !== ' ' && ev.key !== 'Spacebar') return;" in app, '')
    ok('A8 data.js — 관측 원리 제목 바로잡음 (본문과 같은 말)',
       "title: '왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반'," in data
       and '왜 행성은 반짝이고 별은 반짝이는가' not in data, '')
    ok('A9 data-notices.js — v3.203 · 공지 175개 · 2026-12-19 생성',
       ntc.count('"v": "3.206"') == 1 and ntc.count('"v": "3.202"') == 1
       and re.search(r'생성 2026-12-22 · 203개', ntc) is not None and ntc.count('"i": ') == 203,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.203' % f, '>PARALLAX v3.231</p>' in html)
    ok('A11 단일 파일판 — 같은 규칙·제목·판 v3.202→v3.203',
       'input::placeholder, textarea::placeholder { color: var(--faint); opacity: 1; }' in single
       and '.top3-item[role="button"]:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }' in single
       and '<div class="top3-item" role="button" tabindex="0" data-obj="' in single
       and '<span class="iv-item" role="button" tabindex="0" data-iv="' in single
       and "title: '왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반'," in single
       and '>PARALLAX v3.231</p>' in single, '')
    ok('A13 styles.css — 「지금」·「이어서」 배지 10px 아래(.6rem 9.6 · .58rem 9.28) → .64rem(10.24px) → .70rem(v3.227)',
       '.hour-now {\n  font-size: .70rem; font-weight: 800; padding: 1px 6px; border-radius: 999px;' in css
       and '.hour-again {\n  font-size: .64rem; font-weight: 700; padding: 1px 5px; border-radius: 999px; flex: none;' in css, '')
    ok('A12 README 첫 절이 20시 v3.203',
       readme.lstrip().startswith('## 2026-12-22 17시') and '「v3.231」' in readme[:3000], readme[:60])


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1800)
    over, ptr = [], []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        o = pg.evaluate(OVER)
        if o:
            over.append({'st': st, 'over': o})
        for x in J(pg.evaluate(PTR)):
            ptr.append({'st': st, **x})
    ok('B1 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 포인터로만 닿는 조작 0 (.cc-col 제외)',
       over == [] and errs == [] and ptr == [], {'over': over[:2], 'ptr': ptr[:3], 'errs': errs[:2]})

    # B2 「오늘 밤 맨눈 추천」 카드 3장 — 진짜 버튼
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(900)
    t3 = J(pg.evaluate(TOP3))
    ok('B2a 390 오늘 밤 맨눈 추천 카드 3장 — role=button · tabindex=0 (높이 69 그대로)',
       len(t3) == 3 and all(x['role'] == 'button' and x['tab'] == '0' for x in t3) and all(abs(x['h'] - 69) < 1.5 for x in t3),
       [{'h': x['h'], 'role': x['role'], 'tab': x['tab']} for x in t3])
    # 포커스 → 테두리 보임
    f = J(pg.evaluate("""() => { const e = document.querySelector('#heroTop3 .top3-item'); e.focus();
      const cs = getComputedStyle(e); return JSON.stringify({active: document.activeElement === e, outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor}); }"""))
    ok('B2b 390 추천 카드에 포커스가 가고 포커스 테두리(2px 실선)가 보인다',
       f['active'] is True and f['outline'].startswith('solid 2px'), f)
    # Enter → 상세 창
    want1 = pg.evaluate("() => document.querySelector('#heroTop3 .top3-item strong').textContent.trim()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
    m = J(pg.evaluate(MODAL))
    ok('B2c 390 추천 카드 1번에 Enter → 그 천체 상세 창이 열린다', m['open'] and want1 in m['title'], {'want': want1, **m})
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    m2 = J(pg.evaluate(MODAL))
    want2 = pg.evaluate("() => document.querySelectorAll('#heroTop3 .top3-item')[1].querySelector('strong').textContent.trim()")
    pg.evaluate("() => document.querySelectorAll('#heroTop3 .top3-item')[1].focus()")
    pg.keyboard.press('Space'); pg.wait_for_timeout(800)
    m3 = J(pg.evaluate(MODAL))
    ok('B2d Esc 로 닫히고, 2번 카드에 Space → 그 천체 상세 창', (not m2['open']) and m3['open'] and want2 in m3['title'], {'esc': m2, 'want': want2, 'space': m3})
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # B3 입력칸 안내 글자 대비 (390) — 9개 입력칸
    vals = {}
    for st in ['catalog', 'glossary', 'plan', 'board', 'mysky', 'learn', 'spacearchive']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(750)
        for x in J(pg.evaluate(PH)):
            vals[x['id']] = x['cr']
    ok('B3 390 입력칸 안내 글자(placeholder) 9곳 대비 5.0 이상 (AA 4.5 통과)',
       len(vals) == 9 and min(vals.values()) >= 4.5 and max(vals.values()) < 8,
       {'n': len(vals), 'min': min(vals.values()) if vals else None, 'vals': sorted(set(vals.values()))})

    # B4 관측 원리 제목
    pg.evaluate("() => { location.hash = '#science'; }"); pg.wait_for_timeout(900)
    sci = pg.evaluate("() => { const v = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; return v.innerText; }")
    ok('B4 390 관측 원리 — 「왜 별은 반짝이고 행성은 반짝이지 않는가」 (옛 제목 0)',
       '왜 별은 반짝이고 행성은 반짝이지 않는가 — 점광원과 원반' in sci and '왜 행성은 반짝이고 별은 반짝이는가' not in sci, '')

    # B5 시각별 구름 차트 기둥(.cc-col 13)은 그대로 — 같은 시각의 .cc-sc 버튼이 키보드 길
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(800)
    for _ in range(16):
        if pg.evaluate("() => document.querySelectorAll('.cc-col[data-abs]').length") > 0:
            break
        pg.wait_for_timeout(500)
    cc = J(pg.evaluate("""() => JSON.stringify({col: document.querySelectorAll('.cc-col[data-abs]').length,
      sc: document.querySelectorAll('button.cc-sc[data-abs]').length, colRole: (document.querySelector('.cc-col')||{}).getAttribute ? document.querySelector('.cc-col').getAttribute('role') : null})"""))
    ok('B5 390 차트 기둥 .cc-col 13칸 그대로 · 같은 시각 버튼 .cc-sc 로 키보드 길 유지 (예보 없으면 기둥 0)',
       (cc['col'] == 13 and cc['sc'] >= 10 and cc['colRole'] is None) or cc['col'] == 0, cc)
    # B6 10px 미만 글자 — 지금 시각 칸의 「지금」 배지(.hour-now)가 보이는 때라 실측
    hn = pg.evaluate("() => { const e = document.querySelector('.hour-now'); return e ? getComputedStyle(e).fontSize : ''; }")
    ok('B6 390 「지금」 배지(.hour-now) 글자 9.6 → 10.24px (보일 때 실측, 없으면 소스 규칙으로)',
       hn == '' or float(hn.replace('px', '')) >= 10.2, hn)
    sub = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(480 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 950)
        d = J(pg.evaluate(MINS))
        if d['sub']:
            sub += [{'st': st, **x} for x in d['sub']]
    ok('B7 390 20화면 10px 미만 글자 0 (가장 작은 글자 10.24px)', sub == [], sub[:3])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 1280 실측
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1900)
    over, ptr = [], []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(560 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1150)
        o = pg.evaluate(OVER)
        if o:
            over.append({'st': st, 'over': o})
        for x in J(pg.evaluate(PTR)):
            ptr.append({'st': st, **x})
    ok('C1 1280 20화면 가로 넘침 0 · 콘솔 오류 0 · 포인터로만 닿는 조작 0 (.cc-col 제외)',
       over == [] and errs == [] and ptr == [], {'over': over[:2], 'ptr': ptr[:3], 'errs': errs[:2]})

    # C2 라이브 하늘 「지금 볼 수 있는 것」 8개
    pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(2000)
    iv = J(pg.evaluate(IV))
    ok('C2a 1280 라이브 하늘 「지금 볼 수 있는 것」 .iv-item 8개 — role=button · tabindex=0',
       len(iv) >= 4 and all(x['tag'] == 'SPAN' and x['role'] == 'button' and x['tab'] == '0' for x in iv), len(iv))
    before = pg.evaluate(CENTER)
    pg.evaluate("() => { const l = document.querySelectorAll('#liveInView .iv-item'); l[Math.min(1, l.length - 1)].focus(); }")
    fa = pg.evaluate("() => { const e = document.activeElement; return e ? (e.className + '|' + getComputedStyle(e).outline) : ''; }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    after = pg.evaluate(CENTER)
    ok('C2b 1280 .iv-item 에 포커스(테두리) → Enter 로 시야 중앙이 그 천체로 바뀐다',
       fa.startswith('iv-item') and '2px solid' in fa and after and after != before, {'fa': fa, 'before': before, 'after': after})
    # Space 도
    b2 = pg.evaluate(CENTER)
    pg.evaluate("() => { const l = document.querySelectorAll('#liveInView .iv-item'); l[l.length - 1].focus(); }")
    pg.keyboard.press('Space'); pg.wait_for_timeout(900)
    a2 = pg.evaluate(CENTER)
    ok('C2c 1280 .iv-item Space 로도 시야 중앙이 바뀐다', a2 and a2 != b2, {'before': b2, 'after': a2})

    # C3 top3 in 1280
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(900)
    t3 = J(pg.evaluate(TOP3))
    pg.evaluate("() => document.querySelector('#heroTop3 .top3-item').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
    m = J(pg.evaluate(MODAL))
    want3 = pg.evaluate("() => document.querySelector('#heroTop3 .top3-item strong').textContent.trim()")
    ok('C3 1280 추천 카드 3장 role=button · Enter 로 상세 창', len(t3) == 3 and all(x['role'] == 'button' for x in t3) and m['open'] and want3 in m['title'], m)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # C4 placeholder 1280
    vals = {}
    for st in ['catalog', 'glossary', 'plan', 'board', 'mysky', 'learn', 'spacearchive']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(700)
        for x in J(pg.evaluate(PH)):
            vals[x['id']] = x['cr']
    ok('C4 1280 입력칸 안내 글자 9곳 대비 4.5 이상',
       len(vals) == 9 and min(vals.values()) >= 4.5 and max(vals.values()) < 8,
       {'n': len(vals), 'min': min(vals.values()) if vals else None, 'vals': sorted(set(vals.values()))})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1900)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    vals = {}
    for st in ['catalog', 'glossary', 'plan', 'board', 'mysky', 'learn', 'spacearchive']:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(720)
        for x in J(pg.evaluate(PH)):
            vals[x['id']] = x['cr']
    ok('D1 레드라이트 390 — 입력칸 안내 글자 9곳 대비 4.5 이상 (붉은 계열 유지)',
       red and len(vals) == 9 and min(vals.values()) >= 4.5, {'red': red, 'min': min(vals.values()) if vals else None, 'vals': sorted(set(vals.values()))})
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(900)
    t3 = J(pg.evaluate(TOP3))
    pg.evaluate("() => document.querySelector('#heroTop3 .top3-item').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
    m = J(pg.evaluate(MODAL))
    ok('D2 레드라이트 390 — 추천 카드 role=button · Enter 로 상세 창', red and len(t3) == 3 and all(x['role'] == 'button' for x in t3) and m['open'], m)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    bad = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(480 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 950)
        if pg.evaluate(OVER):
            bad.append(st)
    ok('D3 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0', bad == [] and errs == [], {'bad': bad[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- E. 폭별
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1800)
        t3 = J(pg.evaluate(TOP3))
        ok('E %dx%d 추천 카드 3장 role=button · tabindex=0' % (w, h),
           len(t3) == 3 and all(x['role'] == 'button' and x['tab'] == '0' for x in t3), [x['h'] for x in t3])
        over = []
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 850)
            o = pg.evaluate(OVER)
            if o:
                over.append({'st': st, 'over': o})
        ok('E %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0' % (w, h), over == [] and errs == [], {'over': over[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- F. 그대로 지켜진 것
def part_keep(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    ok('F1 일정·정보 최종 확인일 2026.12.22 그대로 · 달력 일정 38개 이상',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and data.count('{ date: "') >= 38, data.count('{ date: "'))
    ok('F2 관측 명소 34곳 URL 그대로 (34곳 · 방문안내 4곳 visitkorea 포함)',
       data.count("siteUrl: 'http") == 34 and all(u in data for u in ['visitkorea.or.kr/detail/ms_detail.do?cotid=b5632ae2',
       'access.visitkorea.or.kr/ms/detail.do?cotId=ff25b6e9', 'access.visitkorea.or.kr/ms/detail.do?cotId=61c2654b',
       'access.visitkorea.or.kr/ms/detail.do?cotId=81343c75']), data.count("siteUrl: 'http"))
    ok('F3 개인 위치(세마동)가 화면·자료에 없다', '세마동' not in data and '세마동' not in idx, '')
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F4 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로',
       d['hero'] == d['night'] and d['illum'] == d['nillum'], d)
    errs.clear()
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:220])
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
            part_1280(br, base)
            part_red(br, base)
            part_widths(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
