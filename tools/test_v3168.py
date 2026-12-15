#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.167 → v3.168 — 「오늘 밤」 빠른 칩 최신화 · 디자인 마감 · 문구 단순화

  남현님 요청(2026-12-15 17시 야간 대규모): 12시 점검에서 「✨ 12/14 쌍둥이자리」처럼
  **절정일이 지난 고정 날짜 칩**이 남아 있는 것을 찾았습니다. 오늘 밤 화면의 칩이 항상
  살아 있도록, 오늘 날짜 기준으로 다가오는 유성우·주목 현상을 채우게 바꿨습니다.

  A 판·소스 계약   — v3.168 · 캐시 2026-12-15.3 · 고정 날짜 칩 0 · 오늘 기준 계산 · 두 줄 칩 줄
  B 칩 최신화      — 5칩 · 유성우/현상 칩이 D.events 의 다음 일정과 일치 · 지난 날짜 0 · 눌러서 이동
  C 날이 바뀌면    — 가짜 시계로 12/23·12/25·2027-08-20 에서 다음 일정으로 넘어가는지
  D 회귀           — 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3168.py
  실서버: python3 tools/test_v3168.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3168_remote' if REMOTE else 'v3168')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

CHIPS = r"""() => {
  const q = (s) => document.querySelector(s);
  const btn = (p) => q('#quickActions [data-preset="' + p + '"]');
  const row = q('#quickActions');
  const de = document.documentElement;
  const box = (b) => { const r = b.getBoundingClientRect();
    return {l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), b: Math.round(r.bottom),
            w: Math.round(r.width), h: Math.round(r.height)}; };
  const chips = [...row.querySelectorAll('.qa-btn')].map(b => ({preset: b.getAttribute('data-preset'),
    text: b.textContent.replace(/\s+/g, ' ').trim(), hidden: !!b.hidden,
    date: b.getAttribute('data-date'), time: b.getAttribute('data-time'),
    title: b.getAttribute('title') || '', aria: b.getAttribute('aria-label') || '',
    active: b.classList.contains('is-active'), box: box(b)}));
  const plan = window.OneulBam.quickChips();
  return JSON.stringify({chips: chips, row: box(row),
    over: Math.max(0, de.scrollWidth - de.clientWidth),
    plan: {today: plan.today,
      meteor: plan.meteor && {date: plan.meteor.date, type: plan.meteor.type, title: plan.meteor.title},
      event: plan.event && {date: plan.event.date, type: plan.event.type, title: plan.event.title}},
    next: (window.SKY_DATA.events || []).filter(e => e.date >= plan.today && e.visible !== false)
      .slice().sort((a, b) => a.date < b.date ? -1 : 1).slice(0, 4)
      .map(e => ({date: e.date, type: e.type, title: e.title}))});
}"""

CARD_DATE = """() => ({date: (document.getElementById('summaryDate') || {}).textContent || '',
  time: (document.getElementById('timeInput') || {}).value || '',
  d: (document.getElementById('dateInput') || {}).value || '',
  toast: (document.getElementById('toast') || {}).textContent || ''})"""

TIME_TRAVEL = """(() => { const Real = Date; const FIXED = Real.parse('%s');
  class FakeDate extends Real {
    constructor(...a) { if (a.length === 0) super(FIXED); else super(...a); }
    static now() { return FIXED; }
  }
  window.Date = FakeDate; })();"""

