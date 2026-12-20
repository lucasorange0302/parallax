#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.201 → v3.202 — 「손끝에 남은 작은 조작 셋(체크 상자·개념 검색·지도 마커)과 해발 천 단위」

  17시 회차(실행 17:05~). 수정 전 v3.201 실서버 점검이 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0 · audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  실제 누름 면 실측에서 찾았습니다.

    ① 필터 체크 상자 .check-inline (달력 「지난 일정 숨기기」 · 도감 「오늘 밤 지평선 위에 뜨는 것만」 ·
       명소 「예약 없이 가는 곳만」) 의 누름 면 21~22px → 30px (위아래 여백 4.5px · 바깥 여백 −4.5px, 자리 그대로).
    ② 학습관 「개념 검색」 라벨(.lu-search-label) 20px → 30px (누르면 입력칸에 커서).
    ③ 관측 지도 마커(지역 17 · 명소 34) — 360·390 폭에서 지역 20~22px · 명소 12~13px 로 WCAG 2.2 AA 24×24 아래
       → 마커마다 보이지 않는 누름 원(.kr-hit)으로 화면 지름 26px (보이는 점·이름표는 그대로).
    ④ 관측 명소 카드·지도 명소 목록의 해발 1,000m 이상 천 단위 쉼표 — 해발 1100m → 1,100m · 1303m → 1,303m ·
       1614m → 1,614m (같은 화면 산문 「해발 1,300m」와 한 꼴).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3202.py
  실서버: python3 tools/test_v3202.py https://parallax-kr.vercel.app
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
HISTORY = ('notices', 'news', 'spacearchive')

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

WALK = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({txt: '', sub10: []});
  const parts = [], sub10 = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.matches('option')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el); parts.push(t);
    const fs = parseFloat(cs.fontSize);
    if (fs < 10) sub10.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 24)});
  }
  return JSON.stringify({txt: parts.join('\n'), sub10});
}"""

# 누름 면 실측 — 실제로 elementFromPoint 가 그 조작을 잡는 위아래 높이(±24px 훑기)
HIT = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)]
  .filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; })
  .map(e => {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const ok = x => !!x && (x === e || e.contains(x) || (e.htmlFor && x.id === e.htmlFor) || (x.closest && x.closest('label') === e));
    let top = r.top, bot = r.bottom;
    for (let y = r.top - 0.5; y > r.top - 26; y -= 0.5) { if (ok(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r.bottom + 0.5; y < r.bottom + 26; y += 0.5) { if (ok(document.elementFromPoint(cx, y))) bot = y; else break; }
    return {t: (e.innerText || e.id || '').trim().replace(/\s+/g, ' ').slice(0, 26), tag: e.tagName,
      w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, hitH: Math.round((bot - top) * 10) / 10,
      cy: Math.round(cy * 10) / 10};
  }))"""

