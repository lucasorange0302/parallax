#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.170 → v3.171 — 휴대폰 행성표 카드화 + 「관측」을 실제 어두운 시간으로

  23시 야간 회차. 「오늘 밤 행성」 표를 실브라우저(390)로 열어 보니 표 폭이 560px 라
  **「관측」 배지와 🎯 찾기가 화면 오른쪽 밖**에 있었습니다(관측 열 끝 515px · 찾기 575px,
  보이는 폭 360px). 가로로 밀 수 있다는 안내도 없었습니다.
  또 「관측」 판정은 출 시각의 시간대만 보고 「새벽」이라 적어서, 12/15 밤 수성처럼
  07:00에 떠서 16:32에 지는(어두운 시간 18:49~06:06에는 한 번도 지평선 위로 오지 않는)
  행성이 「새벽」으로 보였습니다.

  A 판·소스 계약   — v3.171 · 캐시 2026-12-15.6 · 어두운 시간 표본 · 판정 순서 · 카드 규칙 · 단일 파일판
  B 모바일 카드    — 390/360: 가로 스크롤 없음 · 관측·찾기가 화면 안 · 판정 근거 줄 · 눌러 라이브로
  C 판정 정확성    — 12/15 밤 수성 「어려움」(예전 「새벽」) · 금성 「새벽」 · 토성 「좋음」 · 근거 문구
  D 넓은 화면      — 1280/1024/768: 표 그대로 · 「지평선↓」은 카드에서만 · 가로 스크롤 없음
  E 레드라이트·회귀 — 카드에 파란 우세 0 · 20화면 × 5기기 넘침 0 · 콘솔 오류 0

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3171.py
  실서버: python3 tools/test_v3171.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3171_remote' if REMOTE else 'v3171')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


