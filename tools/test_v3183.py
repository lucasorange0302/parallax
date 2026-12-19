#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.182 → v3.183 — 「숫자는 한 자리에, 빈칸에는 이름을」

  23시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는
  **표와 카드의 숫자가 서는 자리**와 **이름 없이 찍히던 「—」**를 하나씩 재어 손봤습니다.

    ① 넓은 화면 행성 표 — 숫자 6칸(등급·고도·방위·시지름·출·남중·몰)을 오른쪽 정렬
       (v3.182: 칸마다 값의 오른쪽 끝이 463/466 · 528/529/535 · 603/617 · 691/698 로 어긋남)
    ② 지평선 아래 고도 「—」 → 「지평선↓」 (좁은 화면 카드와 같은 낱말)
    ③ 관측 배지 폭 54px 로 통일(54/42 → 54/54) · 관측·찾기 칸 가운데 정렬
    ④ 도감 대표 카드·상세 창 — 별자리가 없는 천체(태양·달)의 이름 없는 「—」 삭제
    ⑤ 구름 구간 범례의 경계값 중복(0–25/25–50/50–85/85 이상) → 실제 판정과 같은 구간

  A 판·소스 계약   B 1280 표 실측   C 폭별(360·390·402·768·1024·1280)   D 카드·범례   E 전수

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3183.py
  실서버: python3 tools/test_v3183.py https://parallax-kr.vercel.app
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
DEVICES = [(360, 800, True), (390, 844, True), (402, 874, True),
           (768, 1024, False), (1024, 768, False), (1280, 800, False)]

CELLS = r"""() => {
  const t = document.querySelector('#planetTable');
  const rows = [...t.querySelectorAll('tbody tr')];
  const cols = {};
  rows.forEach(r => {
    [...r.children].forEach((td, i) => {
      const cs = getComputedStyle(td);
      const range = document.createRange();
      range.selectNodeContents(td);
      const rb = range.getBoundingClientRect();
      const b = td.getBoundingClientRect();
      (cols[i] = cols[i] || []).push({right: Math.round(rb.right), left: Math.round(b.left),
        w: Math.round(b.width), align: cs.textAlign, txt: td.innerText.replace(/\s+/g, ' ').trim()});
    });
  });
  const badges = [...t.querySelectorAll('tbody .badge')].map(b => {
    const r = b.getBoundingClientRect();
    return {l: Math.round(r.left), w: Math.round(r.width), t: b.textContent.trim()};
  });
  const de = document.documentElement;
  return JSON.stringify({cols, badges, rows: rows.length,
    over: Math.max(0, de.scrollWidth - de.clientWidth),
    tableW: Math.round(t.getBoundingClientRect().width)});
}"""


def cells(pg):
    return json.loads(pg.evaluate(CELLS))


def set_time(pg, hhmm='23:00'):
    pg.evaluate("""() => {
      const t = document.querySelector('#timeInput');
      if (t) { t.value = '23:00'; t.dispatchEvent(new Event('change', {bubbles: true})); }
    }""")
    pg.wait_for_timeout(700)


