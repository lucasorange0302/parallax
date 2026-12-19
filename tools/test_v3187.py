#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.186 → v3.187 — 「요약 카드가 스스로를 설명한다」

  06시 야간 회차. 겉이 깨끗해(20화면 × 5기기 문제 0) 남현님 요청 **② 안내·정보 위계를
  단순·명료하게**를 「요약 카드 안의 이름 없는 목록·막대·숫자」에서 찾았습니다.

    ① 추천 목록에 이름 — 「오늘 밤 맨눈 추천」 + 「지금 보기 좋은 순」
    ② 목록 발치 눈금 한 줄 — 「남서 59°는 방위·고도 · 막대는 고도 20° 이상 보이는
       시간(못 미치면 「지평선 위」) · 흰 줄은 지금」
    ③ 「오늘 밤 관측 지수」 탭 설명에 네 단계 눈금(80 이상 최상 … 39 이하 어려움)
    ④ 1280 카드에서 「4시간 12분」의 「12분」만 다음 줄로 떨어지던 것 → 값 통째로
    ⑤ 「달 출/몰」에 탭 설명(왼쪽=뜨는 시각, 오른쪽=지는 시각)
    ⑥ 「시간대별로 무엇을 볼까」 발치에 「북동 84°」=방위·고도, 「+3.4등」=겉보기 등급
    · 값·조건·높이·문구는 그대로 (오늘 밤 지수 44 · 어두운 시간 18:50–06:08)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3187.py
  실서버: python3 tools/test_v3187.py https://parallax-kr.vercel.app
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

HEAD = '오늘 밤 맨눈 추천'
ORDER = '지금 보기 좋은 순'
NOTE_PIECES = ['는 방위·고도', '고도 20° 이상', '못 미치면 「지평선 위」', '흰 줄은 지금']
TIERS = ['80 이상 최상', '60–79 양호', '40–59 보통', '39 이하 어려움']

JS_CARD = r"""() => {
  const card = document.querySelector('#today .summary-card');
  const head = document.querySelector('#heroTop3 .top3-head');
  const note = document.querySelector('#heroTop3 .top3-note');
  const items = [...document.querySelectorAll('#heroTop3 .top3-item')];
  const lines = el => {
    if (!el) return 0;
    const r = document.createRange(); r.selectNodeContents(el);
    return new Set([...r.getClientRects()].filter(x => x.width > 1).map(x => Math.round(x.top))).size;
  };
  const hrs = document.querySelector('#heroDarkHours');
  const nw = hrs ? [...hrs.querySelectorAll('.nw')].map(s => s.getClientRects().length) : [];
  const basis = document.querySelector('#heroScoreBasis');
  return JSON.stringify({
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    cardW: Math.round(card.getBoundingClientRect().width),
    headText: head ? head.innerText.replace(/\s+/g, ' ').trim() : '',
    headLines: lines(head),
    headH: head ? Math.round(head.getBoundingClientRect().height) : 0,
    noteText: note ? note.innerText.replace(/\s+/g, ' ').trim() : '',
    noteLines: lines(note),
    noteH: note ? Math.round(note.getBoundingClientRect().height) : 0,
    nItems: items.length,
    items: items.map(it => ({t: it.innerText.replace(/\s+/g, ' ').trim().slice(0, 46),
      why: (it.querySelector('.top3-why') || {}).textContent || '',
      rank: (it.querySelector('.top3-rank') || {}).textContent || ''})),
    dark: hrs ? hrs.innerText.replace(/\s+/g, ' ').trim() : '',
    nwLines: nw,
    basisLines: lines(basis),
    basisH: basis ? Math.round(basis.getBoundingClientRect().height) : 0,
    aria: document.querySelector('#heroTop3').getAttribute('aria-label')
  });
}"""

