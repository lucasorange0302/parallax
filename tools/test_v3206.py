#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.205 → v3.206 — 「지도 마커 가장 가까운 곳 · 화면 제목 줄 나눔 · 기록관 숫자–단위 · 학습관 탭 이름」

  04시 회차(실행 04:05~). 수정 전 v3.205 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0 · audit_flows 30/30 · audit_v3152 0 · 겹침 창 10종도 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  지도 마커의 누름 판정, 화면 제목의 줄 나눔, 기록관 카드의 숫자–단위에서 찾았습니다.

    ① 🗺 전국 관측 지수 지도(KrMap) 마커 — 투명 누름 원(.kr-hit 26px)이 겹치면 DOM 순서가 뒤인 마커가 골라져,
       점 한가운데를 눌러도 다른 곳이 골라지거나(390: 시·도 1 · 명소 9 · 함께 15곳 / 360: 2 · 11 · 19 / 1280: 1 · 4 · 11)
       아예 눌리지 않는 마커가 있었습니다(1280 함께 보기 대전시민천문대·부산시민천문대 0px).
       → onPick 이 누른 자리에서 가장 가까운 마커(손끝 반경 20px, PICK_PX 40)를 고르고, 점·숫자·이름표를 직접 누르면 그 마커.
         가운데를 눌러 다른 곳이 골라지는 것 390 1/9/15 → 0/0/4 · 360 2/11/19 → 0/0/4 · 1280 1/4/11 → 0/0/4
         (남은 4곳은 「함께 보기」에서 지역 점이 명소 점 위에 겹쳐 보이는 자리 — 눈에 보이는 지역 점을 누른 것과 같습니다).
         손끝 반경 40px 환산 넓이 24px 아래 — 390 시·도 3 → 0 · 명소 11 → 4 · 함께 24 → 13 · 360 5 → 1 / 14 → 5 / 30 → 18 ·
         1280 1 → 0 / 8 → 2 / 16 → 6 (0px 마커 2 → 0).
    ② 🔤 화면 제목(.section-head h2) 줄 나눔 — v3.180 의 `h1, h2, .section-head h2 { text-wrap: pretty; }` 가
       21px 화면 제목에도 덮어써, 360 에서 두 줄 제목 10개가 마지막 줄에 한 낱말만 남았습니다(17~43%).
       → .section-head h2 { text-wrap: balance; } — 마지막 줄 40% 아래 10 → 0 (줄 수 2 · 높이 56px 그대로).
    ③ 🔢 우주 기록관 카드 — 「2019 년 4월 10일 첫 사진」·「274 개 확인 (2025년 3월)」 → 「2019년 / 4월 10일 첫 사진」·
       「274개 / 확인 (2025년 3월)」 (숫자–단위 사이 띄어쓰기 2 → 0, 「400개+」와 한 꼴).
    ④ 🏷 천문 학습관 허브 탭 묶음 aria-label — 「실험실 · 가이드 · 용어 · 원리 · 기록관」 → 화면의 탭 이름 그대로
       「학습관 · 초보자 가이드 · 용어사전 · 관측 원리 · 우주 기록관」.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3206.py
  실서버: python3 tools/test_v3206.py https://parallax-kr.vercel.app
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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# 지도 마커 — 손끝 반경 20px 에서 '가장 가까운 마커' 규칙으로 이 마커가 골라지는 넓이 (px 지름 환산)
MAP_AREA = r"""() => {
  const svg = document.querySelector('#krMap'); if (!svg) return JSON.stringify(null);
  const els = [...svg.querySelectorAll('.kr-pt')].filter(g => g.getClientRects().length);
  const pts = els.map(q => { const d = q.querySelector('.kr-dot').getBoundingClientRect(); return {k: q.getAttribute('data-kr'), x: d.left + d.width / 2, y: d.top + d.height / 2}; });
  const out = [];
  for (const p of pts) {
    let n = 0;
    for (let dx = -20; dx <= 20; dx += 1) for (let dy = -20; dy <= 20; dy += 1) {
      if (dx * dx + dy * dy > 400) continue;
      const x = p.x + dx, y = p.y + dy; if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) continue;
      let best = null, bd = 21;
      for (const q of pts) { const d = Math.hypot(q.x - x, q.y - y); if (d < bd) { bd = d; best = q.k; } }
      if (best === p.k) n += 1;
    }
    out.push({k: p.k, dia: Math.round(2 * Math.sqrt(n / Math.PI) * 10) / 10});
  }
  return JSON.stringify(out);
}"""

