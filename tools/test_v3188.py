#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.187 → v3.188 — 「한 날짜는 한 꼴로, 글자는 카드 안에서 끝까지」

  08시 야간 회차. 수정 전 v3.187 실서버 점검이 깨끗해(문제 묶음 0 · audit_flows 30/30)
  남현님 요청 **② 안내·정보 위계를 단순·명료하게**를 **날짜·숫자·센 수 표기**에서 찾았습니다.

    ① 날짜 한 꼴(2026.12.18) — 우주 자료관 카드 200장 + 큰 사진, 내 사진첩 카드·상세,
       뉴스 시각(「2026.12.18. 07:42」 마침표 하나 · 한 자리 달), 「가장 가까운 일정」
       「다음 천문 이벤트」, 일정·명소·사용 설명서의 「최종 확인일」
    ② 자료 문장 속 날짜(도감 「찾는 방법」·일정 본문)도 같은 꼴
    ③ 지도 발치 「0~100 점」 → 「0~100점」
    ④ 게시판 목록 「1개」 → 「글 1개」
    ⑤ 우주 자료관 카드의 긴 영어 낱말이 카드 밖으로 4px 넘쳐 잘리던 것
    · 값·조건·높이·문구는 그대로 (관측 지수 · 어두운 시간 18:50–06:08)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3188.py
  실서버: python3 tools/test_v3188.py https://parallax-kr.vercel.app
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
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    sp = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    my = (ROOT / 'mysky.js').read_text(encoding='utf-8')
    nw = (ROOT / 'news.js').read_text(encoding='utf-8')
    ev = (ROOT / 'events.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    bd = (ROOT / 'board.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    # v3.193 회차: 판이 올라가 이 두 검사는 「지금 판」을 봅니다(2026-12-18 18시)
    ok('A1 앱 판 v3.193', "const APP_PATCH = '103'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-18.10', "var VERSION = '2026-12-18.10'" in sw)
    ok('A3 날짜 도우미 둘', "window.pxDotted = dotted" in app and "window.pxDottedText = dottedText" in app)
    ok('A4 우주 자료관 카드·큰 사진에 같은 꼴',
       sp.count("window.pxDotted ? window.pxDotted(e[5]) : e[5]") == 1
       and sp.count("window.pxDotted ? window.pxDotted(g.date) : g.date") == 1, sp.count("window.pxDotted"))
    ok('A5 내 사진첩 카드·상세에 같은 꼴',
       my.count("window.pxDotted ? window.pxDotted(p.date") == 2, my.count("window.pxDotted"))
    ok('A6 뉴스 시각 — 마침표 하나 · 0 채움',
       "String(m).padStart(2, '0') + '.' + String(day).padStart(2, '0') + ' '" in nw and "'. ' + String(hh)" not in nw)
    ok('A7 「가장 가까운 일정」·카드 제목', "window.pxDotted(nx.date)" in ev and "window.pxDottedText(titleText(e))" in ev)
    ok('A8 「다음 천문 이벤트」·일정 본문', "dotted(nx.date)" in app and "esc(dottedText(e.body))" in app)
    ok('A9 자료 문장 속 날짜 두 곳', "esc(dottedText(o.find))" in app and "esc(dottedText(o.detail))" in app)
    ok('A10 안내문 셋 — 일정·명소·설명서',
       '2026.11.26</b>' in idx and '정보 최종 확인일 2026.11.30.' in idx and '최종 확인 2026.12.15 ·' in idx)
    ok('A11 지도 발치 0~100점(붙임) 2곳', '<b>0~100점</b>입니다' in idx and '0~100점입니다' in km
       and '0~100 점' not in idx and '0~100 점' not in km)
    ok('A12 게시판 「글 N개」', "'글 ' + shown.length + '개'" in bd)
    ok('A13 카드 긴 낱말 줄바꿈', '.sa-body strong, .sa-meta { overflow-wrap: anywhere; }' in css)
    # 자료(ISO)는 그대로 — 화면에서만 바꿉니다
    sd = (ROOT / 'space-data.js').read_text(encoding='utf-8')
    ok('A14 자료 날짜는 ISO 그대로', "date: '2022-07-12'" in sd)


# ---------------------------------------------------------------- B. 390 실측
JS_SA = r"""() => {
  const cards = [...document.querySelectorAll('.sa-card')];
  const metas = cards.map(c => { const m = c.querySelector('.sa-meta'); return m ? m.innerText.trim() : ''; }).filter(Boolean);
  const dash = metas.filter(t => /\d{4}-\d{2}-\d{2}/.test(t));
  const dotted = metas.filter(t => /\d{4}\.\d{2}\.\d{2}/.test(t));
  const clip = cards.filter(c => c.scrollWidth > c.clientWidth + 1).length;
  const over = Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);
  return JSON.stringify({n: cards.length, dash: dash.length, dotted: dotted.length, clip, over,
                         sample: metas.slice(0, 3)});
}"""

JS_MS = r"""() => {
  const metas = [...document.querySelectorAll('#msGrid .ms-meta')].map(e => e.innerText.trim());
  return JSON.stringify({n: metas.length,
    dash: metas.filter(t => /\d{4}-\d{2}-\d{2}/.test(t)).length,
    dotted: metas.filter(t => /\d{4}\.\d{2}\.\d{2}/.test(t)).length, sample: metas.slice(0, 3)});
}"""

JS_BOARD = r"""() => {
  const c = document.querySelector('#bdCount');
  const t = c ? c.innerText.trim() : '';
  return JSON.stringify({t, good: /^글 \d+개/.test(t)});
}"""

JS_TODAY = r"""() => {
  const g = s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\s+/g, ' ').trim() : ''; };
  const notes = [...document.querySelectorAll('#today .panel-note, #today .panel-foot, #today .sum-foot')]
    .map(e => e.innerText.replace(/\s+/g, ' ').trim());
  const dash = notes.filter(t => /\d{4}-\d{2}-\d{2}/.test(t));
  const card = document.querySelector('#today .summary-card');
  return JSON.stringify({
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    near: notes.filter(t => t.indexOf('가장 가까운 일정') >= 0)[0] || '',
    dashNotes: dash, scoreTier: g('#heroScoreTier'),
    cardText: card ? card.innerText.replace(/\s+/g, ' ').trim().slice(0, 120) : ''});
}"""

JS_CAL = r"""() => {
  const ne = document.querySelector('#nextEvent');
  const body = document.querySelector('#eventList');
  const txt = body ? body.innerText : '';
  const dday = [...document.querySelectorAll('#ddayRail .dd-meta')].map(e => e.innerText.trim()).slice(0, 3);
  return JSON.stringify({
    next: ne ? ne.innerText.replace(/\s+/g, ' ').trim().slice(0, 90) : '',
    dashBody: (txt.match(/\d{4}-\d{2}-\d{2}/g) || []).length,
    dotBody: (txt.match(/\d{4}\.\d{2}\.\d{2}/g) || []).length,
    dday,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""

JS_NEWS = r"""() => {
  const sec = document.querySelector('section[data-view="news"]');
  const all = sec ? sec.innerText : document.body.innerText;
  const good = all.match(/\d{4}\.\d{2}\.\d{2} \d{2}:\d{2}/g) || [];
  return JSON.stringify({
    n: good.length, sample: good.slice(0, 3),
    trailingDot: (all.match(/\d{4}\.\d{2}\.\d{2}\. \d{2}:\d{2}/g) || []).length,
    single: (all.match(/\d{4}\.\d\.\d{2} \d{2}:\d{2}/g) || []).length});
}"""

JS_SITES = r"""() => {
  const f = document.querySelector('.krmap-foot');
  const t = f ? f.innerText.replace(/\s+/g, ' ') : '';
  return JSON.stringify({t: t.slice(0, 120), sp: /0~100 점/.test(t), good: /0~100점/.test(t),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def part_live(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")

    d = json.loads(pg.evaluate(JS_TODAY))
    ok('B1 「가장 가까운 일정」 날짜 한 꼴', d['near'] != '' and re.search(r'\(\d{4}\.\d{2}\.\d{2}\)', d['near']) is not None
       and '2026-' not in d['near'], d['near'][:80])
    ok('B2 오늘 밤 안내문에 대시 날짜 0', d['dashNotes'] == [], d['dashNotes'])
    ok('B3 오늘 밤 넘침 0', d['over'] == 0, d['over'])
    ok('B4 관측 지수 등급 그대로', d['scoreTier'] in ('최상', '양호', '보통', '어려움'), d['scoreTier'])

    pg.evaluate("location.hash='#calendar'"); pg.wait_for_timeout(1600)
    d = json.loads(pg.evaluate(JS_CAL))
    ok('B5 「다음 천문 이벤트」 날짜 한 꼴', re.search(r'\d{4}\.\d{2}\.\d{2} \(', d['next']) is not None
       and '2026-' not in d['next'], d['next'][:80])
    ok('B6 달력 일정 본문에 대시 날짜 0', d['dashBody'] == 0, {'dash': d['dashBody'], 'dot': d['dotBody']})
    ok('B7 D-Day 카드 날짜 그대로(점)', all(re.search(r'\d{4}\.\d{2}\.\d{2} \(', x) for x in d['dday']) and len(d['dday']) > 0, d['dday'])
    ok('B8 달력 넘침 0', d['over'] == 0, d['over'])

    pg.evaluate("location.hash='#spacearchive'"); pg.wait_for_timeout(3200)
    d = json.loads(pg.evaluate(JS_SA))
    ok('B9 자료관 카드 200장 날짜 한 꼴', d['n'] >= 190 and d['dash'] == 0 and d['dotted'] >= 190, d)
    ok('B10 자료관 카드 잘림 0', d['clip'] == 0, d['clip'])
    ok('B11 자료관 넘침 0', d['over'] == 0, d['over'])

    pg.evaluate("location.hash='#news'"); pg.wait_for_timeout(2600)
    d = json.loads(pg.evaluate(JS_NEWS))
    ok('B12 뉴스 시각 마침표 하나 · 두 자리 달', d['trailingDot'] == 0 and d['single'] == 0 and d['n'] > 0, d)
    ok('B13 뉴스 시각 표본', d['n'] >= 10
       and re.search(r'\d{4}\.\d{2}\.\d{2} \d{2}:\d{2}', d['sample'][0]) is not None, d['sample'])

    pg.evaluate("location.hash='#mysky'"); pg.wait_for_timeout(2600)
    d = json.loads(pg.evaluate(JS_MS))
    ok('B14 내 사진첩 카드 날짜 한 꼴', d['n'] >= 4 and d['dash'] == 0 and d['dotted'] >= 4, d)

    pg.evaluate("location.hash='#sites'"); pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(JS_SITES))
    ok('B15 지도 발치 0~100점', d['good'] and not d['sp'], d['t'][:80])
    ok('B16 명소 넘침 0', d['over'] == 0, d['over'])

    pg.evaluate("location.hash='#board'"); pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(JS_BOARD))
    ok('B17 게시판 「글 N개」', d['good'], d['t'])

    ok('B18 390 콘솔 오류 0', errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- C. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const txt = vis.map(s => s.innerText).join('\n');
  /* 바깥 사진(images-assets.nasa.gov 등)은 이 환경에서 막혀 깨져 보입니다 — 같은 출처만 셉니다. */
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  const dashSamples = (txt.match(/[^\n]{0,24}\d{4}-\d{2}-\d{2}[^\n]{0,24}/g) || []).slice(0, 3);
  return JSON.stringify({
    over: Math.max(0, de.scrollWidth - de.clientWidth),
    dash: (txt.match(/\d{4}-\d{2}-\d{2}/g) || []).length, dashSamples,
    spacePoint: (txt.match(/0~100 점/g) || []).length,
    imgs: brokenLocal
  });
}"""


def part_widths(br, base):
    bad = []
    dash_total = 0
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650)
            d = json.loads(pg.evaluate(PROBE))
            dash_total += d['dash']
            if d['over'] or d['spacePoint'] or d['imgs'] or errs:
                bad.append({'w': w, 'st': st, 'd': d, 'errs': errs[:2]})
        ok('C %dx%d 20화면 넘침 0 · 「0~100 점」 0 · 깨진 같은 출처 그림 0' % (w, h), not bad,
           bad[:3] if bad else '')
        bad = []
        errs.clear()
        ctx.close()
    ok('C6 전 화면 대시 날짜 0(공지 기록 제외)', dash_total == 0, dash_total)


# ---------------------------------------------------------------- D. 전수 요약
def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    if fails:
        for f in fails:
            print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_live(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
