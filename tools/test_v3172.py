#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.171 → v3.172 — 🔎 도감 검색은 결과가 먼저 · 🗺️ 관측 명소 34 이름 전체

  01시 야간 회차. 실브라우저(390·360)로 두 화면을 열어 보니 두 가지가 어긋나 있었습니다.
  ① 「도감」 — 검색창에 M42 를 넣어도 **결과 카드가 y 812(390)·836(360)**. 화면 높이가
     844·800 이니 카드가 **한 장도 보이지 않았습니다**. 검색창 아래로 필터 3줄(126px)과
     정렬·별자리·초기화(138px)가 버티고 있었기 때문입니다.
  ② 「관측 명소」 — 지도 아래 34곳 목록이 3열 칸(104px)이라 **「양평 중미…」처럼 이름이
     모두 잘려** 있었습니다. 이름은 관측지를 고를 때 가장 먼저 읽는 정보입니다.
     지도에서 명소를 눌러도 카드에는 **운영·예약·요금·교통이 없어** 카드 목록까지 내려가야 했습니다.

  A 판·소스 계약      — v3.172 · 캐시 2026-12-16.1 · 검색 모드 · 명소 목록·카드 규칙 · 단일 파일판
  B 도감 검색 모드    — 390/360: 필터 접힘 · 결과가 검색창 바로 아래 · 지우면 복귀 · 필터 유지 · 펼치기
  C 관측 명소 목록·카드 — 34곳 이름 안 잘림 · Bortle·해발·거리 · 1280 3열 · 카드에 운영·예약·요금·교통
  D 레드라이트·전수    — 붉은 톤 · 20화면 × 5기기 넘침 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3172.py
  실서버: python3 tools/test_v3172.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3172_remote' if REMOTE else 'v3172')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


# ---------------------------------------------------------------- 계측 JS
CAT = r"""() => {
  const g = s => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect();
    return { y: Math.round(r.y), b: Math.round(r.bottom), h: Math.round(r.height),
             vis: e.offsetParent !== null && getComputedStyle(e).display !== 'none' }; };
  const panel = document.getElementById('panelObjects');
  const card = document.querySelector('#catalogGrid > *');
  const cards = [...document.querySelectorAll('#catalogGrid > *')].map(e => e.textContent.replace(/\s+/g, ' ').trim());
  return { cls: panel.className, isSearch: panel.classList.contains('is-search'),
    search: g('#searchInput'), chips: g('#typeFilters'), sort: g('.sort-row'),
    summary: g('#filterSummary'), sumVals: (document.getElementById('filterSummaryVals') || {}).textContent || '',
    sumBtn: (document.getElementById('filterSummaryBtn') || {}).textContent || '',
    sumExpanded: (document.getElementById('filterSummaryBtn') || {}).getAttribute ?
      (document.getElementById('filterSummaryBtn') || {}).getAttribute('aria-expanded') : '',
    count: g('#catalogCount'), countText: (document.getElementById('catalogCount') || {}).textContent || '',
    head: g('.uc-head'),
    card: card ? { y: Math.round(card.getBoundingClientRect().y), b: Math.round(card.getBoundingClientRect().bottom) } : null,
    cards: cards.slice(0, 3), n: cards.length, vh: innerHeight,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) };
}"""