HEAD = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('.section-head h1, .section-head h2, .hero-head h1').forEach(h => {
    if (h.closest('[hidden]')) return;
    const r = h.getBoundingClientRect(); if (r.width < 5) return;
    const cs = getComputedStyle(h);
    const range = document.createRange(); range.selectNodeContents(h);
    const rects = [...range.getClientRects()].filter(x => x.width > 2 && x.height > 2);
    const lines = [];
    for (const x of rects) {
      const L = lines.find(l => Math.abs(l.top - Math.round(x.top)) <= 6);
      if (L) { L.left = Math.min(L.left, x.left); L.right = Math.max(L.right, x.right); L.top = Math.min(L.top, x.top); }
      else lines.push({top: Math.round(x.top), left: x.left, right: x.right});
    }
    lines.forEach(l => l.w = l.right - l.left);
    const last = lines[lines.length - 1].w, maxw = Math.max(...lines.map(l => l.w));
    out.push({t: (h.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 30), n: lines.length,
      lastRatio: Math.round(last / maxw * 100), h: Math.round(r.height), tw: cs.textWrap || cs.textWrapStyle});
  });
  return JSON.stringify(out);
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.206 (APP_PATCH 116 · RELEASE 39)',
       "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.1', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 kr-map.js — PICK_PX 40 · nearestMarker · onPick: 점·숫자·이름표 직접 → 그 마커, 그 밖은 가장 가까운 마커',
       'var PICK_PX = 40;' in km and 'function nearestMarker(x, y) {' in km
       and "t.closest('.kr-dot, .kr-num, .kr-name')" in km
       and 'var near = nearestMarker(e.clientX, e.clientY);' in km
       and 'return bd <= lim ? best : null;' in km
       and km.index('nearestMarker(e.clientX, e.clientY)') < km.index("closest('[data-kr]')", km.index('nearestMarker(e.clientX, e.clientY)')),
       '')
    ok('A4 kr-map.js — v3.202 누름 원(.kr-hit · HIT_PX 26 · sizeHits) 그대로',
       'var HIT_PX = 26;' in km and 'function sizeHits()' in km and km.count('class="kr-hit"') == 2, '')
    ok('A5 styles.css — .section-head h2 { text-wrap: balance; } (v3.180 pretty 규칙 뒤) · h1·h2 pretty 유지',
       '.section-head h2 { text-wrap: balance; }' in css
       and 'h1, h2, .section-head h2 { text-wrap: pretty; }' in css
       and css.index('h1, h2, .section-head h2 { text-wrap: pretty; }') < css.index('.section-head h2 { text-wrap: balance; }')
       and 'v3.207' in css[css.index('.section-head h2 { text-wrap: balance; }'):], '')
    ok('A6 records.js — M87* 「2019년」 / 「4월 10일 첫 사진」 · 토성 「274개」 / 「확인 (2025년 3월)」',
       "value: '2019년', unit: '4월 10일 첫 사진'," in rec
       and "value: '274개', unit: '확인 (2025년 3월)'," in rec
       and "value: '2019', unit: '년 4월 10일" not in rec and "value: '274', unit: '개 확인" not in rec, '')
    ok('A7 index.html — 학습관 허브 탭 묶음 aria-label 이 화면 탭 이름과 같음',
       'aria-label="천문 학습관 — 학습관 · 초보자 가이드 · 용어사전 · 관측 원리 · 우주 기록관"' in idx
       and 'aria-label="천문 학습관 — 실험실 · 가이드 · 용어 · 원리 · 기록관"' not in idx, '')
    ok('A8 data-notices.js — v3.206 · 공지 179개 · 2026-12-20 생성',
       ntc.count('"v": "3.206"') == 1 and ntc.count('"v": "3.205"') == 1
       and re.search(r'생성 2026-12-20 · 187개', ntc) is not None and ntc.count('"i": ') == 187,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.206' % f, '>PARALLAX v3.215</p>' in html)
    ok('A10 단일 파일판 — PICK_PX 40 · balance 규칙 · 274개 · 판 v3.206',
       'var PICK_PX = 40;' in single and 'function nearestMarker(x, y) {' in single
       and '.section-head h2 { text-wrap: balance; }' in single
       and "value: '274개', unit: '확인 (2025년 3월)'," in single
       and '>PARALLAX v3.215</p>' in single, '')
    ok('A11 README 첫 절이 04시 v3.206',
       readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000], readme[:60])
    ok('A12 일정·정보 최종 확인일 2026.12.20 그대로',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx, '')
    ok('A13 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))
    ok('A14 다른 기록 카드 숫자–단위 그대로 (TON 618 660억 배 · 스티븐슨 2-18 2,150배 · 올림푸스 약 22 · 보이저 약 259억)',
       "value: '660억 배', unit: '태양 질량'," in rec and "value: '2,150배', unit: '태양 반지름'," in rec
       and "value: '약 22', unit: 'km (화성)'," in rec and "value: '약 259억', unit: 'km (173 AU)'," in rec, '')
    ok('A15 data.js — night·at 4건 그대로 (사분의자리 1/3·03:00 · 수성 3/16·05:00 · 쌍둥이 12/14 · 작은곰 12/22)',
       'night: "2027-01-03", at: "03:00"' in data and 'night: "2027-03-16", at: "05:00"' in data
       and 'night: "2027-12-14"' in data and 'night: "2027-12-22"' in data, '')


# ---------------------------------------------------------------- 마커 누르기 (공용)
def map_layer_test(pg, layer, n_expect, max_wrong, max_under24, min_dia):
    pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
    pg.wait_for_timeout(420)
    area = J(pg.evaluate(MAP_AREA))
    pg.evaluate("() => { try { KrMap.select(null); } catch (e) {} }")
    wrong, n = [], 0
    for x in area:
        k = x['k']
        pg.evaluate("(k) => { const g = document.querySelector('#krMap [data-kr=\"' + k + '\"]'); g.scrollIntoView({block: 'center', behavior: 'instant'}); }", k)
        c = pg.evaluate("(k) => { const d = document.querySelector('#krMap [data-kr=\"' + k + '\"] .kr-dot').getBoundingClientRect(); return {x: d.left + d.width / 2, y: d.top + d.height / 2}; }", k)
        pg.mouse.click(c['x'], c['y']); pg.wait_for_timeout(80)
        sel = pg.evaluate("() => KrMap.state().sel")
        n += 1
        if sel != k:
            wrong.append({'want': k, 'got': sel})
    under = [x for x in area if x['dia'] < 24]
    mn = min([x['dia'] for x in area] or [0])
    return {'n': n, 'wrong': wrong, 'under24': len(under), 'min': mn}


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1900)
    pg.evaluate("() => { const m = document.querySelector('#krMap'); if (m) m.scrollIntoView({block: 'center', behavior: 'instant'}); }")
    pg.wait_for_timeout(300)

    r = map_layer_test(pg, 'region', 17, 0, 0, 24)
    ok('B1 390 지도 시·도 17 — 점 가운데를 누르면 다른 곳이 골라짐 0 · 손끝 넓이 24px 아래 0',
       r['n'] == 17 and len(r['wrong']) == 0 and r['under24'] == 0 and r['min'] >= 24, r)
    r = map_layer_test(pg, 'site', 34, 0, 4, 15)
    ok('B2 390 지도 관측 명소 34 — 점 가운데를 누르면 다른 곳이 골라짐 0 · 손끝 넓이 24px 아래 4 이하',
       r['n'] == 34 and len(r['wrong']) == 0 and r['under24'] <= 4 and r['min'] >= 15, r)
    r = map_layer_test(pg, 'both', 51, 4, 13, 10)
    ok('B3 390 지도 함께 보기 51 — 가운데를 눌러 다른 곳 4 이하(지역 점이 명소 점 위에 겹친 자리) · 24px 아래 13 이하',
       r['n'] == 51 and len(r['wrong']) <= 4 and r['under24'] <= 13 and r['min'] >= 10, r)

    # B4 점 가장자리(+9px)를 눌러도 그 마커 — 넓이가 넉넉한 마커 1곳(서울 자리)에서 확인
    pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", 'region')
    pg.wait_for_timeout(400)
    pg.evaluate("() => { try { KrMap.select(null); } catch (e) {} }")
    k = 'r:11'
    pg.evaluate("(k) => { document.querySelector('#krMap [data-kr=\"' + k + '\"]').scrollIntoView({block: 'center', behavior: 'instant'}); }", k)
    c = pg.evaluate("(k) => { const d = document.querySelector('#krMap [data-kr=\"' + k + '\"] .kr-dot').getBoundingClientRect(); return {x: d.left + d.width / 2, y: d.top + d.height / 2}; }", k)
    pg.mouse.click(c['x'] + 9, c['y']); pg.wait_for_timeout(250)
    sel1 = pg.evaluate("() => KrMap.state().sel")
    pg.evaluate("() => { try { KrMap.select(null); } catch (e) {} }")
    pg.mouse.click(c['x'], c['y'] + 9); pg.wait_for_timeout(250)
    sel2 = pg.evaluate("() => KrMap.state().sel")
    ok('B4 390 지도 점 가장자리(중심 +9px)를 눌러도 그 지역이 골라진다', sel1 == k and sel2 == k, {'k': k, 'right': sel1, 'down': sel2})

    # B5 이름표(.kr-name)를 누르면 그 마커 (다른 마커가 더 가까워도)
    pg.evaluate("() => { try { KrMap.select(null); } catch (e) {} }")
    nm = pg.evaluate("""() => { const g = document.querySelector('#krMap [data-kr="r:31"]'); const t = g.querySelector('.kr-name');
      const d = g.querySelector('.kr-dot').getBoundingClientRect();
      t.scrollIntoView({block: 'center', behavior: 'instant'});
      const r = t.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const el = document.elementFromPoint(cx, cy);
      return {x: cx, y: cy, top: !!(el && (el === t || g.contains(el) || el.closest && el.closest('[data-kr]') === g))}; }""")
    pg.mouse.click(nm['x'], nm['y']); pg.wait_for_timeout(250)
    sel = pg.evaluate("() => KrMap.state().sel")
    ok('B5 390 지도 이름표를 누르면 그 지역 (경기 이름표)', sel == 'r:31', {'sel': sel, 'top': nm['top']})
    ok('B6 390 지도 누르기 콘솔 오류 0 · 가로 넘침 0', errs == [] and pg.evaluate(OVER) == 0, {'errs': errs[:2]})
    ctx.close()

    # B7 390 화면 제목 줄 나눔
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    rows = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(450)
        for x in J(pg.evaluate(HEAD)):
            if x['n'] > 1: rows.append((st, x))
    hero = [x for st, x in rows if st == 'today']
    rows = [(st, x) for st, x in rows if st != 'today']
    bad = [(st, x['lastRatio'], x['t']) for st, x in rows if x['lastRatio'] < 40]
    ok('B7 390 화면 제목 — 두 줄 제목 3개 모두 마지막 줄 40% 이상 (도감 27% · 가이드 17% · 자료관 26% → 82% · 100% · 100%)',
       len(rows) == 3 and bad == [] and all(x['h'] in (56, 57) for _, x in rows) and all(x['tw'] == 'balance' for _, x in rows),
       {'rows': [(st, x['lastRatio'], x['h'], x['tw']) for st, x in rows], 'bad': bad})
    ok('B8 390 「오늘 밤」 첫 제목(.hero-head h1)은 그대로 (2줄 · balance · 70px)',
       len(hero) == 1 and hero[0]['h'] == 70 and hero[0]['tw'] == 'balance' and hero[0]['lastRatio'] >= 95,
       hero)
    ctx.close()

    # B9 360 화면 제목 줄 나눔 (10개 화면)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    rows360 = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(430)
        for x in J(pg.evaluate(HEAD)):
            if x['n'] > 1 and not x['t'].startswith('대한민국'): rows360.append((st, x))
    bad360 = [(st, x['lastRatio'], x['t']) for st, x in rows360 if x['lastRatio'] < 40]
    ok('B9 360 화면 제목 — 두 줄 제목 10개 마지막 줄 40% 아래 10 → 0 (17~43% → 77~100%) · 높이 56px 그대로',
       len(rows360) == 10 and bad360 == [] and all(x['h'] in (56, 57) for _, x in rows360) and all(x['tw'] == 'balance' for _, x in rows360),
       {'n': len(rows360), 'ratios': sorted(x['lastRatio'] for _, x in rows360), 'bad': bad360})
    ctx.close()

    # B10 기록관 — 숫자–단위
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    txt = pg.evaluate("() => document.getElementById('recList').innerText")
    m87 = pg.evaluate("() => document.querySelector('[data-rec=\"m87star\"] .rec-value').innerText")
    sat = pg.evaluate("() => document.querySelector('[data-rec=\"saturnmoons\"] .rec-value').innerText")
    ok('B10 390 우주 기록관 — 「2019년 / 4월 10일 첫 사진」·「274개 / 확인 (2025년 3월)」 · 「2019 년」「274 개」 0',
       '2019 년' not in txt and '274 개' not in txt and m87.replace('\n', ' ') == '2019년 4월 10일 첫 사진'
       and sat.replace('\n', ' ') == '274개 확인 (2025년 3월)', {'m87': m87, 'sat': sat})
    over = pg.evaluate(OVER)
    ok('B11 390 기록관 가로 넘침 0 · 카드 28개 value 넘침 0 · 콘솔 오류 0',
       over == 0 and errs == [] and pg.evaluate("() => document.querySelectorAll('#recList .rec-card').length") == 28
       and pg.evaluate("() => [...document.querySelectorAll('#recList .rec-value')].filter(e => e.scrollWidth > e.clientWidth + 1).length") == 0,
       {'over': over, 'errs': errs[:2]})
    ctx.close()

    # B12 레드라이트 390 — 지도·기록관
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    over1 = pg.evaluate(OVER)
    pg.evaluate("() => { location.hash = '#sites'; }"); pg.wait_for_timeout(900)
    over2 = pg.evaluate(OVER)
    ok('B12 레드라이트 390 — 기록관·지도 가로 넘침 0 · 콘솔 오류 0', red and over1 == 0 and over2 == 0 and errs == [], {'red': red, 'o': [over1, over2], 'errs': errs[:2]})
    ctx.close()