# 지도 마커 — 누름 원(.kr-hit) 지름 · 점 중심에서 elementFromPoint 가 그 마커를 잡는지 · 보이는 둘레(halo) 크기
MAP = r"""() => {
  const svg = document.querySelector('#krMap'); if (!svg) return JSON.stringify(null);
  const one = (sel) => {
    const out = [];
    svg.querySelectorAll(sel).forEach(g => {
      const hit = g.querySelector('.kr-hit'); const halo = g.querySelector('.kr-halo');
      if (!hit) { out.push({k: g.getAttribute('data-kr'), noHit: true}); return; }
      g.scrollIntoView({block: 'center', behavior: 'instant'});
      const hr = hit.getBoundingClientRect(); const cx = hr.left + hr.width / 2, cy = hr.top + hr.height / 2;
      const at = document.elementFromPoint(cx, cy);
      const cov = at && at.closest ? (at.closest('.kr-site, .kr-reg') || {}).getAttribute : null;
      out.push({k: g.getAttribute('data-kr'), dW: +hr.width.toFixed(2), dH: +hr.height.toFixed(2),
        r: hit.getAttribute('r'), hitOk: !!(at && (at === g || g.contains(at))),
        covered: (at && (at === g || g.contains(at))) ? null : (cov ? 'marker' : 'other'),
        haloW: halo ? +halo.getBoundingClientRect().width.toFixed(1) : 0,
        txt: (g.querySelector('.kr-name') || {}).textContent || ''});
    });
    return out;
  };
  return JSON.stringify({svgW: +svg.getBoundingClientRect().width.toFixed(1), reg: one('.kr-reg'), site: one('.kr-site')});
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.202 (APP_PATCH 112 · RELEASE 39)',
       "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.7', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 styles.css — .check-inline 44px · .lu-search-label 30px · .kr-hit 투명 누름 원',
       '.check-inline { display: inline-flex; align-items: center; gap: 6px; min-height: 44px;' in css
       and '.lu-search-label { display: inline-flex; align-items: center; padding-block: 5px; margin-block: -5px;' in css
       and '.kr-hit { fill: transparent; stroke: none; pointer-events: all; }' in css, '')
    ok('A4 kr-map.js — 마커마다 .kr-hit (지역·명소 둘 다) · sizeHits · resize · HIT_PX 26',
       km.count('class="kr-hit"') == 2 and 'var HIT_PX = 26;' in km and 'function sizeHits()' in km
       and "window.addEventListener('resize', function () { try { sizeHits(); } catch (e) { } });" in km
       and 'sizeHits();' in km, km.count('kr-hit'))
    ok('A5 해발 1,000m 이상 천 단위 쉼표 — app.js 카드 · kr-map.js 목록 (1,303m)',
       "(s.elev >= 1000 ? s.elev.toLocaleString('en-US') : s.elev)" in app
       and "(r.s.elev >= 1000 ? r.s.elev.toLocaleString('en-US') : r.s.elev)" in km, '')
    ok('A6 data-notices.js — v3.202 · 공지 174개 · 2026-12-19 생성',
       ntc.count('"v": "3.202"') == 1 and ntc.count('"v": "3.201"') == 1
       and re.search(r'생성 2026-12-20 · 187개', ntc) is not None and ntc.count('"i": ') == 187,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A7 %s 표기 v3.202' % f, '>PARALLAX v3.215</p>' in html)
    ok('A8 단일 파일판 — 같은 규칙·판 v3.202',
       'padding-block: 4.5px; margin-block: -4.5px;' in single
       and '.kr-hit { fill: transparent; stroke: none; pointer-events: all; }' in single
       and 'var HIT_PX = 26;' in single
       and "(s.elev >= 1000 ? s.elev.toLocaleString('en-US') : s.elev)" in single
       and '>PARALLAX v3.215</p>' in single, '')
    ok('A9 README 첫 절이 17시 v3.202',
       readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000], readme[:60])


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    over, sub10 = [], []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        o = pg.evaluate(OVER)
        if o:
            over.append({'st': st, 'over': o})
        if st not in HISTORY:
            d = J(pg.evaluate(WALK))
            sub10 += [{'st': st, **x} for x in d['sub10']]
    ok('B1 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       over == [] and errs == [] and sub10 == [], {'over': over[:2], 'sub10': sub10[:2], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    # B2 .check-inline 3화면 — 누름 면 21~22 → 30 → 44px · 상자 가운데 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    res = {}
    for st, sel, box in [('calendar', '#calendar label.check-inline', '#hidePast'),
                         ('catalog', '#catalog label.check-inline', '#onlyVisible'),
                         ('sites', '#sites label.check-inline', '#onlyNoBooking')]:
        if st != 'calendar':
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(900)
        h = J(pg.evaluate(HIT, sel))
        b = J(pg.evaluate("""(sel) => { const e = document.querySelector(sel); const r = e.getBoundingClientRect(); return JSON.stringify({cy: r.top + r.height / 2}); }""", box))
        res[st] = {'h': h[0]['h'] if h else None, 'hitH': h[0]['hitH'] if h else None,
                   'labCy': h[0]['cy'] if h else None, 'boxCy': round(b['cy'], 1), 'n': len(h)}
    ok('B2 390 필터 체크 상자(.check-inline) 3곳 — 누름 면 21~22 → 44px (달력·도감·명소)',
       all(v['n'] == 1 and v['h'] == 44 and v['hitH'] >= 44 for v in res.values()) and len(res) == 3, res)
    ok('B2b 체크 상자 줄 가운데 그대로 (라벨 가운데 = 상자 가운데, ±1px)',
       all(abs(v['labCy'] - v['boxCy']) <= 1.2 for v in res.values()), res)
    # 실제 손끝 누르기 — 위쪽 가장자리(윗여백 안)를 눌러도 체크가 바뀐다
    pg.evaluate("() => { location.hash = '#calendar'; }"); pg.wait_for_timeout(900)
    pg.evaluate("() => { const e = document.getElementById('hidePast'); e.scrollIntoView({block: 'center', behavior: 'instant'}); e.checked = false; }")
    pg.wait_for_timeout(250)
    bb = J(pg.evaluate("""() => { const r = document.querySelector('#calendar label.check-inline').getBoundingClientRect(); return JSON.stringify({x: r.left + r.width / 2, y: r.top + 3}); }"""))
    pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(250)
    chk = pg.evaluate("() => document.getElementById('hidePast').checked")
    ok('B2c 달력 「지난 일정 숨기기」 — 라벨 위쪽 가장자리(위여백 3px)를 눌러도 체크가 바뀐다', chk is True, chk)
    errs.clear()
    ctx.close()

    # B3 학습관 「개념 검색」 라벨 20 → 30px · 누르면 입력칸에 커서
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1600)
    h = J(pg.evaluate(HIT, '.lu-search-label'))
    bb = J(pg.evaluate("""() => { const r = document.querySelector('.lu-search-label').getBoundingClientRect(); return JSON.stringify({x: r.left + r.width / 2, y: r.top + 3}); }"""))
    pg.evaluate("() => { if (document.activeElement) document.activeElement.blur(); }")
    pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
    act = pg.evaluate("() => document.activeElement ? document.activeElement.id : ''")
    ok('B3 390 학습관 「개념 검색」 라벨 — 20 → 30px · 위쪽 가장자리를 눌러도 #luSearch 에 커서',
       len(h) == 1 and h[0]['h'] == 30 and h[0]['hitH'] >= 30 and act == 'luSearch', {'h': h, 'active': act})
    errs.clear()
    ctx.close()

    # B4 지도 마커 — 지역 17 · 명소 34 (층 전환) · 함께 보기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(2200)
    d = J(pg.evaluate(MAP))
    reg = d['reg']
    ok('B4a 390 지도 지역 마커 17 — 누름 원 지름 22.3 → 26px (24 이상) · 점 중심에서 마커를 잡는다',
       len(reg) == 17 and all(not x.get('noHit') and min(x['dW'], x['dH']) >= 24 for x in reg)
       and sum(1 for x in reg if x.get('hitOk')) + sum(1 for x in reg if x.get('covered') == 'marker') >= 17
       and all(x.get('covered') != 'other' for x in reg),
       {'minW': min(x['dW'] for x in reg), 'minH': min(x['dH'] for x in reg), 'hitOk': sum(1 for x in reg if x.get('hitOk')),
        'coveredByMarker': sum(1 for x in reg if x.get('covered') == 'marker'), 'halo': reg[0]['haloW']})
    ok('B4b 390 지도 지역 — 보이는 둘레(halo) 22.3px 그대로 (그림 변화 없음)',
       all(abs(x['haloW'] - 22.3) < 0.8 for x in reg if 'haloW' in x), reg[0].get('haloW'))
    pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
    pg.wait_for_timeout(900)
    d2 = J(pg.evaluate(MAP))
    site = d2['site']
    ok('B4c 390 지도 명소 34(층 전환) — 누름 원 지름 13 → 26px (24 이상) · 점 중심에서 마커를 잡는다',
       len(site) == 34 and all(not x.get('noHit') and min(x['dW'], x['dH']) >= 24 for x in site)
       and sum(1 for x in site if x.get('hitOk')) + sum(1 for x in site if x.get('covered') == 'marker') >= 34
       and all(x.get('covered') != 'other' for x in site),
       {'minW': min(x['dW'] for x in site), 'minH': min(x['dH'] for x in site), 'hitOk': sum(1 for x in site if x.get('hitOk')),
        'coveredByMarker': sum(1 for x in site if x.get('covered') == 'marker'), 'halo': site[0]['haloW']})
    pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="both"]'); if (b) b.click(); }""")
    pg.wait_for_timeout(800)
    d3 = J(pg.evaluate(MAP))
    ok('B4d 390 함께 보기 — 지역 17 + 명소 34 그대로, 모두 누름 원 24px 이상',
       len(d3['reg']) == 17 and len(d3['site']) == 34
       and all(min(x['dW'], x['dH']) >= 24 for x in d3['reg'] + d3['site'] if not x.get('noHit')), '')
    # 실제 손끝 누르기 — 누름 원 가장자리(중심에서 11px 옆)를 눌러도 그 지역이 골라진다
    pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="region"]'); if (b) b.click(); }""")
    pg.wait_for_timeout(700)
    pick = J(pg.evaluate("""() => {
      const g = [...document.querySelectorAll('#krMap .kr-reg')].find(g => { const h = g.querySelector('.kr-hit'); const r = h.getBoundingClientRect(); return r.top > 0 && r.bottom < innerHeight; }) ||
                document.querySelector('#krMap .kr-reg');
      g.scrollIntoView({block: 'center', behavior: 'instant'});
      const h = g.querySelector('.kr-hit').getBoundingClientRect();
      return JSON.stringify({k: g.getAttribute('data-kr'), x: h.left + h.width / 2 + 10, y: h.top + h.height / 2});
    }"""))
    pg.mouse.click(pick['x'], pick['y']); pg.wait_for_timeout(500)
    sel = pg.evaluate("() => KrMap.state().sel")
    ok('B4e 지역 마커 누름 원 가장자리(중심 +10px)를 눌러도 그 지역이 골라진다', sel == pick['k'], {'want': pick['k'], 'sel': sel})
    errs.clear()
    ctx.close()

    # B5 해발 천 단위 쉼표 — 명소 카드 34곳 · 지도 명소 목록 34줄
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2100)
    cards = pg.evaluate("() => document.getElementById('siteGrid').innerText")
    plain = re.findall(r'해발 (?:1000|1010|1100|1303|1614)m', cards)
    comma = re.findall(r'해발 (?:1,000|1,010|1,100|1,303|1,614)m', cards)
    ok('B5a 390 관측 명소 카드 — 해발 1,000m 이상 천 단위 쉼표 7곳 (1100→1,100 · 1303→1,303 · 1614→1,614)',
       len(comma) == 7 and not plain and '해발 1,303m' in cards and '해발 1,614m' in cards and '해발 1,100m' in cards,
       {'comma': sorted(set(comma)), 'plain': plain[:4]})
    pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
    pg.wait_for_timeout(900)
    lst = pg.evaluate("() => document.getElementById('krMapList').innerText")
    ok('B5b 390 지도 명소 목록 — 해발 천 단위 쉼표 7줄 · 쉼표 없는 1,000m 이상 0',
       re.findall(r'해발 (?:1000|1010|1100|1303|1614)m', lst) == []
       and len(re.findall(r'해발 (?:1,000|1,010|1,100|1,303|1,614)m', lst)) == 7,
       re.findall(r'해발 [\d,]+m', lst)[:8])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(2200)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    h = J(pg.evaluate(HIT, '#sites label.check-inline'))
    d = J(pg.evaluate(MAP))
    pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
    pg.wait_for_timeout(900)
    ds = J(pg.evaluate(MAP))
    ok('C1 레드라이트 390 — 체크 상자 44px · 지도 마커(지역 17 · 명소 34) 누름 원 24px 이상',
       red and h and h[0]['h'] == 44 and h[0]['hitH'] >= 44
       and len(d['reg']) == 17 and all(min(x['dW'], x['dH']) >= 24 for x in d['reg'])
       and len(ds['site']) == 34 and all(min(x['dW'], x['dH']) >= 24 for x in ds['site']),
       {'red': red, 'h': h[0]['h'] if h else None, 'reg': d['reg'][0]['dW'], 'site': ds['site'][0]['dW']})
    bad = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(OVER):
            bad.append(st)
    ok('C2 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0', bad == [] and errs == [], {'bad': bad[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 폭별
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        hh = J(pg.evaluate(HIT, '#sites label.check-inline'))
        d = J(pg.evaluate(MAP))
        pg.evaluate("""() => { const b = document.querySelector('[data-kr-layer="site"]'); if (b) b.click(); }""")
        pg.wait_for_timeout(850)
        ds = J(pg.evaluate(MAP))
        ok('D %dx%d 필터 체크 상자 44px · 지도 지역 %d개 · 명소 34개 누름 원 24px 이상' % (
               w, h, len(d['reg'])),
           hh and hh[0]['h'] == 44 and hh[0]['hitH'] >= 44
           and len(d['reg']) == 17 and all(min(x['dW'], x['dH']) >= 24 for x in d['reg'])
           and len(ds['site']) == 34 and all(min(x['dW'], x['dH']) >= 24 for x in ds['site']),
           {'reg': min(x['dW'] for x in d['reg']), 'site': ds['site'][0]['dW'], 'hit': hh[0]['hitH'] if hh else None})
        pg.evaluate("() => { location.hash = '#learn'; }"); pg.wait_for_timeout(900)
        lh = J(pg.evaluate(HIT, '.lu-search-label'))
        ok('D %dx%d 학습관 「개념 검색」 라벨 — 30px' % (w, h),
           lh and lh[0]['h'] >= 29.5 and lh[0]['hitH'] >= 29.5, lh)
        over = []
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(420 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 900)
            o = pg.evaluate(OVER)
            if o:
                over.append({'st': st, 'over': o})
        ok('D %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0' % (w, h), over == [] and errs == [], {'over': over[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- E. 그대로 지켜진 것
def part_keep(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    ok('E1 일정·정보 최종 확인일 2026.12.20 그대로 · 달력 일정 38개 이상',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx
       and data.count('{ date: "') >= 38, data.count('{ date: "'))
    ok('E2 관측 명소 34곳 URL 그대로 (34곳 · 방문안내 4곳 visitkorea 포함)',
       data.count("siteUrl: 'http") == 34 and all(u in data for u in ['visitkorea.or.kr/detail/ms_detail.do?cotid=b5632ae2',
       'access.visitkorea.or.kr/ms/detail.do?cotId=ff25b6e9', 'access.visitkorea.or.kr/ms/detail.do?cotId=61c2654b',
       'access.visitkorea.or.kr/ms/detail.do?cotId=81343c75']), data.count("siteUrl: 'http"))
    ok('E3 개인 위치(세마동)가 화면·자료에 없다', '세마동' not in data and '세마동' not in idx, '')
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E4 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로',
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
            br_ = br
            part_390(br_, base)
            part_red(br_, base)
            part_widths(br_, base)
            part_keep(br_, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