RED = """() => { const b = document.querySelector('#quickActions [data-preset="meteor"]');
  const ev = document.querySelector('#quickActions [data-preset="event"]');
  const px = (el) => { const cs = getComputedStyle(el);
    return {bg: cs.backgroundColor, bc: cs.borderTopColor, fg: cs.color, sh: cs.boxShadow.slice(0, 40)}; };
  return JSON.stringify({meteor: px(b), event: px(ev), active: px(document.querySelector('#quickActions .is-active'))}); }"""


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    mob = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    cst = (ROOT / 'styles.css').read_text(encoding='utf-8')
    dat = (ROOT / 'data.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.168 이상', _vnum(label) >= _vnum('v3.168'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.3 이상', _swnum(swv) >= _swnum('2026-12-15.3'), swv)

    head = readme.split('\n')[0]
    T.ok('A3 README 머리말이 v3.168 이상', _vnum(head) >= _vnum('v3.168'), head[:90])

    T.ok('A4 index.html — 고정 날짜 칩(12/14·1/4)이 없고 오늘 채우는 자리(meteor·event)만',
         '12/14 쌍둥이자리' not in idx and '1/4 사분의자리' not in idx
         and 'data-preset="meteor"' in idx and 'data-preset="event"' in idx, '')

    T.ok('A5 app.js — 오늘 이후 일정만(D.events) · 해마다 이어지는 유성우 표 · 주목 현상(행성·달)',
         'e.date >= today && e.visible !== false' in app and 'QA_METEOR_ANNUAL' in app
         and "e.type === '행성' || e.type === '달'" in app, '')

    T.ok('A6 app.js — 칩 검증용 API(quickChips·renderQuickChips·quickChipNight)',
         'quickChips: function () { return quickChipPlan(); }' in app, '')

    T.ok('A7 data.js — 사분의자리 극대는 1/3 밤~1/4 새벽(night·at)',
         'night: "2027-01-03", at: "03:00"' in dat, '')

    T.ok('A8 모바일 칩 줄이 두 줄(flex-wrap: wrap) — 마지막 칩이 잘리지 않게',
         'top-actions' not in mob and re.search(
             r'html\[data-layout="mobile"\] \.quick-actions \{\s*display: flex; flex-wrap: wrap;', mob)
         is not None, '')

    T.ok('A9 단일 파일판에도 같은 칩 계산이 들어감',
         'QA_METEOR_ANNUAL' in single and 'quickChips: function () { return quickChipPlan(); }' in single, '')

    T.ok('A10 styles.css — 숫자 고정폭(tabular-nums)·제목 줄바꿈(balance)',
         'tabular-nums' in cst and 'text-wrap: balance' in cst, '')


# --------------------------------------------------------------------- B 칩 최신화
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2200)
    st = json.loads(pg.evaluate(CHIPS))
    rows = st['chips']
    T.ok('B1 빠른 칩 5개(오늘·주말·어두운 밤·다음 유성우·다음 현상) 모두 보임',
         len(rows) == 5 and not any(r['hidden'] for r in rows),
         [(r['preset'], r['text'], r['hidden']) for r in rows])

    met = [r for r in rows if r['preset'] == 'meteor'][0]
    evt = [r for r in rows if r['preset'] == 'event'][0]
    plan = st['plan']
    def core(t):
        return re.sub(r'\s*\([^)]*\)', '', t or '').replace(' 유성우 극대', '').strip()
    T.ok('B2 유성우 칩 = D.events 의 다음 유성우 (이름·날짜 일치)',
         plan['meteor'] and core(plan['meteor']['title']).replace(' 유성우 극대', '') in met['title']
         and met['text'].split(' ')[0] == '☄️' + str(int(plan['meteor']['date'][5:7])) + '/'
         + str(int(plan['meteor']['date'][8:10])), {'chip': met['text'], 'plan': plan['meteor']})
    T.ok('B3 현상 칩 = D.events 의 다음 행성·달 현상',
         plan['event'] and core(plan['event']['title']) in evt['title']
         and any(evt['text'].startswith(i) for i in ('🪐', '🌕', '🌑', '🌗', '🌞', '🌘')),
         {'chip': evt['text'], 'plan': plan['event']})
    T.ok('B4 지난 날짜를 가리키는 칩 0 (오늘 이후만)',
         all((r['date'] or plan['today']) >= plan['today'] for r in rows if r['preset'] in ('meteor', 'event')),
         [(r['preset'], r['date']) for r in rows])
    T.ok('B5 두 칩 모두 설명(title·aria)에 현상 이름과 기준 시각이 있음',
         '기준으로 엽니다' in met['title'] and '기준으로 엽니다' in evt['title']
         and '월' in met['aria'] and '오늘' not in met['text'], {'meteor': met['title'], 'event': evt['title']})
    T.ok('B6 390 폰에서 칩 5개가 화면 안(가로 넘침 0 · 칩 오른쪽 ≤ 화면 폭)',
         st['over'] == 0 and all(r['box']['r'] <= 390 for r in rows),
         {'over': st['over'], 'rights': [r['box']['r'] for r in rows], 'row': st['row']})
    pg.screenshot(path=str(SHOT / ('%sm390_chips_5.png' % ('r_' if REMOTE else ''))))

    # 눌러서 이동 — 유성우 칩
    pg.click('#quickActions [data-preset="meteor"]')
    pg.wait_for_timeout(1400)
    a = pg.evaluate(CARD_DATE)
    night = met['date']
    mm, dd = int(night[5:7]), int(night[8:10])
    T.ok('B7 유성우 칩을 누르면 그 밤으로 이동 + 안내',
         ('%d월 %d일' % (mm, dd)) in a['date'] or ('%d월 %d일' % (mm, dd)) in a['toast'],
         {'card': a['date'], 'toast': a['toast'], 'chipNight': night, 'time': met['time']})
    T.ok('B8 칩이 켜짐 표시(is-active) · 시각이 칩의 시각과 같음',
         pg.evaluate('() => document.querySelector(\'#quickActions [data-preset="meteor"]\').classList.contains("is-active")')
         and a['time'] == met['time'], {'time': a['time'], 'chip': met['time']})
    pg.screenshot(path=str(SHOT / ('%sm390_chip_meteor_state.png' % ('r_' if REMOTE else ''))))

    # 눌러서 이동 — 현상 칩
    pg.click('#quickActions [data-preset="event"]')
    pg.wait_for_timeout(1400)
    b = pg.evaluate(CARD_DATE)
    em, ed = int(evt['date'][5:7]), int(evt['date'][8:10])
    T.ok('B9 현상 칩을 누르면 그 현상의 밤으로 이동',
         ('%d월 %d일' % (em, ed)) in b['date'] or ('%d월 %d일' % (em, ed)) in b['toast'],
         {'card': b['date'], 'toast': b['toast'], 'chip': evt['date'], 'time': evt['time']})

    # 레드라이트 — 웜톤(파란 우세 없음)
    pg.evaluate("() => document.body.classList.add('red')")
    pg.wait_for_timeout(500)
    red = json.loads(pg.evaluate(RED))
    def warm(c):
        m = re.findall(r'\d+', c or '')
        if len(m) < 3:
            return False
        r, g, bl = int(m[0]), int(m[1]), int(m[2])
        return r >= bl
    T.ok('B10 레드라이트 칩도 붉은 톤(파란 우세 0)',
         all(warm(v['bg']) and warm(v['fg']) for v in (red['meteor'], red['event'], red['active'])), red)
    pg.screenshot(path=str(SHOT / ('%sm390_chips_red.png' % ('r_' if REMOTE else ''))))
    T.ok('B11 칩 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 데스크톱 한 줄
    ctx, pg, e2 = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    d = json.loads(pg.evaluate(CHIPS))
    tops = set(r['box']['t'] for r in d['chips'])
    T.ok('B12 1280 데스크톱 — 칩 5개가 한 줄, 화면 안',
         len(d['chips']) == 5 and len(tops) == 1 and all(r['box']['r'] <= 1280 for r in d['chips']),
         {'tops': sorted(tops), 'rights': [r['box']['r'] for r in d['chips']]})
    ctx.close()


# ------------------------------------------------------- C 날이 바뀌면 다음 일정으로
def part_c(br, base):
    cases = [
        ('2026-12-23T12:00:00+09:00', '1/4 사분의자리', '12/24'),   # 12/22 칩이 지나 다음 유성우로
        ('2026-12-25T09:00:00+09:00', '1/4 사분의자리', '1/4'),     # 보름달이 지나 금성 최대이각으로
        ('2027-08-20T12:00:00+09:00', '9/2 마차부자리', '9/28'),     # 캘린더 안
        ('2027-12-25T12:00:00+09:00', '1/3 사분의자리', None),      # 캘린더가 끝난 뒤 → 해마다 표
    ]
    got = {}
    for when, meteor_text, event_md in cases:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844),
                                    mobile=True, init_extra=TIME_TRAVEL % when)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2000)
        st = json.loads(pg.evaluate(CHIPS))
        m = [r for r in st['chips'] if r['preset'] == 'meteor'][0]
        e = [r for r in st['chips'] if r['preset'] == 'event'][0]
        got[when[:10]] = {'today': st['plan']['today'], 'meteor': m['text'], 'meteorDate': m['date'],
                          'event': e['text'], 'eventDate': e['date'], 'errs': errs[:2]}
        T.ok('C %s — 유성우 칩이 「%s」' % (when[:10], meteor_text),
             meteor_text.split(' ')[1] in m['text'] and m['text'].startswith('☄️' + meteor_text.split(' ')[0]),
             got[when[:10]])
        if event_md:
            T.ok('C %s — 현상 칩이 %s 로 넘어감' % (when[:10], event_md), event_md in e['text'], e['text'])
        dates = [r['date'] for r in (m, e) if not r['hidden'] and r['date']]
        T.ok('C %s — 지난 날짜 칩 0 (숨긴 칸 제외)' % when[:10],
             dates and all(d >= st['plan']['today'] for d in dates),
             {'dates': dates, 'today': st['plan']['today']})
        ctx.close()

    # 사분의자리 칩의 밤 규칙 — 1/4 03:00 은 1/3 밤
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844),
                                mobile=True,
                                init_extra=TIME_TRAVEL % '2026-12-23T12:00:00+09:00')
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    st = json.loads(pg.evaluate(CHIPS))
    m = [r for r in st['chips'] if r['preset'] == 'meteor'][0]
    T.ok('C4 사분의자리 칩 — 밤 날짜 2027-01-03 · 시각 03:00(새벽은 전날 밤부터)',
         m['date'] == '2027-01-03' and m['time'] == '03:00', {'date': m['date'], 'time': m['time']})
    pg.click('#quickActions [data-preset="meteor"]')
    pg.wait_for_timeout(1400)
    a = pg.evaluate(CARD_DATE)
    T.ok('C5 그 칩을 누르면 화면은 1월 4일 03:00(그 밤의 새벽)',
         '1월 4일' in a['date'] and a['time'] == '03:00' and a['d'] == '2027-01-03',
         {'card': a['date'], 'time': a['time'], 'date': a['d']})
    pg.screenshot(path=str(SHOT / ('%sm390_quad_chip.png' % ('r_' if REMOTE else ''))))
    T.ok('C6 가짜 시계에서도 콘솔 오류 0', not errs, errs[:3])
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