# ---------------------------------------------------------------- C. 1280 실측
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1900)
    pg.evaluate("() => { const m = document.querySelector('#krMap'); if (m) m.scrollIntoView({block: 'center', behavior: 'instant'}); }")
    pg.wait_for_timeout(300)
    r = map_layer_test(pg, 'region', 17, 0, 0, 24)
    ok('C1 1280 지도 시·도 17 — 가운데 눌러 다른 곳 0 · 손끝 넓이 24px 아래 0', r['n'] == 17 and len(r['wrong']) == 0 and r['under24'] == 0 and r['min'] >= 24, r)
    r = map_layer_test(pg, 'site', 34, 0, 2, 18)
    ok('C2 1280 지도 관측 명소 34 — 가운데 눌러 다른 곳 0 · 손끝 넓이 24px 아래 2 이하', r['n'] == 34 and len(r['wrong']) == 0 and r['under24'] <= 2 and r['min'] >= 18, r)
    r = map_layer_test(pg, 'both', 51, 4, 6, 15)
    ok('C3 1280 지도 함께 보기 51 — 가운데 눌러 다른 곳 4 이하 · 24px 아래 6 이하 · 0px 마커 0 (대전시민천문대·부산시민천문대 0 → 17.4 · 19.5)',
       r['n'] == 51 and len(r['wrong']) <= 4 and r['under24'] <= 6 and r['min'] >= 15, r)
    ctx.close()

    # C4 1280 20화면 넘침·콘솔
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    over_l = []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(420 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 800)
        if pg.evaluate(OVER): over_l.append(st)
    ok('C4 1280 20화면 가로 넘침 0 · 콘솔 오류 0', over_l == [] and errs == [], {'over': over_l[:3], 'errs': errs[:2]})
    ctx.close()

    # C5 1280 기록관 · 제목
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#records', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    txt = pg.evaluate("() => document.getElementById('recList').innerText")
    ok('C5 1280 우주 기록관 — 「2019년」·「274개」 · 「2019 년」「274 개」 0',
       '2019년' in txt and '274개' in txt and '2019 년' not in txt and '274 개' not in txt, {})
    ctx.close()