SITES = r"""() => {
  const items = [...document.querySelectorAll('#krMapList .krl-item')];
  const rows = items.map(b => {
    const nm = b.querySelector('.krl-name'), f = b.querySelector('.krl-facts'), sc = b.querySelector('.krl-score');
    const r = b.getBoundingClientRect(), nr = nm ? nm.getBoundingClientRect() : null;
    const cs = nm ? getComputedStyle(nm) : null;
    return { text: b.textContent.replace(/\s+/g, ' ').trim(),
      name: nm ? nm.textContent.trim() : '', facts: f ? f.textContent.trim() : '',
      score: sc ? sc.textContent.trim() : '',
      y: Math.round(r.y), h: Math.round(r.height), w: Math.round(r.width),
      nameW: nr ? Math.round(nr.width) : 0,
      clipped: nm ? (nm.scrollWidth > nm.clientWidth + 1 || nm.scrollHeight > nm.clientHeight + 1) : true,
      ellipsis: cs ? cs.textOverflow : '',
      factsBottom: f ? Math.round(f.getBoundingClientRect().bottom) : 0,
      rowBottom: Math.round(r.bottom) };
  });
  const card = document.getElementById('krMapCard');
  return { n: items.length, grid: (document.querySelector('#krMapList .krl-grid') || {}).className || '',
    head: (document.querySelector('#krMapList .krl-head') || {}).textContent || '',
    rows: rows, cols: (() => { const ys = rows.slice(0, 3).map(r => r.y); return new Set(ys).size; })(),
    card: card ? { h: Math.round(card.getBoundingClientRect().height),
      text: card.textContent.replace(/\s+/g, ' ').trim(),
      wide: card.querySelectorAll('.krc-row.is-wide').length,
      over: Math.max(0, card.scrollWidth - card.clientWidth) } : null,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) };
}"""


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    cst = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.172 이상', _vnum(label) >= _vnum('v3.172'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-16.1 이상', _swnum(swv) >= _swnum('2026-12-16.1'), swv)

    T.ok('A3 README 머리말이 v3.172 이상', _vnum(readme.split('\n')[0]) >= _vnum('v3.172'),
         readme.split('\n')[0][:90])

    T.ok('A4 app.js — 검색 모드 함수(필터 접기·요약)와 상태',
         'function syncCatSearchMode()' in app and "classList.toggle('is-search'" in app
         and 'filtersOpen' in app and 'function catFilterWords()' in app, '')

    T.ok('A5 app.js — 검색 결과 수는 「N개 찾음」으로 짧게(천체·별자리·HYG 별은 뒤에)',
         '개</b> 찾음' in app and '· 천체 ' in app and '· 별자리 ' in app and 'HYG 별 ' in app, '')

    T.ok('A6 index.html — 필터 요약 줄(#filterSummary · #filterSummaryBtn)',
         'id="filterSummary"' in idx and 'id="filterSummaryBtn"' in idx
         and 'id="filterSummaryVals"' in idx, '')

    T.ok('A7 styles.css — ≤640px 검색 중 필터·정렬·도감 머리 접기 + 요약 줄 표시',
         '@media (max-width: 640px)' in cst
         and '#panelObjects.is-search .chip-row' in cst
         and '#panelObjects.is-search .sort-row' in cst
         and '#panelObjects.is-search .uc-head' in cst
         and '#panelObjects.has-query .filter-summary' in cst, '')

    T.ok('A8 kr-map.js — 명소 목록: 이름 전체 + Bortle·해발·거리(krl-facts)',
         "'<div class=\"krl-grid is-site\">'" in km and 'krl-facts' in km
         and 'function distKm(' in km and "'Bortle ' + nf(r.s.bortle, 1)" in km, '')

    T.ok('A9 kr-map.js — 지도 카드에 운영·예약·요금·교통(긴 값은 두 줄 행)',
         'function rowWide(' in km and "rowWide('운영'" in km and "rowWide('예약'" in km
         and "rowWide('요금'" in km and "rowWide('교통'" in km, '')

    T.ok('A10 styles.css — 명소 목록은 한 줄에 한 곳, 이름은 줄이지 않음',
         '.krl-grid.is-site { display: flex;' in cst
         and '.krl-item.is-site .krl-name' in cst and 'white-space: normal' in cst
         and '.krc-row.is-wide' in cst, '')

    T.ok('A11 단일 파일판에도 같은 검색 모드·명소 목록이 들어감',
         'function syncCatSearchMode()' in single and 'krl-grid is-site' in single
         and 'function rowWide(' in single, '')


