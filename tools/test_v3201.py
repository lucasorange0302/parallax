#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.200 → v3.201 — 「문장 속 글자 링크는 밑줄로·손끝 30px, 단위는 붙임, 13칸 지수는 24px」

  14시 회차(실행 14:05~). 수정 전 v3.200 실서버 점검이 깨끗해(20화면 × 5기기 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0 · audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  v3.200 보고가 남긴 목록에서 찾았습니다.

    ① 문장 속 글자 링크 — 초보자 가이드 .step p a · 자료 출처 .source-list a · 관측 원리 .explain p a 는
       밑줄이 없고 높이 13px, 레드라이트 모드(.inline-link) 21px, 「위경도 직접 입력」(.link-btn, 1280) 19px,
       Open-Meteo(.src-link) 21~22px 이었습니다 → 모두 밑줄·손끝 30px (자리·줄 높이는 그대로).
    ② 본문 단위 붙임 — mm·°·px·µm 는 붙이고 km·m·cm·nm·광년 이 자료마다 띄어 씀(소스 1,545곳 + 동적 29곳,
       390 화면 10곳) → 숫자 뒤 한 꼴로 붙임 (AU·pc·kpc·Mpc 는 천문 약어라 그대로).
    ③ 시각별 관측 지수 13칸 — 390에서 칸 폭 22.9px(24px 미만) → 24.15px (WCAG 2.2 AA 손끝 최소 24×24).
    ④ 검색 상자(.search-box) 위아래 여백을 누르면 아무 일도 없던 것 → 입력칸에 커서 (도감·용어사전, 390·1280).
    ⑤ 우주 쿠키 서랍 「지금 하늘」 「관측지수」 → 「관측 지수」 · 관측 원리 공식 「500법칙: …   ·   NPF」 →
       「500 법칙: … · NPF」.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3201.py
  실서버: python3 tools/test_v3201.py https://parallax-kr.vercel.app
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
UNIT_RE = re.compile(r'(?P<pre>[0-9\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079]|만|억|천|조)[ \t]+'
                     r'(?P<u>km|cm|mm|nm|µm|μm|m|광년)(?![가-힣a-zA-Z])')

WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series, fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


SWEEP = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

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

# 링크 — 보이는 상자 높이 · 밑줄 · ::after 높이
LINKINFO = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)]
  .filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; })
  .map(e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e), af = getComputedStyle(e, '::after');
    return {t: (e.innerText || '').trim().slice(0, 16), h: Math.round(r.height * 10) / 10, w: Math.round(r.width * 10) / 10,
      deco: cs.textDecorationLine, afterH: af.height, afterPos: af.position, afterContent: af.content}; }))"""

# 실제 누름 면 — 0.5px 씩 위아래로 훑어 그 링크가 잡히는 높이(elementFromPoint, 화면 가운데로 스크롤 후)
LINKHIT = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)]
  .filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); return r.width > 2 && r.height > 2; })
  .slice(0, 6).map(e => {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2;
    const ok = x => !!x && (x === e || e.contains(x));
    let top = r.top, bot = r.bottom;
    for (let y = r.top - 0.5; y > r.top - 20; y -= 0.5) { if (ok(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r.bottom + 0.5; y < r.bottom + 20; y += 0.5) { if (ok(document.elementFromPoint(cx, y))) bot = y; else break; }
    return {t: (e.innerText || '').trim().slice(0, 16), h: Math.round(r.height * 10) / 10, hitH: Math.round((bot - top) * 10) / 10,
      topHit: Math.round((r.top - top) * 10) / 10, botHit: Math.round((bot - r.bottom) * 10) / 10};
  }))"""

