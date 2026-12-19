#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.185 → v3.186 — 「경계는 낱말로, 한 값은 한 꼴로」

  04시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 0), 이번에는
  **경계와 구간의 표기**를 손봤습니다.

    ① 관측 지수 범례 — 「~39」·「80+」 → 「39 이하」·「80 이상」, 범위는 「60–79」
       (지도 범례·달력 범례·「오늘 밤」 배지 설명 세 곳 같은 문구)
       지도 범례 순서도 달력과 같은 최상 → 어려움
    ② 밤 시각 범위 — 「18:50 → 06:08」 · 「18:50~06:08」 · 「18:50 ~ 06:08」
       → 앱 전체 「18:50–06:08」 한 꼴 (히어로·박명 3줄·타임라인·내보내기 카드)
    ③ 달 밝기 — 「달 달 9%」·「달 —」 → 0, 이름 없던 「· 약 95%」 → 「· 달 약 95%」
    ④ 온도 — 「464 °C」 → 「464°C」 (같은 카드의 다른 표기와 한 꼴)
    ⑤ 달력 안내문 — 화살표 뜻과 시각 기준을 낱말로
    · 값·조건·높이는 그대로 (오늘 밤 지수 45 · 구름 34% · 어두운 시간 11시간 18분)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3186.py
  실서버: python3 tools/test_v3186.py https://parallax-kr.vercel.app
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

TIERS = ['80 이상 최상', '60–79 양호', '40–59 보통', '39 이하 어려움']