# ------------------------------------------------------------------ B 도감 검색 모드
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1200)
    d0 = J(pg.evaluate(CAT))
    inp = pg.query_selector('#searchInput')
    inp.click()
    inp.type('M42', delay=40)
    pg.wait_for_timeout(1400)
    d = J(pg.evaluate(CAT))
    pg.screenshot(path=str(SHOT / ('%sm390_cat_search.png' % ('r_' if REMOTE else ''))))

    T.ok('B1 390 — 검색하면 필터 3줄·정렬 줄·도감 머리가 접힌다',
         d['isSearch'] and not d['chips']['vis'] and not d['sort']['vis'] and not d['head']['vis'],
         {'cls': d['cls'], 'chips': d['chips'], 'sort': d['sort'], 'head': d['head']})
    T.ok('B2 390 — 결과 수가 검색창 바로 아래(130px 이내)',
         d['count']['vis'] and d['count']['y'] - d['search']['b'] <= 130,
         {'gap': d['count']['y'] - d['search']['b']})
    T.ok('B3 390 — 첫 결과 카드가 화면 안에 통째로',
         d['card'] and d['card']['y'] >= d['count']['y'] and d['card']['b'] <= d['vh'],
         {'card': d['card'], 'vh': d['vh'], 'before': d0['card']})
    T.ok('B4 390 — M42 결과 1장 · 오리온 대성운',
         d['n'] == 1 and '오리온 대성운' in (d['cards'][0] if d['cards'] else '')
         and '1개' in d['countText'], {'n': d['n'], 'count': d['countText']})
    T.ok('B5 390 — 검색 중 가로 넘침·콘솔 오류 0', d['over'] == 0 and not errs, {'over': d['over'], 'errs': errs[:2]})

    # × 로 지우면 필터 줄이 그대로 돌아옵니다
    pg.evaluate("() => document.getElementById('searchClear').click()")
    pg.wait_for_timeout(900)
    d = J(pg.evaluate(CAT))
    T.ok('B6 390 — 검색을 지우면 필터·정렬 줄과 도감 머리가 돌아온다',
         not d['isSearch'] and d['chips']['vis'] and d['sort']['vis'] and d['head']['vis']
         and not d['summary']['vis'], {'cls': d['cls'], 'chips': d['chips']})

    # 필터를 고른 뒤 검색해도 필터는 그대로 — 요약 줄에 그 값이 보입니다
    pg.evaluate("""() => { const b = [...document.querySelectorAll('#typeFilters .chip')]
      .find(x => x.getAttribute('data-v') === '성운'); if (b) b.click(); }""")
    pg.wait_for_timeout(900)
    inp = pg.query_selector('#searchInput')
    inp.click()
    inp.type('오리온', delay=40)
    pg.wait_for_timeout(1500)
    d = J(pg.evaluate(CAT))
    pg.screenshot(path=str(SHOT / ('%sm390_cat_search_filter.png' % ('r_' if REMOTE else ''))))
    T.ok('B7 390 — 필터를 고른 채 검색하면 요약 줄에 그 필터가 보인다',
         d['isSearch'] and '성운' in d['sumVals'] and d['sumBtn'] == '필터 열기',
         {'sum': d['sumVals'], 'btn': d['sumBtn']})
    T.ok('B8 390 — 그 필터가 결과에도 적용된다(카드가 모두 성운)',
         d['n'] >= 1 and all('성운' in c for c in d['cards']), d['cards'])

    # 「필터 열기」 — 다시 펼치고, 버튼 이름이 「필터 접기」로 바뀝니다
    pg.evaluate("() => document.getElementById('filterSummaryBtn').click()")
    pg.wait_for_timeout(700)
    d = J(pg.evaluate(CAT))
    T.ok('B9 390 — 「필터 열기」로 펼치면 칩이 다시 보이고 버튼은 「필터 접기」',
         not d['isSearch'] and d['chips']['vis'] and d['sumBtn'] == '필터 접기'
         and d['sumExpanded'] == 'true', {'cls': d['cls'], 'btn': d['sumBtn'], 'exp': d['sumExpanded']})
    T.ok('B10 390 — 필터를 펼친 뒤에도 결과 카드는 그대로 · 넘침 0 · 오류 0',
         d['n'] >= 1 and d['over'] == 0 and not errs, {'n': d['n'], 'errs': errs[:2]})

    # 다시 접기 — 검색어가 남아 있는 동안에도 「필터 접기」로 결과 우선 화면으로 돌아옵니다
    d_open = d
    pg.evaluate("() => document.getElementById('filterSummaryBtn').click()")
    pg.wait_for_timeout(700)
    d = J(pg.evaluate(CAT))
    T.ok('B10b 390 — 「필터 접기」로 다시 접힌다(요약 줄은 남는다)',
         d_open['summary']['vis'] and d['isSearch'] and not d['chips']['vis']
         and d['sumBtn'] == '필터 열기' and d['summary']['vis'],
         {'open_sum': d_open['summary'], 'cls': d['cls'], 'btn': d['sumBtn']})
    ctx.close()

    # 360 — 가장 좁은 화면
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(360, 800), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1200)
    inp = pg.query_selector('#searchInput')
    inp.click()
    inp.type('M42', delay=40)
    pg.wait_for_timeout(1400)
    d = J(pg.evaluate(CAT))
    pg.screenshot(path=str(SHOT / ('%sm360_cat_search.png' % ('r_' if REMOTE else ''))))
    T.ok('B11 360 — 결과 카드가 화면 안에 통째로 · 가로 넘침 0',
         d['isSearch'] and d['card'] and d['card']['b'] <= d['vh'] and d['over'] == 0,
         {'card': d['card'], 'vh': d['vh'], 'over': d['over']})
    T.ok('B12 360 — 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 1280 — 넓은 화면은 필터를 접지 않습니다(필터 줄이 215px 뿐)
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1400)
    inp = pg.query_selector('#searchInput')
    inp.click()
    inp.type('M42', delay=30)
    pg.wait_for_timeout(1300)
    d = J(pg.evaluate(CAT))
    pg.screenshot(path=str(SHOT / ('%sd1280_cat_search.png' % ('r_' if REMOTE else ''))))
    T.ok('B13 1280 — 넓은 화면에서도 검색 중에는 필터를 접고 요약 줄을 남긴다',
         d['isSearch'] and not d['chips']['vis'] and not d['sort']['vis'] and d['summary']['vis'],
         {'cls': d['cls'], 'chips': d['chips'], 'summary': d['summary']})
    T.ok('B14 1280 — 첫 결과 카드가 화면 안 · 넘침 0 · 오류 0',
         d['n'] == 1 and d['card']['b'] <= d['vh'] and d['over'] == 0 and not errs,
         {'card': d['card'], 'vh': d['vh'], 'errs': errs[:2]})
    ctx.close()

    # 1024×768(가로 태블릿·작은 노트북) — 화면이 낮아도 결과가 보입니다
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1024, 768), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1400)
    inp = pg.query_selector('#searchInput')
    inp.click()
    inp.type('M42', delay=30)
    pg.wait_for_timeout(1300)
    d = J(pg.evaluate(CAT))
    pg.screenshot(path=str(SHOT / ('%st1024_cat_search.png' % ('r_' if REMOTE else ''))))
    T.ok('B15 1024×768 — 낮은 화면에서도 결과 카드가 150px 이상 보인다',
         d['isSearch'] and d['card'] and d['card']['b'] <= d['vh'] + 12
         and d['vh'] - d['card']['y'] >= 150 and d['over'] == 0,
         {'card': d['card'], 'vh': d['vh'], 'errs': errs[:2]})
    ctx.close()


