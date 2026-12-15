#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.169 → v3.170 — 「시간대별로 무엇을 볼까」가 한 천체에 몰리지 않게

  21시 야간 회차. 12/15 밤 계획은 한 칸에 한 시간씩 따로 1등만 뽑던 탓에
  쌍둥이자리 유성우 하나가 21~03시 일곱 칸을 채웠습니다(19·20시는 안드로메다 은하).
  이번 판에서 ① 이 밤 전체 1순위 천체는 그 천체가 가장 좋은 시각 한 칸에만
  ② 나머지 시각은 고도 20° 이상 후보 중 아직 계획에 없는 천체로
  ③ 마땅한 후보가 없을 때만 「이어서」로 잇습니다.

  A 판·소스 계약   — v3.170 · 캐시 2026-12-15.5 · 왕관/중복 방지 · 접근성 · 문구 · 단일 파일판
  B 계획 흐름      — 9칸 · 서로 다른 천체 · 반복은 「이어서」만 · 지금 칸 · 눌러 상세 열기(390)
  C 기기·레드라이트 — 1280 3열 · 360/768/1280 넘침 0 · 붉은 톤 0 · 다른 밤(12/22)도 중복 없음
  D 회귀           — 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0
  E 문구           — 관측 명소 지도 카드 「이 명소로 관측지 변경」(명소으로 → 명소로)

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3170.py
  실서버: python3 tools/test_v3170.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3170_remote' if REMOTE else 'v3170')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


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
    T.ok('A1 판 표기 v3.170 이상', _vnum(label) >= _vnum('v3.170'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.5 이상', _swnum(swv) >= _swnum('2026-12-15.5'), swv)

    T.ok('A3 README 머리말이 v3.170 이상', _vnum(readme.split('\n')[0]) >= _vnum('v3.170'),
         readme.split('\n')[0][:80])

    T.ok('A4 app.js — 밤 전체 1순위(crown) 한 칸 예약',
         'let crown = null;' in app and 'picks[crown.hi] = { item: crown.item, again: false };' in app, '')

    T.ok('A5 app.js — 이미 쓴 천체는 건너뛰고, 품질 하한(0.5)을 둠',
         'if (!used[h.pool[i].obj.id] && h.pool[i].value >= top.value * 0.5)' in app, '')

    T.ok('A6 app.js — 후보는 고도 20° 이상 우선(없을 때만 전체)',
         'const up = list.filter(function (x) { return x.pos && x.pos.hor.alt >= 20; });' in app
         and 'hours.push({ jd: jd, pool: up.length ? up : list });' in app, '')

    T.ok('A7 app.js — 같은 천체를 이을 때만 「이어서」 표시',
         'class="hour-again"' in app and 'again ?' in app, '')

    T.ok('A8 app.js — 지금 시각 칸 · 키보드로 상세 열기(role=button·tabindex·Enter)',
         'const isNow = isTonight && A.fmtClock(jd).slice(0, 2) === nowHour;' in app
         and 'class="hour-now">지금' in app
         and 'class="hour-obj" role="button" tabindex="0" data-obj="' in app
         and "if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); go(); }" in app, '')

    T.ok('A9 index.html — 시간대별 계획 문구를 사실에 맞게 다시 씀(패널 폭 45자 이하)',
         '정시마다 그 시각 가장 잘 보이는 천체' in idx and '같은 천체가 이어지면 「이어서」로 표시합니다' in idx
         and '각 시간은 정시 기준이며' not in idx, '')

    T.ok('A10 styles.css — 지금 칸·이어서 칩·달 없음 톤·레드라이트 계약',
         '.hour-cell.is-now' in cst and '.hour-now' in cst and '.hour-again' in cst
         and '.hour-moon.no-moon' in cst and 'body.red .hour-cell {' in cst, '')

    T.ok('A11 kr-map.js — 「이 명소로 관측지 변경」(명소으로 → 명소로)',
         "'명소로 관측지 변경'" in km and "'명소' : '으로" not in km, '')

    T.ok('A12 단일 파일판에도 같은 계획 계산이 들어감',
         'picks[crown.hi]' in single and 'hour-again' in single, '')

    T.ok('A13 index.html 정적 판 표기 v3.170 이상',
         any(('PARALLAX v3.%d' % n) in idx for n in range(170, 200)),
         (re.search(r'PARALLAX v3\.\d+', idx) or [None]) and
         re.search(r'PARALLAX v3\.\d+', idx).group(0))


# ------------------------------------------------------------------ 도우미
def hourly(pg):
    return json.loads(pg.evaluate("""() => {
      const out = [];
      document.querySelectorAll('#hourlyPlan .hour-cell').forEach(c => {
        const q = s => (c.querySelector(s) || {}).textContent || '';
        const o = c.querySelector('.hour-obj');
        const r = c.getBoundingClientRect();
        out.push({ time: q('.hour-time').replace('지금', '').trim(),
                   obj: q('.hour-obj').replace('이어서', '').trim(),
                   id: o ? o.getAttribute('data-obj') : '',
                   again: !!c.querySelector('.hour-again'), now: !!c.querySelector('.hour-now'),
                   meta: q('.hour-meta'), moon: q('.hour-moon'),
                   noMoon: !!c.querySelector('.hour-moon.no-moon'),
                   w: Math.round(r.width), x: Math.round(r.x), right: Math.round(r.right) });
      });
      const plan = document.querySelector('#hourlyPlan').getBoundingClientRect();
      const cs = getComputedStyle(document.querySelector('#hourlyPlan'));
      return JSON.stringify({
        cells: out, cols: cs.gridTemplateColumns.split(' ').length,
        planW: Math.round(plan.width), planR: Math.round(plan.right),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
        foot: ((document.querySelector('[data-dash=\\"hourly\\"] .panel-foot') || {}).textContent || '').trim(),
        note: ((document.querySelector('[data-dash=\\\"hourly\\\"] .panel-note') || {}).textContent || '').trim() });
    }"""))


def set_night(pg, date):
    pg.evaluate("""(d) => {
      const i = document.getElementById('dateInput'); i.value = d;
      i.dispatchEvent(new Event('change', { bubbles: true }));
    }""", date)
    pg.wait_for_timeout(900)


def dup_report(cells):
    """천체별 칸 수 · 「이어서」가 아닌 중복이 있는지."""
    counts, unflagged = {}, []
    for c in cells:
        counts[c['id']] = counts.get(c['id'], 0) + 1
    seen = set()
    for c in cells:
        if c['id'] in seen and not c['again']:
            unflagged.append(c['obj'])
        seen.add(c['id'])
    return counts, unflagged


# ----------------------------------------------------------------------- B 계획 흐름
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2400)

    d = hourly(pg)
    cells = d['cells']
    counts, unflagged = dup_report(cells)
    distinct = len(counts)

    def seq_ok(times):
        if len(times) < 2:
            return True
        hs = [int(t[:2]) for t in times]
        for a, b in zip(hs, hs[1:]):
            if ((b - a) % 24) != 1:
                return False
        return True

    T.ok('B1 오늘 밤 계획이 6칸 이상 · 한 시간 간격', len(cells) >= 6 and seq_ok([c['time'] for c in cells]),
         {'n': len(cells), 'times': [c['time'] for c in cells]})
    T.ok('B2 「이어서」가 아닌 중복 천체 0 — 한 천체가 밤을 독차지하지 않음',
         not unflagged, {'unflagged': unflagged, 'counts': counts})
    T.ok('B3 서로 다른 천체가 6종 이상', distinct >= 6, counts)
    T.ok('B4 「이어서」로 잇는 칸은 2칸 이하', sum(1 for c in cells if c['again']) <= 2,
         [c['obj'] for c in cells if c['again']])
    T.ok('B5 이 밤 전체 1순위(유성우)가 계획에 한 번 들어 있음',
         sum(1 for c in cells if '유성우' in c['obj']) == 1,
         [(c['time'], c['obj']) for c in cells])
    T.ok('B6 칸마다 방향·고도·등급이 함께 읽힘',
         all(re.search(r'[동서남북].*\d+°', c['meta']) and '등' in c['meta'] for c in cells),
         [c['meta'] for c in cells][:3])
    T.ok('B7 칸마다 달 상태(달 떠 있음/달 없음)', all(('달 떠 있음' in c['moon']) or ('달 없음' in c['moon'])
                                            for c in cells), [c['moon'] for c in cells][:3])
    T.ok('B8 계획 폭이 화면 안 · 가로 넘침 0', d['over'] == 0 and all(c['right'] <= 390 for c in cells),
         {'over': d['over'], 'right': max(c['right'] for c in cells)})
    T.ok('B9 안내문이 바뀐 동작을 말함(「이어서」)', '이어서' in d['foot'] and len(d['foot']) <= 60, d['foot'])
    pg.screenshot(path=str(SHOT / ('%sm390_hourly_plan.png' % ('r_' if REMOTE else ''))), full_page=False)

    # 지금 시각 칸
    now = pg.evaluate("() => { const d = new Date(); return String(d.getHours()).padStart(2,'0'); }")
    now_cells = [c for c in cells if c['now']]
    in_range = any(c['time'].startswith(now) for c in cells)
    T.ok('B10 「지금」 칸은 지금 시각 한 칸에만(밤 시간 안일 때)',
         (in_range and len(now_cells) == 1 and now_cells[0]['time'].startswith(now))
         or (not in_range and not now_cells),
         {'now': now, 'badges': [c['time'] for c in now_cells]})

    # 눌러 상세 열기
    first = cells[0]
    pg.evaluate("() => document.querySelector('#hourlyPlan .hour-obj').click()")
    pg.wait_for_timeout(700)
    m = pg.evaluate("""() => { const m = document.getElementById('modal');
      return JSON.stringify({ open: !m.hidden, title: ((document.getElementById('modalTitle')||{}).textContent||'').trim() }); }""")
    m = json.loads(m)
    T.ok('B11 칸의 천체를 누르면 그 천체 상세가 열림', m['open'] and m['title'] == first['obj'],
         {'clicked': first['obj'], 'modal': m})
    pg.screenshot(path=str(SHOT / ('%sm390_hourly_detail.png' % ('r_' if REMOTE else ''))))
    pg.evaluate("() => document.getElementById('modalClose').click()")
    pg.wait_for_timeout(400)

    # 키보드
    kb = pg.evaluate("""() => { const el = document.querySelector('#hourlyPlan .hour-obj');
      el.focus(); return document.activeElement === el; }""")
    pg.keyboard.press('Enter')
    pg.wait_for_timeout(650)
    m2 = json.loads(pg.evaluate("""() => { const m = document.getElementById('modal');
      return JSON.stringify({ open: !m.hidden, title: ((document.getElementById('modalTitle')||{}).textContent||'').trim() }); }"""))
    T.ok('B12 키보드(Enter)로도 상세가 열림', kb and m2['open'] and m2['title'] == first['obj'], m2)
    pg.evaluate("() => { const c = document.getElementById('modalClose'); if (c) c.click(); }")
    pg.wait_for_timeout(300)

    T.ok('B13 계획 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# --------------------------------------------------------- C 기기·레드라이트·다른 밤
def part_c(br, base):
    # 1280 데스크톱 — 3열·넘침 0
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2200)
    d = hourly(pg)
    T.ok('C1 1280 — 계획이 3열 · 가로 넘침 0 · 칸 폭 고름',
         d['cols'] == 3 and d['over'] == 0 and len(set(c['w'] for c in d['cells'])) == 1,
         {'cols': d['cols'], 'over': d['over'], 'w': [c['w'] for c in d['cells']][:3]})
    pg.screenshot(path=str(SHOT / ('%sd1280_hourly_plan.png' % ('r_' if REMOTE else ''))))
    ctx.close()

    # 360·768 — 넘침 0
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (768, 1024, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2000)
        d = hourly(pg)
        T.ok('C2 %d폭 — 계획 가로 넘침 0 · 칸이 화면 안' % w,
             d['over'] == 0 and all(c['right'] <= w for c in d['cells']),
             {'over': d['over'], 'right': max(c['right'] for c in d['cells'])})
        ctx.close()

    # 레드라이트
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2200)
    pg.evaluate("() => document.body.classList.add('red')")
    pg.wait_for_timeout(400)
    red = json.loads(pg.evaluate("""() => {
      const cell = document.querySelector('#hourlyPlan .hour-cell');
      const now = document.querySelector('#hourlyPlan .hour-now') || cell.querySelector('.hour-time');
      const moon = document.querySelector('#hourlyPlan .hour-moon.no-moon') || document.querySelector('#hourlyPlan .hour-moon');
      const px = e => { const c = getComputedStyle(e);
        return {bg: c.backgroundColor, fg: c.color, img: c.backgroundImage.slice(0, 200), bd: c.borderColor,
                be: getComputedStyle(e, '::before').backgroundImage.slice(0, 160)}; };
      return JSON.stringify({cell: px(cell), time: px(document.querySelector('#hourlyPlan .hour-time')),
                             pill: px(now), moon: px(moon)});
    }"""))

    def no_blue(c):
        return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))

    T.ok('C3 레드라이트 — 계획 칸·시각·달 문구에 파란 우세 면/글자 0',
         no_blue(red['cell']['img']) and no_blue(red['cell']['be']) and no_blue(red['time']['fg'])
         and no_blue(red['moon']['fg']) and no_blue(red['cell']['bd']), red['cell'])
    pg.screenshot(path=str(SHOT / ('%sm390_hourly_red.png' % ('r_' if REMOTE else ''))))
    pg.evaluate("() => document.body.classList.remove('red')")

    # 다른 밤(12/22 작은곰자리 유성우 극대) — 중복 없음
    set_night(pg, '2026-12-22')
    d = hourly(pg)
    counts, unflagged = dup_report(d['cells'])
    T.ok('C4 12/22 (유성우 극대일)에도 「이어서」가 아닌 중복 0 · 6종 이상',
         not unflagged and len(counts) >= 6, {'counts': counts, 'unflagged': unflagged})
    T.ok('C5 12/22 계획도 화면 안 · 6칸 이상', len(d['cells']) >= 6 and d['over'] == 0,
         {'n': len(d['cells']), 'over': d['over']})
    pg.screenshot(path=str(SHOT / ('%sm390_hourly_1222.png' % ('r_' if REMOTE else ''))))
    T.ok('C6 밤을 바꿔도 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ E 문구
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(3000)
    pg.evaluate("""() => { const b = [...document.querySelectorAll('[data-kr-layer="site"]')][0]; if (b) b.click(); }""")
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { const g = document.querySelector('#krMap .kr-site');
      if (g) g.dispatchEvent(new MouseEvent('click', { bubbles: true })); }""")
    pg.wait_for_timeout(900)
    card = pg.evaluate("() => ((document.getElementById('krMapCard') || {}).innerText || '')")
    T.ok('E1 명소 카드 버튼이 「이 명소로 관측지 변경」(명소으로 아님)',
         '이 명소로 관측지 변경' in card and '명소으로' not in card, card[:200].replace('\n', ' | '))
    T.ok('E2 명소 카드 조작 중 콘솔 오류 0', not errs, errs[:3])
    pg.screenshot(path=str(SHOT / ('%sm390_site_card.png' % ('r_' if REMOTE else ''))))
    ctx.close()


# ----------------------------------------------------------------------- D 회귀
def part_d(br, base):
    over, errs_all = {}, {}
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                              (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        for v in VIEWS:
            pg.evaluate("(h) => { location.hash = '#' + h; }", v)
            pg.wait_for_timeout(560 if v not in ('live', 'skymap', 'sites') else 1400)
            o = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
            if o:
                over[(w, v)] = o
        if errs:
            errs_all[w] = errs[:3]
        ctx.close()
    T.ok('D1 20화면 × 5기기 가로 넘침 0', not over, over)
    T.ok('D2 20화면 × 5기기 콘솔 오류 0', not errs_all, errs_all)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        try:
            part_a()
        except Exception as e:
            T.ok('part_a 실행', False, str(e)[:300])
        for fn in (part_b, part_c, part_e, part_d):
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