BOARD = r"""() => {
  const t = document.getElementById('planetTable');
  const sc = t.closest('.table-scroll');
  const rows = [...t.querySelectorAll('tbody tr')].map(tr => {
    const c = [...tr.children];
    const g = el => { const r = el.getBoundingClientRect(); return {x: Math.round(r.x), r: Math.round(r.right),
      w: Math.round(r.width), h: Math.round(r.height), d: getComputedStyle(el).display}; };
    return {cells: c.map(td => td.textContent.trim()),
            name: c[0].textContent.trim(), badge: c[8].textContent.trim(),
            aim: g(c[9]), badgeBox: g(c[8]), note: tr.getAttribute('data-note') || '',
            show: {si: getComputedStyle(c[4]).display, pm: getComputedStyle(c[2].querySelector('.pm') || c[2]).display,
                   pd: getComputedStyle(c[2].querySelector('.pd') || c[2]).display},
            row: g(tr)};
  });
  return JSON.stringify({
    rows: rows, vw: innerWidth,
    scW: Math.round(sc.clientWidth), scrollW: sc.scrollWidth,
    cuts: sc.scrollWidth > sc.clientWidth + 1,
    thead: getComputedStyle(t.querySelector('thead')).display,
    trDisplay: getComputedStyle(rows.length ? t.querySelector('tbody tr') : t).display,
    cols: getComputedStyle(t.querySelector('tbody tr')).gridTemplateColumns,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def board(pg):
    return json.loads(pg.evaluate(BOARD))


def set_night(pg, date, time='23:00'):
    pg.evaluate("""(a) => {
      const d = document.getElementById('dateInput'); d.value = a[0];
      d.dispatchEvent(new Event('change', { bubbles: true }));
      const t = document.getElementById('timeInput'); t.value = a[1];
      t.dispatchEvent(new Event('change', { bubbles: true }));
    }""", [date, time])
    pg.wait_for_timeout(1100)


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    cst = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.171 이상', _vnum(label) >= _vnum('v3.171'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.6 이상', _swnum(swv) >= _swnum('2026-12-15.6'), swv)

    T.ok('A3 README 머리말이 v3.171 이상', _vnum(readme.split('\n')[0]) >= _vnum('v3.171'),
         readme.split('\n')[0][:90])

    T.ok('A4 app.js — 어두운 시간 5분 표본으로 행성 고도를 훑는 함수',
         'function planetNightWindows(c)' in app
         and 'const step = 5 / 1440;' in app
         and 'A.altitudeOf(p.key, jd, state.site.lat, state.site.lon)' in app, '')

    T.ok('A5 app.js — 판정 순서: 관측 불가 → 낮 → 좋음 → 낮음 → 어두운 시간 → 박명 → 어려움',
         "if (ni.neverUp) {" in app and "vis = '낮'" in app and "vis = '좋음'" in app
         and "else if (darkMin >= 30) {" in app and "else if (twiMin >= 20) {" in app
         and "vis = '박명'" in app and "vis = '어려움'" in app, '')

    T.ok('A6 app.js — 「새벽·밤중·초저녁」은 출 시각이 아니라 **가장 좋은 시각**으로',
         'function darkSlotName(jd)' in app and 'darkSlotName(w.bestJd)' in app
         and 'riseHour' not in app, '')

    T.ok('A7 app.js — 카드용 data-l · data-note · 지평선 아래는 「지평선↓」',
         'data-l="등급"' in app and 'data-l="남중"' in app and "data-note=\"" in app
         and "(hor.alt > 0 ? Math.round(hor.alt) + '°' : '지평선↓')" in app, '')
    # v3.183 — 표·카드가 같은 낱말(「지평선↓」)을 쓰게 되어 pm/pd 두 겹 표기 검사를 새 표기로 옮겼습니다.

    T.ok('A8 index.html — 행성표에 planet-scroll(카드 전환용) 클래스',
         'class="table-scroll planet-scroll"' in idx, '')

    T.ok('A9 styles.css — 좁은 화면 카드 규칙(그리드·thead 숨김·시지름 숨김·레드라이트)',
         '#planetTable { display: block; min-width: 0;' in cst
         and '#planetTable thead { display: none; }' in cst
         and '#planetTable td:nth-child(5) { display: none; }' in cst
         and 'body.red #planetTable tr {' in cst, '')

    T.ok('A10 단일 파일판에도 같은 판정·카드가 들어감',
         'function planetNightWindows(c)' in single and 'planet-scroll' in single
         and 'data-note="' in single, '')


# ------------------------------------------------------------------ B 모바일 카드
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    set_night(pg, '2026-12-15')
    pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(700)
    d = board(pg)
    pg.screenshot(path=str(SHOT / ('%sm390_planet_cards.png' % ('r_' if REMOTE else ''))))

    T.ok('B1 390 — 7행 · 표 머리 숨김 · 행이 카드 그리드',
         len(d['rows']) == 7 and d['thead'] == 'none' and d['trDisplay'] == 'grid', d['thead'])
    T.ok('B2 390 — 표 가로 스크롤 없음(관측·찾기까지 한 화면)',
         not d['cuts'] and d['scW'] == d['scrollW'] and d['over'] == 0,
         {'scW': d['scW'], 'scrollW': d['scrollW'], 'over': d['over']})
    T.ok('B3 390 — 관측 배지가 화면 안',
         all(r['badgeBox']['r'] <= d['vw'] and r['badgeBox']['w'] > 20 for r in d['rows']),
         [r['badgeBox'] for r in d['rows']][:3])
    T.ok('B4 390 — 🎯 찾기 버튼이 화면 안 · 30px 이상',
         all(r['aim']['r'] <= d['vw'] and r['aim']['w'] >= 30 and r['aim']['h'] >= 30 for r in d['rows']),
         [r['aim'] for r in d['rows']][:3])
    T.ok('B5 390 — 행마다 판정 근거(data-note)가 있거나 「좋음/낮음」이다',
         all(r['note'] or r['badge'] in ('좋음', '낮음') for r in d['rows']),
         [(r['name'], r['badge'], r['note'][:40]) for r in d['rows']])

    # 카드에서 시지름은 숨기고, 고도는 「지평선↓」로 보입니다
    below = [r for r in d['rows'] if r['cells'][2].startswith('지평선')]
    # v3.183 — 표도 같은 낱말을 써서 pm/pd 두 겹 표기는 사라졌습니다(카드에서도 「지평선↓」 한 번).
    T.ok('B6 390 — 지평선 아래 행은 「지평선↓」로 보이고 시지름은 숨김',
         bool(below) and all('지평선↓' in r['cells'][2] for r in below)
         and all(r['show']['si'] == 'none' for r in d['rows']),
         {'below': [r['name'] for r in below], 'cell': below[0]['cells'][2] if below else None})

    # 🎯 를 누르면 라이브 하늘로 넘어가 그 행성을 가리킵니다
    pg.evaluate("() => { const b = document.querySelector('#planetTable [data-aim-planet=\"saturn\"]'); b.click(); }")
    pg.wait_for_timeout(1800)
    r = pg.evaluate("""() => ({hash: location.hash,
      live: !document.querySelector('section[data-view="live"]').hidden,
      guide: (document.getElementById('liveGuideName') || {}).textContent || '',
      insp: ((document.getElementById('liveCenterCard') || {}).textContent || '').slice(0, 40)})""")
    T.ok('B7 카드의 🎯 를 누르면 라이브 하늘로 넘어가 그 행성을 가리킨다',
         r['hash'] == '#live' and r['live'] and '토성' in (r['guide'] + r['insp']),
         r)
    pg.screenshot(path=str(SHOT / ('%sm390_planet_aim.png' % ('r_' if REMOTE else ''))))
    T.ok('B8 390 카드 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 360 — 가장 좁은 화면에서도 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    set_night(pg, '2026-12-15')
    pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(700)
    d = board(pg)
    T.ok('B9 360 — 넘침 0 · 배지·찾기가 화면 안',
         not d['cuts'] and d['over'] == 0 and all(r['aim']['r'] <= 360 and r['badgeBox']['r'] <= 360
                                                  for r in d['rows']),
         {'cuts': d['cuts'], 'over': d['over'], 'aim': max(r['aim']['r'] for r in d['rows'])})
    pg.screenshot(path=str(SHOT / ('%sm360_planet_cards.png' % ('r_' if REMOTE else ''))))
    T.ok('B10 360 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ C 판정 정확성
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    set_night(pg, '2026-12-15')
    d = board(pg)
    by = {r['name']: r for r in d['rows']}
    su, geum, hwa, mok, to = by['수성'], by['금성'], by['화성'], by['목성'], by['토성']

    T.ok('C1 수성 — 12/15 밤 「어려움」(07:00 출·16:32 몰, 어두운 시간에는 지평선 아래)',
         su['badge'] == '어려움' and '출 07:00' in su['note'] and '16:32' in su['note'],
         {'badge': su['badge'], 'note': su['note']})
    T.ok('C2 수성 — 예전처럼 「새벽」으로 적히지 않는다', su['badge'] != '새벽', su['badge'])
    T.ok('C3 금성 — 어두운 시간에 보이는 새벽 행성',
         geum['badge'] == '새벽' and '어두운 시간 중 가장 좋은 때' in geum['note'],
         {'badge': geum['badge'], 'note': geum['note']})
    T.ok('C4 화성 — 지금(23시) 낮지만 가장 좋은 시각은 새벽',
         hwa['badge'] == '새벽' and re.search(r'고도 \d+°', hwa['note']) is not None,
         {'badge': hwa['badge'], 'note': hwa['note']})
    T.ok('C5 목성 — 지금 고도 8~20° 구간은 「낮음」', mok['badge'] == '낮음', mok['badge'])
    T.ok('C6 토성 — 지금 고도 20° 이상은 「좋음」', to['badge'] == '좋음', to['badge'])

    # 판정마다 근거 문구가 붙는다 (좋음·낮음은 지금 값이 근거)
    timed = [r for r in d['rows'] if r['badge'] in ('새벽', '밤중', '초저녁')]
    T.ok('C7 「새벽·밤중·초저녁」에는 가장 좋은 시각과 고도가 붙는다',
         bool(timed) and all(re.search(r'어두운 시간 중 가장 좋은 때 \d\d:\d\d · 고도 \d+°', r['note'])
                             for r in timed),
         [(r['name'], r['note']) for r in timed])

    # 다른 밤(12/22)도 같은 규칙으로 판정 — 수성은 여전히 어두운 시간에 없다
    set_night(pg, '2026-12-22')
    d2 = board(pg)
    by2 = {r['name']: r for r in d2['rows']}
    T.ok('C8 12/22 밤 — 7행 그대로 · 판정이 모두 있고 「어려움」은 근거를 갖는다',
         len(d2['rows']) == 7 and all(r['badge'] for r in d2['rows'])
         and all('어두운 시간' in r['note'] or '지평선' in r['note']
                 for r in d2['rows'] if r['badge'] == '어려움'),
         [(r['name'], r['badge']) for r in d2['rows']])
    T.ok('C9 밤을 바꿔도 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ D 넓은 화면
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    set_night(pg, '2026-12-15')
    pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(600)
    d = board(pg)
    pg.screenshot(path=str(SHOT / ('%sd1280_planet_table.png' % ('r_' if REMOTE else ''))))
    T.ok('D1 1280 — 표 그대로(머리 보임 · 행은 table-row · 10열)',
         d['thead'] == 'table-header-group' and d['trDisplay'] == 'table-row'
         and all(len(r['cells']) == 10 for r in d['rows']), {'thead': d['thead'], 'tr': d['trDisplay']})
    below = [r for r in d['rows'] if '지평선' in r['cells'][2]]
    T.ok('D2 1280 — 지평선 아래도 「지평선↓」 하나(카드와 같은 낱말 · 「—」 아님)',
         all(r['cells'][2].strip() == '지평선↓' for r in below),
         [r['cells'][2] for r in below][:2])
    T.ok('D3 1280 — 관측·찾기 열이 화면 안',
         all(r['aim']['r'] <= 1280 and r['badgeBox']['r'] <= 1280 for r in d['rows']), '')
    T.ok('D4 1280 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    for (w, h) in [(768, 1024), (1024, 768)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        set_night(pg, '2026-12-15')
        pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
        pg.wait_for_timeout(600)
        d = board(pg)
        T.ok('D5 %d폭 — 표에 가로 스크롤 없음 · 관측·찾기 보임' % w,
             not d['cuts'] and all(r['aim']['r'] <= w for r in d['rows']),
             {'cuts': d['cuts'], 'scW': d['scW'], 'scrollW': d['scrollW']})
        if w == 768:
            pg.screenshot(path=str(SHOT / ('%st768_planet_table.png' % ('r_' if REMOTE else ''))))
        T.ok('D6 %d폭 콘솔 오류 0' % w, not errs, errs[:3])
        ctx.close()


# ------------------------------------------------------- E 레드라이트·전수 회귀
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    set_night(pg, '2026-12-15')
    pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b) b.click(); }")
    pg.wait_for_timeout(1000)
    pg.evaluate("() => document.getElementById('planetTable').scrollIntoView({block: 'center'})")
    pg.wait_for_timeout(500)
    red = json.loads(pg.evaluate("""() => {
      const tr = document.querySelector('#planetTable tbody tr');
      const td = tr.children[2];
      const g = e => { const c = getComputedStyle(e);
        return {bg: c.backgroundColor, img: c.backgroundImage.slice(0, 220), fg: c.color,
                bd: c.borderColor, be: getComputedStyle(e, '::before').backgroundImage.slice(0, 200)}; };
      return JSON.stringify({tr: g(tr), td: g(td), badge: g(tr.children[8]),
                             red: document.body.classList.contains('red')});
    }"""))

    def no_blue(c):
        return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))

    T.ok('E1 레드라이트 — 카드 면·테두리·빛줄에 파란 우세 0',
         red['red'] and no_blue(red['tr']['img']) and no_blue(red['tr']['bd'])
         and no_blue(red['tr']['be']) and no_blue(red['td']['fg']), red['tr'])
    pg.screenshot(path=str(SHOT / ('%sm390_planet_cards_red.png' % ('r_' if REMOTE else ''))))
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
    T.ok('E2 20화면 × 5기기 가로 넘침 0', not over, over)
    T.ok('E3 20화면 × 5기기 콘솔 오류 0', not errs_all, errs_all)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        try:
            part_a()
        except Exception as e:
            T.ok('part_a 실행', False, str(e)[:300])
        for fn in (part_b, part_c, part_d, part_e):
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