# ------------------------------------------------------------------ A 판·소스
def part_a():
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.183 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 183), label)
    T.ok('A2 sw.js 캐시 2026-12-17.7 이상',
         bool(re.search(r"var VERSION = '(2026-12-17\.(?:[7-9]|1\d)|2026-12-1[89]\.\d+|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 표 숫자 칸 오른쪽 정렬 규칙(2~8열 · ≥561px)',
         re.search(r'@media \(min-width: 561px\) \{\s*#planetTable th:nth-child\(n\+2\):nth-child\(-n\+8\),\s*'
                   r'#planetTable td:nth-child\(n\+2\):nth-child\(-n\+8\) \{ text-align: right; \}', css) is not None, '')
    T.ok('A4 관측 배지 폭 54 · 관측·찾기 가운데',
         '#planetTable td:nth-child(9) .badge { min-width: 54px; text-align: center; }' in css
         and '#planetTable th:nth-child(9), #planetTable th:nth-child(10),\n  #planetTable td:nth-child(9), #planetTable td:nth-child(10) { text-align: center; }' in css, '')
    T.ok('A5 app.js — 지평선 아래는 표·카드 모두 「지평선↓」',
         "(hor.alt > 0 ? Math.round(hor.alt) + '°' : '지평선↓')" in app
         and '<span class="pd">—</span>' not in app, '')
    T.ok('A6 app.js — 별자리 없는 천체(태양·달)의 빈 칸은 그리지 않음',
         "(o.con && o.con !== '—' ? '<span><b>' + esc(o.con) + '</b></span>' : '')" in app
         and "(o.con && o.con !== '—' ? ' · ' + esc(o.con) : '')" in app, '')
    T.ok('A7 index.html — 구름 구간 범례가 경계값을 두 번 말하지 않음',
         '맑음 25% 이하' in idx and '조금 26–50%' in idx and '구름 많음 51–85%' in idx and '흐림 85% 초과' in idx
         and '맑음 0–25%' not in idx, '')
    T.ok('A8 data.js — 유성우 이름 「우르시드」(IMO 달력의 Ursids)',
         '작은곰자리(우르시드)' in data and '움브리드' not in data, '')
    T.ok('A9 단일 파일판 인라인 CSS 에도 같은 표 규칙',
         '#planetTable td:nth-child(n+2):nth-child(-n+8) { text-align: right; }' in single
         and '#planetTable td:nth-child(9) .badge { min-width: 54px; text-align: center; }' in single, '')
    # v3.184 — 맨 위 회차가 새 판으로 바뀌어, 이 판의 기록이 README 위쪽에 남아 있는지로 고정합니다.
    # v3.190 — 회차가 쌓여 README 위쪽 창(20,000자)을 넘어선 기록도 남아 있는지로 확인합니다.
    T.ok('A10 README 에 v3.183 회차 기록이 남아 있음',
         '## 2026-12-17 23시' in readme and '「v3.183」' in readme, readme[:60])
    # v3.187 — 회차가 쌓여 창(2000자)을 넘어선 기록도 남아 있는지로 확인합니다.
    T.ok('A11 공지 기록에 3.183 이 남아 있음', '"v": "3.183"' in notices, notices[:120])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A12 %s 표기 v3.183' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.183|3\.18[4-9]|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 1280 표 실측
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1600)
    T.ok('B0 1280 콘솔 오류 0', not errs, errs[:2])
    pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(500)
    d = cells(pg)
    T.ok('B1 행 7개 · 가로 넘침 0', d['rows'] == 7 and d['over'] == 0, (d['rows'], d['over']))
    # 숫자 칸(2~8열, 0부터 세면 1~7) — 값의 오른쪽 끝이 한 줄
    bad = []
    for i in range(1, 8):
        v = d['cols'][str(i)]
        rights = sorted({x['right'] for x in v})
        if v[0]['align'] != 'right' or len(rights) != 1:
            bad.append((i, v[0]['align'], rights, [x['txt'] for x in v]))
    T.ok('B2 숫자 6칸(등급·고도·방위·시지름·출·남중·몰) — 오른쪽 정렬 · 값의 오른쪽 끝 한 줄', not bad, bad[:2])
    T.ok('B3 머리글도 같은 쪽(2~8열 오른쪽)',
         all(json.loads(pg.evaluate(
             "i => JSON.stringify(getComputedStyle(document.querySelectorAll('#planetTable thead th')[i]).textAlign)", i)) == 'right'
             for i in range(1, 8)), '')
    T.ok('B4 지평선 아래 행은 「지평선↓」(「—」 아님)',
         any(x['txt'] == '지평선↓' for x in d['cols']['2']) and not any(x['txt'] == '—' for x in d['cols']['2']),
         [x['txt'] for x in d['cols']['2']])
    T.ok('B5 관측 배지 7개 같은 폭(54) · 왼쪽 끝 같음',
         len({b['w'] for b in d['badges']}) == 1 and len({b['l'] for b in d['badges']}) == 1 and d['badges'][0]['w'] == 54,
         d['badges'])
    T.ok('B6 관측·찾기 칸 가운데 정렬',
         d['cols']['8'][0]['align'] == 'center' and d['cols']['9'][0]['align'] == 'center',
         (d['cols']['8'][0]['align'], d['cols']['9'][0]['align']))
    T.ok('B7 표가 패널 안에 그대로(폭 960 이하)', d['tableW'] <= 960, d['tableW'])
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(1200)
        T.ok('C%d 콘솔 오류 0' % w, not errs, errs[:2])
        pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
        pg.wait_for_timeout(400)
        d = cells(pg)
        T.ok('C%d 가로 넘침 0' % w, d['over'] == 0, d['over'])
        if w <= 560:
            # 카드판 — 라벨·값이 붙은 왼쪽 정렬 그대로, 시지름은 숨김
            first = d['cols']
            T.ok('C%d 카드판 그대로(고도·방위·출 왼쪽 정렬 · 지평선↓)' % w,
                 first['2'][0]['align'] == 'start' and first['2'][0]['txt'] == '지평선↓'
                 and first['3'][0]['txt'] == '—', [first['2'][0], first['3'][0]])
        else:
            rights = {i: sorted({x['right'] for x in d['cols'][str(i)]}) for i in range(1, 8)}
            T.ok('C%d 표판 숫자 오른쪽 정렬 한 줄' % w, all(len(v) == 1 for v in rights.values()), rights)
            T.ok('C%d 관측 배지 같은 폭' % w, len({b['w'] for b in d['badges']}) == 1, d['badges'][:3])
        ctx.close()


# ------------------------------------------------------------------ D 카드·범례
def part_d(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(1800)
    d = json.loads(pg.evaluate("""() => {
      const cards = [...document.querySelectorAll('#catalog .obj-card')];
      const metas = cards.map(c => (c.querySelector('.obj-meta') || {innerText: ''}).innerText);
      const sun = cards.find(c => c.querySelector('.obj-name') && c.querySelector('.obj-name').textContent.trim() === '태양');
      return JSON.stringify({
        n: cards.length,
        bare: metas.filter(t => t.split(/\\s+/).includes('—')).length,
        sunMeta: sun ? sun.querySelector('.obj-meta').innerText.replace(/\\s+/g, ' ').trim() : null,
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
      });
    }"""))
    T.ok('D1 도감 대표 카드 24장 — 이름 없는 「—」 0', d['n'] == 24 and d['bare'] == 0, (d['n'], d['bare']))
    T.ok('D2 태양 카드 — 등급·거리 두 칸만(빈 별자리 칸 없음)',
         d['sunMeta'] and d['sunMeta'].startswith('등급') and '거리' in d['sunMeta'] and '—' not in d['sunMeta'], d['sunMeta'])
    T.ok('D3 도감 390 가로 넘침 0', d['over'] == 0, d['over'])

    # 상세 창 — 태양 · 달
    for nm in ('태양', '달'):
        pg.evaluate("""nm => {
          const c = [...document.querySelectorAll('#catalog .obj-card')]
            .find(x => x.querySelector('.obj-name') && x.querySelector('.obj-name').textContent.trim() === nm);
          if (c) c.click();
        }""", nm)
        pg.wait_for_timeout(700)
        sub = pg.evaluate("() => { const s = document.querySelector('#modalBody .md-sub'); return s ? s.textContent : null; }")
        T.ok('D4 %s 상세 창 — 「· —」 없이 종류까지' % nm, sub is not None and '—' not in sub and sub.count('·') == 1, sub)
        pg.evaluate("() => { const x = document.querySelector('#modalClose, .md-close, [data-close]'); if (x) x.click(); }")
        pg.wait_for_timeout(500)

    pg.evaluate("location.hash = '#today'")
    pg.wait_for_timeout(1400)
    leg = pg.evaluate("() => (document.querySelector('#cloudLegend') || {innerText: ''}).innerText")
    T.ok('D5 구름 범례 — 25% 이하/26–50/51–85/85% 초과 (경계 한 번만)',
         '맑음 25% 이하' in leg and '조금 26–50%' in leg and '구름 많음 51–85%' in leg and '흐림 85% 초과' in leg, leg[:120])
    T.ok('D6 390 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br):
    problems = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(420)
            d = json.loads(pg.evaluate("""() => {
              const de = document.documentElement;
              const broken = [];
              document.querySelectorAll('img').forEach(im => {
                const r = im.getBoundingClientRect();
                if (r.width < 2 || r.height < 2) return;
                if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 60));
              });
              return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), broken});
            }"""))
            if d['over'] > 0 or d['broken']:
                problems.append((w, st, d['over'], d['broken'][:1]))
        if errs:
            problems.append((w, 'console', 0, errs[:1]))
        ctx.close()
    T.ok('E1 20화면 × 5기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not problems, problems[:4])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    globals()['BASE'] = base
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br)
            part_c(br)
            part_d(br)
            part_e(br)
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