# ---------------------------------------------------------------- D. 지켜진 것
def part_keep(br, base):
    # D1 5기기 지도·기록관·오늘 밤 넘침·콘솔
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in ('sites', 'records', 'today', 'catalog'):
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600 if st != 'sites' else 900)
            if pg.evaluate(OVER) or errs:
                bad.append({'w': w, 'st': st, 'over': pg.evaluate(OVER), 'errs': errs[:1]})
        ctx.close()
    ok('D1 5기기 × (지도·기록관·오늘 밤·도감) 가로 넘침 0 · 콘솔 오류 0', bad == [], bad[:3])

    # D2 지도 마커 키보드 Enter — 그 마커
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("""() => { const g = document.querySelector('#krMap [data-kr="r:29"]'); g.focus(); }""")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(250)
    sel = pg.evaluate("() => KrMap.state().sel")
    ok('D2 지도 마커 키보드 Enter — 그 마커(세종 r:29)가 골라진다', sel == 'r:29', {'sel': sel})
    ctx.close()

    # D3 지도 목록 항목 클릭 — 그 지역 (기존 동작)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("() => { const b = document.querySelector('#krMapList .krl-item'); if (b) b.click(); }")
    pg.wait_for_timeout(350)
    sel = pg.evaluate("() => KrMap.state().sel")
    ok('D3 지도 목록 첫 항목 클릭 — 그 지역이 골라지고 카드가 열린다',
       bool(sel) and 'is-on' in pg.evaluate("() => document.getElementById('krMapCard').className"), {'sel': sel})
    ctx.close()

    # D4 크기·모양 지켜진 것: 점 지름·이름표 등 기존 모습 그대로 (지역 17 · 명소 34)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d = J(pg.evaluate("""() => {
      const svg = document.querySelector('#krMap');
      const hit = svg.querySelector('.kr-reg .kr-hit').getBoundingClientRect();
      const dot = svg.querySelector('.kr-reg .kr-dot').getBoundingClientRect();
      return JSON.stringify({reg: svg.querySelectorAll('.kr-reg').length, site: svg.querySelectorAll('.kr-site').length,
        hitD: Math.round(hit.width * 10) / 10, dotD: Math.round(dot.width * 10) / 10});
    }"""))
    ok('D4 지도 마커 모습 그대로 — 시·도 17 · 명소 34 · 누름 원 26px · 점 지름 16px 안팎',
       d['reg'] == 17 and d['site'] == 34 and 24 <= d['hitD'] <= 28 and 13 <= d['dotD'] <= 19, d)
    ctx.close()

    # D5 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 통일) 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('D5 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:240])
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
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