JS_TIP = r"""(sel) => {
  const el = document.querySelector(sel);
  if (!el) return '{}';
  el.click();
  const tip = document.querySelector('.term-tip');
  return JSON.stringify({text: tip ? tip.textContent : '', cls: (el.className || '').toString()});
}"""


# ------------------------------------------------------------------ A 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.187 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 187), label)
    T.ok('A2 sw.js 캐시 2026-12-18.4 이상',
         bool(re.search(r"var VERSION = '(2026-12-18\.\d+|2026-12-(1[89]|[2-9]\d)\.\d|202[7-9]-\d\d-\d\d\.\d)'", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    # ① 머리글
    T.ok('A3 추천 목록 머리글·순서 문구', '오늘 밤 맨눈 추천' in app and '지금 보기 좋은 순' in app and
         'top3-head' in app, (app.count('오늘 밤 맨눈 추천'), app.count('지금 보기 좋은 순')))
    T.ok('A4 빈 목록에도 머리글', "top.innerHTML = topHead +" in app, '')
    # ② 눈금
    T.ok('A5 발치 눈금 네 조각', all(x in app for x in NOTE_PIECES),
         [x for x in NOTE_PIECES if x not in app])
    T.ok('A6 눈금은 목록 뒤에 한 번', app.count('class="top3-note"') == 1 and "}).join('') + topNote" in app, '')
    T.ok('A7 머리글·눈금 스타일', all(x in css for x in ['.top3-head', '.top3-order', '.top3-note', '.nw']),
         [x for x in ['.top3-head', '.top3-order', '.top3-note', '.nw'] if x not in css])
    T.ok('A8 목록 묶음에 이름(aria-label)', 'aria-label="오늘 밤 맨눈 추천"' in home and
         'role="group"' in home[home.find('heroTop3') - 200:home.find('heroTop3') + 60], '')
    # ③ 지수 탭 설명에 네 단계
    seg = home[home.find('sum-label term'):home.find('sum-label term') + 700]
    T.ok('A9 관측 지수 탭 설명에 네 단계 눈금', all(t in seg for t in TIERS) and '0~100점' in seg,
         [t for t in TIERS if t not in seg])
    T.ok('A10 등급 배지 title 도 같은 네 단계', all(t in app for t in TIERS) and
         "tierEl.title = '점수 '" in app, '')
    # ④ 1280 고아 줄
    T.ok('A11 어두운 시간 줄이 값 단위로 끊김', "hm(noMoon)" in app and
         "'<span class=\"nw\">' + hoursToHM(h)" in app, '')
    # ⑤ 달 출/몰 탭 설명
    T.ok('A12 「월출 / 월몰」에 탭 설명', '월출 / 월몰</span>' in home and '뜨는 시각(월출)' in home, '')
    # ⑥ 시간대별 발치 설명
    T.ok('A13 시간대별 카드의 방위·고도·등급 설명', '「북동 84°」처럼 적힌 값은 방위·고도' in home and
         '겉보기 등급(작을수록 밝음)' in home, '')
    # 단일 파일판·문서
    T.ok('A14 단일 파일판에도 같은 문구', all(x in single for x in ['오늘 밤 맨눈 추천', '지금 보기 좋은 순',
         "'」는 방위·고도'", '「북동 84°」처럼 적힌 값은']) and '뜨는 시각(월출)' in single, '')
    T.ok('A15 README 첫 절이 v3.198', readme.lstrip().startswith('## 2026-12-19 11시') and '「v3.200」' in readme[:2800],
         readme[:60])
    T.ok('A16 공지 1번이 3.200', '\"v\": \"3.200\"' in notices[:600], notices[:120])
    n = re.search(r'생성 2026-12-19 · (\d+)개', notices)
    T.ok('A17 공지 개수 172개 이상', bool(n) and int(n.group(1)) >= 172, n.group(1) if n else None)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A18 %s 표기 v3.187' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.187|3\.18[89]|3\.19\d|3\.20\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 실측 390
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(JS_CARD))
    T.ok('B1 추천 목록 머리글 = 「오늘 밤 맨눈 추천」+「지금 보기 좋은 순」',
         d['headText'] == HEAD + ' ' + ORDER, d['headText'])
    T.ok('B2 머리글은 한 줄(18px)', d['headH'] <= 20, (d['headH'], d['headLines']))
    T.ok('B3 발치 눈금 네 조각이 그대로 읽힘', all(x in d['noteText'] for x in NOTE_PIECES), d['noteText'])
    T.ok('B4 눈금은 390에서 두 줄 이내', 1 <= d['noteLines'] <= 2 and d['noteH'] <= 40, (d['noteLines'], d['noteH']))
    T.ok('B5 추천 3줄 — 번호·이름·방위 고도·막대', d['nItems'] == 3 and
         [x['rank'] for x in d['items']] == ['1', '2', '3'] and all(x['why'] for x in d['items']), d['items'][:2])
    T.ok('B6 가로 넘침 0', d['over'] == 0, d['over'])
    T.ok('B7 어두운 시간 값 그대로(약 H시간 M분 · 달 없는 시간 …)',
         bool(re.search(r'^약 \d+시간 \d+분 · (달 없는 시간 \d+시간 \d+분|달 없는 시간 거의 없음|달이 밤새 떠 있습니다)$', d['dark'])),
         d['dark'])
    T.ok('B8 390에서는 두 값이 갈라지지 않음', all(n == 1 for n in d['nwLines']), d['nwLines'])
    T.ok('B9 390 콘솔 오류 0', not errs, errs[:2])
    ctx.close()

    # 탭 설명 — 달 출/몰
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2200)
    tip = json.loads(pg.evaluate(JS_TIP, '#heroSummary .sum-side-row .term'))
    T.ok('B10 「월출 / 월몰」을 누르면 뜨는/지는 시각 설명', '뜨는 시각(월출)' in tip['text'] and '지는 시각(월몰)' in tip['text'],
         tip['text'][:80])
    tip2 = json.loads(pg.evaluate(JS_TIP, '#heroSummary .sum-score .sum-label.term'))
    T.ok('B11 「오늘 밤 관측 지수」를 누르면 네 단계 눈금', all(t in tip2['text'] for t in TIERS) and '0~100점' in tip2['text'],
         tip2['text'][-90:])
    # 시간대별 발치
    foot = pg.evaluate("() => (document.querySelector('#hourlyPlan') ? document.querySelector('#hourlyPlan').closest('.panel').querySelector('.panel-foot').innerText : '')")
    T.ok('B12 시간대별 발치에 방위·고도·겉보기 등급 설명', '「북동 84°」처럼 적힌 값은 방위·고도' in foot and '겉보기 등급' in foot, foot[:90])
    T.ok('B13 390 콘솔 오류 0 (탭 설명)', not errs, errs[:2])
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(2000)
        d = json.loads(pg.evaluate(JS_CARD))
        T.ok('C%d 머리글 한 줄 · 넘침 0' % w, d['headH'] <= 21 and d['over'] == 0,
             (d['headH'], d['over']))
        maxl = 3 if w < 768 else 2
        T.ok('C%d 눈금 %d줄 이내' % (w, maxl), 1 <= d['noteLines'] <= maxl and d['noteH'] <= (56 if w < 768 else 40),
             (d['noteLines'], d['noteH']))
        T.ok('C%d 추천 3줄 그대로' % w, d['nItems'] == 3, d['nItems'])
        T.ok('C%d 어두운 시간 값이 줄에서 갈라지지 않음' % w, all(n == 1 for n in d['nwLines']), d['nwLines'])
        T.ok('C%d 관측 지수 근거(밤 평균 구름·달)가 한 줄' % w, d['basisH'] <= 16,
             (d['basisH'], d['basisLines'], d['cardW']))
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