# ------------------------------------------------------------------ C 관측 명소 목록·카드
def _open_sites(br, base, w, h, mob, page):
    ctx, pg, errs = T.open_page(br, base, page, '#sites', viewport=(w, h), mobile=mob)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2400)
    pg.evaluate("""() => { const b = [...document.querySelectorAll('#sites button')]
      .find(x => x.textContent.indexOf('관측 명소 34') >= 0); if (b) b.click(); }""")
    pg.wait_for_timeout(1600)
    return ctx, pg, errs


def part_c(br, base):
    ctx, pg, errs = _open_sites(br, base, 390, 844, True, 'mobile.html')
    d = J(pg.evaluate(SITES))
    pg.evaluate("() => { const e = document.getElementById('krMapList'); if (e) e.scrollIntoView({ block: 'center' }); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(SHOT / ('%sm390_site_list.png' % ('r_' if REMOTE else ''))))

    T.ok('C1 390 — 목록 34곳 · 한 줄에 한 곳(is-site)',
         d['n'] == 34 and 'is-site' in d['grid'] and d['cols'] == 3,
         {'n': d['n'], 'grid': d['grid'], 'first3_y_same': d['cols'] == 1})
    T.ok('C2 390 — 34곳 이름이 하나도 잘리지 않는다(… 없음)',
         all(not r['clipped'] and r['ellipsis'] != 'ellipsis' and r['nameW'] > 0 for r in d['rows']),
         [r['name'] for r in d['rows'] if r['clipped'] or r['ellipsis'] == 'ellipsis'][:4])
    T.ok('C3 390 — 줄마다 Bortle·해발·거리(km)가 붙는다',
         all('Bortle' in r['facts'] and re.search(r'\d+km', r['facts']) for r in d['rows']),
         [r['facts'] for r in d['rows'][:3]])
    T.ok('C4 390 — 줄 높이 44px 이상 · 점수 있음 · 첫 줄에 이름이 온전히',
         all(r['h'] >= 44 and r['score'] and r['name'] for r in d['rows'])
         and d['rows'][0]['text'].startswith(d['rows'][0]['name']),
         {'h': [r['h'] for r in d['rows'][:3]], 'score': [r['score'] for r in d['rows'][:3]],
          'first': d['rows'][0]['text'][:40]})
    T.ok('C5 390 — 목록 머리에 「거리는 지금 관측지에서」 안내',
         '관측 명소 34곳' in d['head'] and '거리' in d['head'], d['head'])

    # 지도에서 명소를 누르면 카드에 운영·예약·요금·교통까지
    # (운영시간·예약이 있는 천문대를 골라 확인 — 야외 명소는 교통만 있는 곳도 있습니다)
    pg.evaluate("""() => { const b = [...document.querySelectorAll('#krMapList .krl-item')]
      .find(x => x.textContent.indexOf('중미산') >= 0); if (b) b.click(); }""")
    pg.wait_for_timeout(1600)
    card = J(pg.evaluate(SITES))['card'] or {}
    name0 = '중미산'
    pg.evaluate("() => { const e = document.getElementById('krMapCard'); if (e) e.scrollIntoView({ block: 'center' }); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%sm390_site_card.png' % ('r_' if REMOTE else ''))))
    T.ok('C6 390 — 누른 명소 카드에 운영·예약·요금·교통이 나온다(두 줄 행 4개)',
         card.get('wide', 0) >= 4 and all(k in card.get('text', '') for k in ('운영', '예약', '요금', '교통'))
         and name0 in card.get('text', ''), {'wide': card.get('wide'), 'text': card.get('text', '')[:160]})
    T.ok('C7 390 — 카드 가로 넘침 0 · 콘솔 오류 0',
         card.get('over') == 0 and not errs, {'over': card.get('over'), 'errs': errs[:2]})
    ctx.close()

    # 360 — 좁은 화면에서도 이름이 잘리지 않는다
    ctx, pg, errs = _open_sites(br, base, 360, 800, True, 'mobile.html')
    d = J(pg.evaluate(SITES))
    T.ok('C8 360 — 34곳 이름이 잘리지 않고 · 가로 넘침 0',
         d['n'] == 34 and all(not r['clipped'] for r in d['rows']) and d['over'] == 0,
         {'clipped': [r['name'] for r in d['rows'] if r['clipped']][:3], 'over': d['over']})
    ctx.close()

    # 1280 — 넓은 화면은 여러 열, 이름은 그대로
    ctx, pg, errs = _open_sites(br, base, 1280, 800, False, 'desktop.html')
    d = J(pg.evaluate(SITES))
    pg.evaluate("() => { const e = document.getElementById('krMapList'); if (e) e.scrollIntoView({ block: 'center' }); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(SHOT / ('%sd1280_site_list.png' % ('r_' if REMOTE else ''))))
    T.ok('C9 1280 — 여러 열(첫 3곳이 같은 줄) · 이름 잘림 0',
         d['n'] == 34 and any(r['y'] == d['rows'][0]['y'] for r in d['rows'][1:1 + 3])
         and all(not r['clipped'] for r in d['rows']), {'cols_y': d['cols']})
    T.ok('C10 1280 — 콘솔 오류 0 · 넘침 0', not errs and d['over'] == 0, errs[:2])
    ctx.close()

    # 시·도 17 층은 예전 그대로(격자 목록)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2400)
    r = J(pg.evaluate("""() => ({ n: document.querySelectorAll('#krMapList .krl-item').length,
      head: (document.querySelector('#krMapList .krl-head') || {}).textContent || '',
      grid: (document.querySelector('#krMapList .krl-grid') || {}).className || '',
      names: [...document.querySelectorAll('#krMapList .krl-name')].slice(0, 3).map(e => e.textContent.trim()) })"""))
    T.ok('C11 시·도 17 목록은 그대로 17곳',
         r['n'] == 17 and '시·도 17' in r['head'] and 'is-region' in r['grid'], r)
    ctx.close()


# ------------------------------------------------------------------ D 레드라이트·전수
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2400)
    pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b) b.click(); }")
    pg.wait_for_timeout(900)
    pg.evaluate("""() => { const b = [...document.querySelectorAll('#sites button')]
      .find(x => x.textContent.indexOf('관측 명소 34') >= 0); if (b) b.click(); }""")
    pg.wait_for_timeout(1500)
    red = J(pg.evaluate("""() => {
      const row = document.querySelector('#krMapList .krl-item');
      const g = e => { const c = getComputedStyle(e);
        return { img: c.backgroundImage.slice(0, 260), bd: c.borderColor, fg: c.color }; };
      return JSON.stringify({ red: document.body.classList.contains('red'),
        row: g(row), name: g(row.querySelector('.krl-name')) });
    }"""))

    def no_blue(c):
        return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))

    T.ok('D1 레드라이트 — 명소 목록 줄·이름에 파란 우세 0',
         red['red'] and no_blue(red['row']['img']) and no_blue(red['row']['bd'])
         and no_blue(red['name']['fg']), red)
    pg.evaluate("() => { const e = document.getElementById('krMapList'); if (e) e.scrollIntoView({ block: 'center' }); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%sm390_site_list_red.png' % ('r_' if REMOTE else ''))))
    ctx.close()

    over, errs_all = {}, {}
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                              (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in VIEWS:
            pg.evaluate("(x) => { location.hash = '#' + x; }", v)
            pg.wait_for_timeout(560 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1400)
            o = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
            if o:
                over[(w, v)] = o
        if errs:
            errs_all[w] = errs[:3]
        ctx.close()
    T.ok('D2 20화면 × 5기기 가로 넘침 0', not over, over)
    T.ok('D3 20화면 × 5기기 콘솔 오류 0', not errs_all, errs_all)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        try:
            part_a()
        except Exception as e:
            T.ok('part_a 실행', False, str(e)[:300])
        for fn in (part_b, part_c, part_d):
            try:
                fn(br, base)
            except Exception as e:
                T.ok('%s 실행' % fn.__name__, False, str(e)[:300])
        br.close()
    if srv:
        srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n===== %d/%d 통과 (%s) =====' % (good, len(T.RES), '실서버 ' + base if REMOTE else '로컬'))
    for r in T.RES:
        if not r['ok']:
            print('FAIL', r['name'], '::', json.dumps(r['detail'], ensure_ascii=False)[:300])
    sys.exit(0 if good == len(T.RES) else 1)


if __name__ == '__main__':
    main()