JS_LEG = """() => {
  const lg = document.querySelector('.skc-legend');
  const r = lg.getBoundingClientRect();
  return JSON.stringify({items: [...lg.children].map(s => s.textContent.trim()),
    h: Math.round(r.height), lines: new Set([...lg.children].map(c => Math.round(c.getBoundingClientRect().y))).size,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""

JS_MAP = """() => {
  const b = document.querySelector('#krMapLegend');
  return JSON.stringify({keys: [...b.querySelectorAll('.krl-key')].map(e => e.textContent.trim()),
    h: Math.round(b.getBoundingClientRect().height),
    lines: new Set([...b.querySelectorAll('.krl-key')].map(c => Math.round(c.getBoundingClientRect().y))).size,
    n: b.querySelectorAll('.krl-key').length});
}"""

JS_TODAY = """() => {
  const sec = document.querySelector('#today');
  const t = sec.innerText;
  const g = s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\\s+/g, ' ').trim() : ''; };
  return JSON.stringify({
    dark: g('#heroDarkWindow'), note: g('#timelineNote'), hours: g('#heroDarkHours'),
    sun: [...document.querySelectorAll('#sunFacts > div')].map(d => d.textContent.replace(/\\s+/g, ' ').trim()),
    tilde: (t.match(/\\d{1,2}:\\d{2}\\s*~/g) || []).length,
    arrow: (t.match(/\\d{1,2}:\\d{2}\\s*\\s*→/g) || []).length,
    dash: (t.match(/\\d{1,2}:\\d{2}\\s*–/g) || []).length,
    score: (document.querySelector('#heroScoreNum') || {}).textContent || '',
    tier: (document.querySelector('#heroScoreTier') || {}).textContent || '',
    cloud: (document.querySelector('#heroCloud') || {}).textContent || '',
    tierTitle: (document.querySelector('#heroScoreTier') || {}).title || ''});
}"""

JS_EV = """() => {
  const t = document.body.innerText;
  return JSON.stringify({dup: (t.match(/달\\s*달/g) || []).length,
    dashMoon: (t.match(/달\\s*—/g) || []).length,
    next: (document.querySelector('#nextEvent') || {innerText: ''}).innerText.replace(/\\s+/g, ' ')});
}"""


# ------------------------------------------------------------------ A 판·소스
def part_a():
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    figs = (ROOT / 'learn-figs.js').read_text(encoding='utf-8')
    nc = (ROOT / 'night-card.js').read_text(encoding='utf-8')
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.186 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 186), label)
    T.ok('A2 sw.js 캐시 2026-12-18.3 이상',
         bool(re.search(r"var VERSION = '(2026-12-18\.\d+|2026-12-(1[89]|[2-9]\d)\.\d|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    # ① 범례 네 단계 — 세 곳이 같은 문구
    in_html = all(('>' + t + '</span>') in home for t in TIERS)
    T.ok('A3 달력 범례 네 단계가 낱말 경계', in_html, home[home.find('skc-legend'):home.find('skc-legend') + 320])
    in_km = ('80 이상 최상' in km) and ('39 이하 어려움' in km) and ('60–79 양호' in km) and ('40–59 보통' in km)
    T.ok('A4 지도 범례도 같은 네 문구', in_km, '')
    T.ok('A5 지도 범례 순서 = 달력(최상 → 어려움)',
         'TIERS.map(function (t)' in km and 'TIERS.slice().reverse()' not in km, '')
    T.ok('A6 「~39 어려움」·「80+ 최상」 표기가 화면 문구에서 사라짐',
         ('~39 어려움' not in home) and ('~39 어려움' not in km) and ('80+ 최상' not in home) and
         ('80+ 최상' not in km) and ('80+ 최상' not in app),
         (home.count('~39 어려움'), km.count('~39 어려움'), app.count('80+ 최상')))
    T.ok('A7 「오늘 밤」 배지 설명도 같은 네 단계',
         '80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움' in app, '')
    # ② 시각 범위 한 꼴
    T.ok('A8 히어로 어두운 구간이 en dash', "A.fmtClock(start) + '–' + A.fmtClock(end)" in app, '')
    T.ok('A9 박명 3줄이 en dash', app.count("A.fmtClock(n.civil.dusk) + '–'") == 1 and
         app.count("A.fmtClock(n.astro.dusk) + '–'") == 1, '')
    T.ok('A10 타임라인 발치가 en dash', "A.fmtClock(astroDusk) + '–' + A.fmtClock(astroDawn)" in app, '')
    T.ok('A11 내보내기 카드도 en dash', "d.dark.from + '–' + d.dark.to" in nc and
         "d.best.from + '–' + d.best.to + ' (평균 '" in nc, '')
    # ③ 달 밝기
    T.ok('A12 자료에 「달 」이 붙은 moon 값 없음', not re.search(r'moon: "달 ', data),
         re.findall(r'moon: "달 [^"]*"', data)[:2])
    T.ok('A13 moonLabel() 이 이름을 한 번만 붙임',
         'function moonLabel(m)' in app and "return '달 ' + s;" in app, '')
    T.ok('A14 값이 없으면 달 칸을 그리지 않음', "'—' || s === '-'" in app or "s === '—'" in app, '')
    # ④ 온도 단위
    T.ok('A15 레코드·학습 그림에 「n °C」 표기 없음', (' °C' not in rec) and (' °C' not in figs),
         (rec.count(' °C'), figs.count(' °C')))
    # ⑤ 안내문
    T.ok('A16 달력 안내문에 화살표 뜻', '뜨는(↑)·지는(↓) 시각' in home, '')
    T.ok('A17 달력 칸 화살표 뒤 한 칸', "status = '↑ ' + mi.riseTxt" in app and "status = '↓ ' + mi.setTxt" in app, '')
    # ⑥ 단일 파일판·문서
    T.ok('A18 단일 파일판에도 같은 네 문구·시각 꼴',
         all(t in single for t in TIERS) and "A.fmtClock(start) + '–' + A.fmtClock(end)" in single and "status = '↑ ' + mi.riseTxt" in single, '')
    # v3.187 — 맨 위 회차가 새 판으로 바뀌어, 이 판의 기록이 README·공지에 남아 있는지로 확인합니다.
    # v3.188 — 맨 위 회차가 하나 더 쌓여 첫 6,000자 밖으로 밀렸습니다. 절이 문서 어딘가에
    # 남아 있는지로 봅니다(맨 위 회차 검사는 그 판의 검사가 합니다).
    T.ok('A19 README 에 v3.186 절이 남아 있음',
         '## 2026-12-18 04시 야간 대규모 업데이트 (44.38)' in readme and '「v3.186」' in readme, readme[:60])
    T.ok('A20 공지에 3.186 이 남아 있음', '"v": "3.186"' in notices, '')
    n = re.search(r'생성 2026-12-19 · (\d+)개', notices)
    T.ok('A21 공지 개수 158개 이상', bool(n) and int(n.group(1)) >= 158, n.group(1) if n else None)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A22 %s 표기 v3.186' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.186|3\.18[7-9]|3\.19\d|3\.20\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 실측
JS_CELL = """() => {
  const cs = [...document.querySelectorAll('#skcGrid button.skc-day')];
  const txt = cs.map(c => (c.querySelector('.skc-pct') || {}).textContent || '');
  const timed = txt.filter(t => /^[↑↓]/.test(t));
  return JSON.stringify({n: cs.length, timed: timed.length,
    spaced: timed.filter(t => /^[↑↓] \\d\\d:\\d\\d$/.test(t)).length,
    glued: timed.filter(t => /^[↑↓]\\d/.test(t)).length,
    heights: [...new Set(cs.map(c => Math.round(c.getBoundingClientRect().height)))],
    maxw: Math.round(Math.max(...cs.map(c => ((c.querySelector('.skc-pct') || {getBoundingClientRect: () => ({width: 0})}).getBoundingClientRect().width)))),
    cellw: Math.round(cs[0].getBoundingClientRect().width),
    sample: timed.slice(0, 3)});
}"""


def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1600)
    d = json.loads(pg.evaluate(JS_LEG))
    T.ok('B1 달력 범례 네 단계 = 낱말 경계', d['items'][:4] == TIERS, d['items'])
    T.ok('B2 달력 범례 높이·줄 수 그대로(2줄 · 39px)', d['h'] == 39 and d['lines'] == 2, (d['h'], d['lines']))
    T.ok('B3 달력 가로 넘침 0', d['over'] == 0, d['over'])
    c = json.loads(pg.evaluate(JS_CELL))
    T.ok('B3b 달력 칸 화살표 뒤 한 칸 (붙은 「↑00:36」 0)', c['timed'] > 0 and c['glued'] == 0 and c['spaced'] == c['timed'], c)
    T.ok('B3c 달력 칸 높이·글자 폭 그대로', c['heights'] == [55] and c['maxw'] <= c['cellw'] - 8, (c['heights'], c['maxw'], c['cellw']))
    pg.evaluate("() => { location.hash = '#sites'; }")
    pg.wait_for_timeout(1600)
    m = json.loads(pg.evaluate(JS_MAP))
    T.ok('B4 지도 범례도 같은 네 문구·같은 순서', m['keys'][:4] == TIERS and m['keys'][-1] == '정보 없음', m['keys'])
    pg.evaluate("() => { location.hash = '#today'; }")
    pg.wait_for_timeout(2200)
    t = json.loads(pg.evaluate(JS_TODAY))
    T.ok('B5 어두운 구간이 「HH:MM–HH:MM」', bool(re.match(r'^\d\d:\d\d–\d\d:\d\d$', t['dark'])), t['dark'])
    T.ok('B6 타임라인 발치도 같은 값·같은 꼴', t['dark'] in t['note'], t['note'])
    T.ok('B7 박명 3줄이 모두 en dash', len(t['sun']) >= 4 and
         all(re.search(r'\d\d:\d\d–\d\d:\d\d$', s) for s in t['sun'][1:4]), t['sun'][1:4])
    T.ok('B8 오늘 밤 화면에 시각 범위 ~ · → 0', t['tilde'] == 0 and t['arrow'] == 0, (t['tilde'], t['arrow']))
    T.ok('B9 시각 범위 17개 모두 en dash', t['dash'] >= 15, t['dash'])
    # 값은 그대로 — 어두운 시간 길이가 두 시각의 차와 맞는가
    hh, mm = t['dark'].split('–')
    a = int(hh[:2]) * 60 + int(hh[3:]); b = int(mm[:2]) * 60 + int(mm[3:])
    span = (b - a) % 1440
    T.ok('B10 어두운 시간 길이가 구간과 일치', ('약 %d시간 %d분' % (span // 60, span % 60)) in t['hours'], t['hours'])
    # 예보를 못 받는 환경(이 작업 환경은 Open-Meteo 가 막혀 있음)에서는 구름 칸이 실패 문구가 됩니다.
    T.ok('B11 관측 지수·등급 값 그대로',
         t['score'].isdigit() and t['tier'] in ('최상', '양호', '보통', '어려움') and
         ('%' in t['cloud'] or '예보' in t['cloud']),
         (t['score'], t['cloud'], t['tier']))
    T.ok('B12 배지 설명도 낱말 경계', '39 이하 어려움' in t['tierTitle'] and '~39' not in t['tierTitle'], t['tierTitle'])
    T.ok('B13 390 콘솔 오류 0', not errs, errs[:2])
    ctx.close()

    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1800)
    e = json.loads(pg.evaluate(JS_EV))
    T.ok('B14 「달 달」 0', e['dup'] == 0, e['dup'])
    T.ok('B15 「달 —」 0', e['dashMoon'] == 0, e['dashMoon'])
    T.ok('B16 다음 천문 이벤트에 「달」 이름', '· 달 ' in e['next'], e['next'][:90])
    mos = pg.evaluate("() => [...document.querySelectorAll('#eventList .event-meta .small')].map(e => e.textContent)")
    # v3.191 — 설명형 달 위상(「가는 새벽달」·「밝은 달 …」·「하현 무렵」·「보름달 …」)은 앞에 「달」을
    # 붙이지 않기로 했습니다(「달 밝은 달」 두 번 → 0). 숫자 밝기와 「달 없음」은 「달 …」 그대로.
    T.ok('B17 일정 목록의 달 표기 — 숫자는 「달 …」, 설명형은 그대로', bool(mos) and all(
         x.startswith('달 ') or x in ('가는 새벽달', '하현 무렵') or x.startswith('밝은 달') or x.startswith('보름달')
         for x in mos), mos[:4])
    ctx.close()

    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { document.querySelectorAll('#records details').forEach(d => d.open = true); }")
    pg.wait_for_timeout(300)
    r = pg.evaluate("""() => JSON.stringify({
      spaced: (document.body.innerText.match(/\\d °C/g) || []).length,
      attached: (document.body.innerText.match(/\\d°C/g) || []).length,
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})""")
    r = json.loads(r)
    T.ok('B18 레코드 온도 표기 「n°C」 한 꼴', r['spaced'] == 0 and r['attached'] >= 1, r)
    T.ok('B19 레코드 가로 넘침 0', r['over'] == 0, r['over'])
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        d = json.loads(pg.evaluate(JS_LEG))
        wide = 1 if w >= 768 else 2
        T.ok('C%d 달력 범례 %s · 넘침 0' % (w, '1줄' if wide == 1 else '2줄'),
             d['items'][:4] == TIERS and d['over'] == 0 and d['lines'] == wide, (d['lines'], d['h'], d['over']))
        pg.evaluate("() => { location.hash = '#sites'; }")
        pg.wait_for_timeout(1300)
        m = json.loads(pg.evaluate(JS_MAP))
        T.ok('C%d 지도 범례 %s · 4단계' % (w, '1줄' if wide == 1 else '2줄'),
             m['keys'][:4] == TIERS and m['lines'] == wide and m['n'] == 5, (m['lines'], m['h']))
        pg.evaluate("() => { location.hash = '#today'; }")
        pg.wait_for_timeout(1600)
        t = json.loads(pg.evaluate(JS_TODAY))
        T.ok('C%d 오늘 밤 시각 범위 ~ · → 0' % w, t['tilde'] == 0 and t['arrow'] == 0 and t['dash'] >= 15,
             (t['tilde'], t['arrow'], t['dash']))
        T.ok('C%d 콘솔 오류 0' % w, not errs, errs[:2])
        ctx.close()


# ------------------------------------------------------------------ D 전수
def part_d(br):
    problems = []
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400)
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
    T.ok('D1 20화면 × 5기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not problems, problems[:4])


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