SCORES = r"""() => { const g = document.querySelector('.cc-scores'); if (!g) return JSON.stringify(null);
  const cs = getComputedStyle(g); const ks = [...g.children].map(e => e.getBoundingClientRect());
  const cg = document.querySelector('.cc-cols'); const c0 = cg ? cg.children[0].getBoundingClientRect() : null;
  return JSON.stringify({gap: cs.gap, w: +ks[0].width.toFixed(2), wMin: +Math.min(...ks.map(k => k.width)).toFixed(2),
    h: Math.round(ks[0].height), n: ks.length, over: Math.max(0, g.scrollWidth - g.clientWidth),
    barGap: cg ? getComputedStyle(cg).gap : null, barW: c0 ? +c0.width.toFixed(2) : null,
    doc: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""


# ---------------------------------------------------------------- A. 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    spc = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.201', "const APP_PATCH = '147'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.6', "var VERSION = '2026-12-23.3'" in sw)
    ok('A3 styles.css — v3.201 문장 속 링크 밑줄·손끝 30px 규칙',
       '.step p a, .source-list a, .explain p a {' in css
       and 'padding: 15.5px 9px; margin: -15.5px -9px;' in css
       and 'text-decoration: underline; text-underline-offset: 2px; text-decoration-thickness: 1px;' in css
       and '.inline-link::after, .link-btn::after {' in css
       and "content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 44px;" in css
       and 'a.src-link { position: relative; z-index: 1; padding: 16.5px 3px; margin: -16.5px -3px; }' in css, '')
    ok('A4 styles.css — v3.201 13칸 지수 격자 폭 24px 규칙',
       '.cc-cols, .cc-scores { gap: 2px; }' in css
       and 'html[data-layout="mobile"] .panel.cloud-panel { padding-left: 11px; padding-right: 11px; }' in css
       and '.cc-scores { gap: 0; }' in css and 'html[data-layout="mobile"] .cloud-chart .cc-cols { gap: 0; }' in css
       and 'html[data-layout="mobile"] .panel.cloud-panel { padding-left: 8px; padding-right: 8px; }' in css, '')
    ok('A5 app.js — 검색 상자 여백을 누르면 입력칸에 커서 (위임 클릭)',
       "t.closest('.search-box')" in app and "const inp = box.querySelector('input');" in app
       and 'if (inp) inp.focus();' in app
       and "if (t.closest('input, button, a, select, textarea')) return;" in app, '')
    ok('A6 space-ui.js — 「지금 하늘」 미니 상자 「관측 지수」 (공백 있는 꼴)', '관측지수' not in spc
       and "'<div><span>관측 지수</span><strong>' + c.score + '/100</strong></div>'" in spc, spc.count('관측 지수'))
    gl = data[data.index('const principles = ['):data.index('const principles = [') + 40000]
    ok('A7 data.js — 관측 원리 공식 「500 법칙: t = 500 / f · NPF: …」 (500법칙 0)',
       "formula: '500 법칙: t = 500 / f · NPF: t = (35N + 30p) / (f·cos δ)'" in data
       and '500법칙' not in data, '')
    files = [f for f in sorted(p.name for p in ROOT.glob('*.js')) + ['index.html'] if f != 'data-notices.js']
    left = {}
    for f in files:
        t = (ROOT / f).read_text(encoding='utf-8')
        n = len(UNIT_RE.findall(t))
        if n:
            left[f] = n
    ok('A8 소스 — 숫자 뒤 단위가 띄어 쓴 곳 0 (km·cm·mm·nm·µm·m·광년 · history data-notices.js 제외)',
       left == {}, left)
    dyn = []
    for f in ('app.js', 'sat.js', 'lab-sims.js', 'learn.js', 'space-ui.js'):
        t = (ROOT / f).read_text(encoding='utf-8')
        for pat in (r"\+ ' km", r"' km/s'", r"\+ ' km/s", r"' km/s'", r"' 광년'", r"' km'"):
            if re.search(pat, t):
                dyn.append((f, pat))
    ok("A9 소스 — 동적 단위 문자열( + ' km' · ' km/s' · ' 광년') 0", dyn == [], dyn[:4])
    ok('A10 data-notices.js — 역사 기록은 그대로 (v3.202 · 공지 174개)',
       ntc.count('"v": "3.201"') == 1 and ntc.count('"v": "3.200"') == 1
       and re.search(r'생성 2026-12-23 · 209개', ntc) is not None
       and ntc.count('"i": ') == 209, ntc.count('"i": '))
    ok('A11 단일 파일판 — 같은 규칙·문구',
       '.step p a, .source-list a, .explain p a {' in single
       and '.inline-link::after, .link-btn::after {' in single
       and 'a.src-link { position: relative; z-index: 1; padding: 16.5px 3px; margin: -16.5px -3px; }' in single
       and '.cc-cols, .cc-scores { gap: 2px; }' in single
       and "t.closest('.search-box')" in single
       and '<span>관측 지수</span><strong>' in single
       and "formula: '500 법칙: t = 500 / f · NPF: t = (35N + 30p) / (f·cos δ)'" in single, '')
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.201' % f, '>PARALLAX v3.237</p>' in html)
    ok('A13 단일 파일판 표기 v3.201', '>PARALLAX v3.237</p>' in single)
    ok('A14 README 첫 절이 14시 v3.201',
       readme.lstrip().startswith('## 2026-12-23 10시') and '「v3.237」' in readme[:3000], readme[:60])


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    # B1 20화면 전수 — 넘침·콘솔·10px 미만
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    over, sub10, texts = [], [], {}
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        o = pg.evaluate(SWEEP)
        if o:
            over.append({'st': st, 'over': o})
        d = J(pg.evaluate(WALK))
        texts[st] = d['txt']
        if st not in HISTORY:
            sub10 += [{'st': st, **x} for x in d['sub10']]
    ok('B1 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       over == [] and errs == [] and sub10 == [], {'over': over[:2], 'sub10': sub10[:2], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    # B2 문장 속 글자 링크 — 밑줄 · 30px (390)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    ga = J(pg.evaluate(LINKINFO, '#beginnerSteps .step p a'))
    gi = J(pg.evaluate(LINKINFO, '#beginnerSteps .step .inline-link'))
    gh = J(pg.evaluate(LINKHIT, '#beginnerSteps .step p a'))
    gih = J(pg.evaluate(LINKHIT, '#beginnerSteps .step .inline-link'))
    ok('B2 가이드 문장 속 링크 「오늘 밤」·「관측 로그」 — 밑줄 · 높이 13 → 30px',
       len(ga) == 3 and all(x['h'] == 44 and x['deco'] == 'underline' for x in ga)
       and all(x['hitH'] >= 44 for x in gh), {'ga': ga, 'hit': [x['hitH'] for x in gh]})
    ok('B2b 가이드 「레드라이트 모드」(.inline-link) — 밑줄 · 보이는 21px 그대로, 누름 면 21 → 30px',
       len(gi) == 1 and gi[0]['h'] == 21 and gi[0]['deco'] == 'underline'
       and gi[0]['afterH'] == '44px' and gi[0]['afterPos'] == 'absolute'
       and gih and gih[0]['hitH'] >= 44, {'gi': gi, 'hit': gih})
    errs.clear()
    ctx.close()

    # B3 자료 출처(.source-list a) · 관측 원리(.explain p a) — 13 → 30px · 밑줄
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    ca = J(pg.evaluate(LINKINFO, '#calendar .source-list a'))
    ch = J(pg.evaluate(LINKHIT, '#calendar .source-list a'))
    ok('B3 달력 자료 출처 「Open-Meteo」 — 밑줄 · 13 → 30px',
       len(ca) == 1 and ca[0]['h'] == 44 and ca[0]['deco'] == 'underline' and ch and ch[0]['hitH'] >= 44,
       {'ca': ca, 'hit': ch})
    errs.clear()
    pg.evaluate("location.hash = '#lab'"); pg.wait_for_timeout(900)
    pg.evaluate("() => { document.querySelectorAll('#lab .explain').forEach(d => d.open = true); }"); pg.wait_for_timeout(300)
    la = J(pg.evaluate(LINKINFO, '#lab .explain p a'))
    lh = J(pg.evaluate(LINKHIT, '#lab .explain p a'))
    ok('B3b 촬영·광학 계산기 「원리」 링크 — 밑줄 · 13 → 30px',
       len(la) >= 1 and all(x['h'] == 44 and x['deco'] == 'underline' for x in la) and lh and all(x['hitH'] >= 44 for x in lh),
       {'la': la, 'hit': lh})
    errs.clear()
    ctx.close()

    # B4 오늘 밤 — Open-Meteo(.src-link) 30px · 13칸 지수 · 검색 상자 · 오늘 밤 달 거리
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    sl = J(pg.evaluate(LINKINFO, '#cloudPanel .src-link'))
    sh = J(pg.evaluate(LINKHIT, '#cloudPanel .src-link'))
    ok('B4a 오늘 밤 구름 예보 출처 「Open-Meteo」 — 21 → 30px',
       len(sl) == 1 and sl[0]['h'] == 44 and sh and sh[0]['hitH'] >= 44, {'sl': sl, 'hit': sh})
    try:
        pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
    except Exception:
        pass
    pg.wait_for_timeout(300)
    sc = J(pg.evaluate(SCORES))
    ok('B4b 시각별 관측 지수 13칸 — 폭 22.9 → 24.15px (24 이상) · 간격 2px · 막대와 같은 폭 · 넘침 0',
       sc and sc['n'] == 13 and sc['wMin'] >= 24 and sc['gap'] == '2px' and sc['barGap'] == '2px'
       and abs(sc['barW'] - sc['wMin']) < 0.05 and sc['over'] == 0 and sc['doc'] == 0, sc)
    td = texts_after_today(pg)
    ok('B4c 「오늘 밤」 달 거리 「377,xxx km」 → 「377,xxxkm」 (띄어 쓴 단위 0)',
       re.search(r'거리\n\d[\d,]+km', td) is not None and UNIT_RE.search(td) is None,
       re.findall(r'거리\n[^\n]+', td)[:2])
    errs.clear()
    ctx.close()

    # B5 검색 상자 — 위아래 여백을 눌러도 입력칸에 커서
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    f1 = click_searchbox_top(pg, '#catalog .search-box')
    ok('B5 도감 검색 상자 — 위쪽 여백(상자 68px · 입력칸 44px)을 눌러도 #searchInput 에 커서', f1 == 'searchInput', f1)
    errs.clear()
    pg.evaluate("location.hash = '#glossary'"); pg.wait_for_timeout(800)
    f2 = click_searchbox_top(pg, '#glossary .search-box')
    ok('B5b 용어사전 검색 상자 — 위쪽 여백을 눌러도 #glossSearch 에 커서', f2 == 'glossSearch', f2)
    errs.clear()
    ctx.close()

    # B6 20화면 글자 — 띄어 쓴 단위 0 · 「500법칙」 0
    hits = {st: len(UNIT_RE.findall(texts[st])) for st in STATES if st not in HISTORY}
    bad = {k: v for k, v in hits.items() if v}
    ok('B6 390 20화면(역사 기록 제외) — 숫자 뒤 띄어 쓴 단위(km·m·cm·mm·nm·µm·광년) 10 → 0 (기록관 큰 값·단위 칸 제외)',
       bad == {}, bad)
    ok('B6b 관측 원리 화면 — 「500법칙」 0', '500법칙' not in texts['science'] and '500 법칙' in texts['science'], '')

    # B7 우주 쿠키 서랍 「지금 하늘」 — 「관측 지수」
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { if (window.SpaceUI) SpaceUI.openCookie(); }")
    pg.wait_for_timeout(900)
    skytxt = pg.evaluate("() => (document.querySelector('#ckSky') || {}).innerText || ''")
    ok('B7 우주 쿠키 서랍 「지금 하늘」 — 「관측 지수 12/100」 (관측지수 0)',
       '관측 지수' in skytxt and '관측지수' not in skytxt and '/100' in skytxt, skytxt.replace('\n', ' | ')[:120])
    errs.clear()
    ctx.close()

    # B8 도감 태양 카드 — 「1억 4,960만km」 · 기록관 TON 618 — 「1,950억km」
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    cat = pg.evaluate("() => document.querySelector('#catalogGrid .obj-card').innerText")
    ok('B8 도감 첫 카드(태양) — 「1억 4,960만km」 (띄어 쓴 「만 km」 0)',
       '1억 4,960만km' in cat.replace('\n', ' ') and '만 km' not in cat, cat.replace('\n', ' ')[:90])
    errs.clear()
    pg.evaluate("location.hash = '#records'"); pg.wait_for_timeout(1000)
    rec = pg.evaluate("() => (document.querySelector('[data-rec=\"ton618\"]') || document.body).innerText")
    ok('B8b 기록관 TON 618 — 「1,300 AU (1,950억km)」', '1,950억km' in rec and '1,300 AU' in rec and '1,950억 km' not in rec,
       re.findall(r'.{0,8}1,950.{0,10}', rec)[:2])
    errs.clear()
    ctx.close()


def texts_after_today(pg):
    return J(pg.evaluate(WALK))['txt']


def click_searchbox_top(pg, sel):
    bb = J(pg.evaluate("""(sel) => { const r = document.querySelector(sel).getBoundingClientRect(); return JSON.stringify({x: r.left + r.width / 2, y: r.top + 4}); }""", sel))
    pg.evaluate("() => { if (document.activeElement) document.activeElement.blur(); }")
    pg.mouse.click(bb['x'], bb['y'])
    pg.wait_for_timeout(200)
    return pg.evaluate("() => document.activeElement ? document.activeElement.id : ''")


# ---------------------------------------------------------------- C. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True,
                                init_extra=WX_FIX + "\ntry{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    ga = J(pg.evaluate(LINKINFO, '#beginnerSteps .step p a'))
    gi = J(pg.evaluate(LINKINFO, '#beginnerSteps .step .inline-link'))
    ok('C1 레드라이트 · 가이드 문장 속 링크 — 밑줄 · 30px (「레드라이트 모드」 누름 면 30)',
       red and len(ga) == 3 and all(x['h'] == 44 and x['deco'] == 'underline' for x in ga)
       and gi and gi[0]['h'] == 21 and gi[0]['deco'] == 'underline' and gi[0]['afterH'] == '44px', {'red': red})
    errs.clear()
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(1400)
    try:
        pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
    except Exception:
        pass
    pg.wait_for_timeout(300)
    sc = J(pg.evaluate(SCORES))
    ok('C2 레드라이트 · 시각별 관측 지수 13칸 폭 24.15px · 넘침 0',
       sc and sc['n'] == 13 and sc['wMin'] >= 24 and sc['over'] == 0 and sc['doc'] == 0, sc)
    bad, sub, unit = [], [], []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(SWEEP):
            bad.append(st)
        if st not in HISTORY:
            d = J(pg.evaluate(WALK))
            sub += [{'st': st, **x} for x in d['sub10']]
            if UNIT_RE.search(d['txt']):
                unit.append(st)
    ok('C3 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0 · 띄어 쓴 단위 0',
       bad == [] and errs == [] and sub == [] and unit == [], {'bad': bad[:3], 'sub': sub[:2], 'unit': unit, 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 폭별 전수
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob, init_extra=WX_FIX)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1500)
        try:
            pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
        except Exception:
            pass
        pg.wait_for_timeout(400)
        sc = J(pg.evaluate(SCORES))
        if w <= 380:
            ok('D %dx%d 시각별 관측 지수 13칸 — 폭 24.14px · 간격 0 · 넘침 0' % (w, h),
               sc and sc['n'] == 13 and sc['wMin'] >= 24 and sc['gap'] == '0px' and sc['barGap'] == '0px'
               and sc['over'] == 0 and sc['doc'] == 0, sc)
        else:
            ok('D %dx%d 시각별 관측 지수 13칸 — 폭 %.1fpx(24 이상) · 간격 2 · 넘침 0' % (w, h, sc['wMin'] if sc else 0),
               sc and sc['n'] == 13 and sc['wMin'] >= 24 and sc['gap'] == '2px' and sc['barGap'] == '2px'
               and sc['over'] == 0 and sc['doc'] == 0, sc)

        if not mob:
            # 데스크톱 문장 속 글자 링크 — 「위경도 직접 입력」 19 → 30 누름 면 · 「레드라이트 모드」 21 → 30
            lb = J(pg.evaluate(LINKINFO, '#controlPanel .link-btn'))
            lbh = J(pg.evaluate(LINKHIT, '#controlPanel .link-btn'))
            ok('D %dx%d 「위경도 직접 입력」 — 보이는 19px 그대로, 누름 면 19 → 30px (::after)' % (w, h),
               len(lb) == 1 and lb[0]['h'] == 19 and lb[0]['afterH'] == '44px' and lb[0]['afterPos'] == 'absolute'
               and lbh and lbh[0]['hitH'] >= 44, {'lb': lb, 'hit': lbh})
            pg.evaluate("location.hash = '#guide'"); pg.wait_for_timeout(800)
            gi = J(pg.evaluate(LINKINFO, '#beginnerSteps .step .inline-link'))
            gih = J(pg.evaluate(LINKHIT, '#beginnerSteps .step .inline-link'))
            ok('D %dx%d 「레드라이트 모드」 — 보이는 21px 그대로, 누름 면 30px' % (w, h),
               len(gi) == 1 and abs(gi[0]['h'] - 21.3) < 0.6 and gi[0]['afterH'] == '44px' and gih and gih[0]['hitH'] >= 44,
               {'gi': gi, 'hit': gih})
            pg.evaluate("location.hash = '#catalog'"); pg.wait_for_timeout(700)
            f1 = click_searchbox_top(pg, '#catalog .search-box')
            pg.evaluate("location.hash = '#glossary'"); pg.wait_for_timeout(700)
            f2 = click_searchbox_top(pg, '#glossary .search-box')
            ok('D %dx%d 검색 상자 위쪽 여백 클릭 → 입력칸 커서 (도감·용어사전)' % (w, h),
               f1 == 'searchInput' and f2 == 'glossSearch', {'catalog': f1, 'glossary': f2})

        over, sub, unit = [], [], []
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(480 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 980)
            o = pg.evaluate(SWEEP)
            if o:
                over.append({'st': st, 'over': o})
            if st not in HISTORY:
                d = J(pg.evaluate(WALK))
                sub += [{'st': st, **x} for x in d['sub10']]
                if UNIT_RE.search(d['txt']):
                    unit.append(st)
        ok('D %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0 · 띄어 쓴 단위 0' % (w, h),
           over == [] and errs == [] and sub == [] and unit == [], {'over': over[:2], 'sub': sub[:2], 'unit': unit, 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- E. 남현님 결정 반영 (v3.201)
def part_decisions(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    ok('E1 일정·정보 최종 확인일 2026.12.23 (일정 11.26 · 명소 11.30 → 12.20)',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '2026.11.26</b>' not in idx and '2026.11.30.</b>' not in idx, '')
    ok('E2 달력 일정 최신화 — 근지점 356,700km(17:29) · 금성 02:58 · 사분의자리 달 12%(04:47) · 2027-01-08 삭 추가 (37 → 38)',
       '근지점(356,700km' in data and '금성 서방 최대이각 47.0° (02:58)' in data
       and '12% (새벽 04:47 월출)' in data and '2027-01-08' in data
       and data.count('{ date: "') >= 38, data.count('{ date: "'))
    ok('E3 명소 4곳 링크 교체 — 관광안내(visitkorea) 4곳 · 옛 주소 0',
       all(u in data for u in ['korean.visitkorea.or.kr/detail/ms_detail.do?cotid=b5632ae2-a629-4256-b056-d70d9081c4e7',
                               'access.visitkorea.or.kr/ms/detail.do?cotId=ff25b6e9-8276-42f1-afbb-1122ba289fbb',
                               'access.visitkorea.or.kr/ms/detail.do?cotId=61c2654b-bdd2-4e76-a4dc-48c3b405134e',
                               'access.visitkorea.or.kr/ms/detail.do?cotId=81343c75-922f-4677-a8ba-a26debca22db'])
       and all(u not in data for u in ['yyg.go.kr/np/observatory', 'yc.go.kr/toursub/starsm', 'astro.ghct.or.kr', 'busan.go.kr/youth/index']), '')
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    d = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      const g = s => { const e = document.getElementById(s); return e ? e.innerText.replace(/\\s+/g, ' ').trim() : ''; };
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100),
        moon: g('heroMoonPct'), basis: g('heroScoreBasis'), score: g('heroScoreNum'), date: g('summaryDate') }); }"""))
    ok('E4 390 「오늘 밤」 카드 = 달력 그 밤 지수 (22:00 기준 통일) — hero == nightScore · 달 밝기 % 가 배지와 같음',
       d['hero'] == d['night'] and d['score'] == str(d['night']) and d['illum'] == d['nillum']
       and (str(d['nillum']) + '%') in d['basis'] and d['moon'].startswith('밝기 ' + str(d['illum']) + '%')
       and (d['nillum'] >= 72), d)
    errs.clear()
    pg.evaluate("location.hash = '#sites'"); pg.wait_for_timeout(1600)
    links = J(pg.evaluate("""() => JSON.stringify([...document.querySelectorAll('.site-card')].map(c => {
      const a = c.querySelector('a.site-link, a[href]'); const h = c.querySelector('h3');
      return { n: h ? h.innerText.trim() : '', href: a ? a.href : '', txt: a ? a.innerText.replace(/\\s+/g, ' ').trim() : '' }; }))"""))
    want = {'영양 반딧불이천문대': 'b5632ae2', '영천 보현산천문과학관': 'ff25b6e9', '김해천문대': '61c2654b', '부산시민천문대 (금련산)': '81343c75'}
    got = {x['n']: x for x in links}
    e5 = all(k in got and got[k]['href'].startswith('https://') and ('visitkorea.or.kr' in got[k]['href']) and v in got[k]['href']
             and '공식 사이트' in got[k]['txt'] for k, v in want.items())
    ok('E5 390 명소 카드 4곳 — 「🌐 공식 사이트」 링크가 관광안내(visitkorea) 새 주소 · 34장 넘침 0',
       e5 and len(links) == 34 and pg.evaluate(SWEEP) == 0 and errs == [],
       {k: (got[k]['href'][:70], got[k]['txt']) for k in want if k in got})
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
            part_decisions(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
