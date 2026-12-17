#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.172 → v3.173 — ☀️ 폰 라이브 하늘 「지금은 낮」 칩 · 📘 사용 설명서의 폰에서 찾을 수 없는 안내 · 조작 사전 개수

  12시 낮 정기 회차. 실브라우저(390·360)로 안내 문구를 따라가 보니 세 가지가 어긋나 있었습니다.
  ① 폰 라이브 하늘 — 해가 떠 있어도 별이 그대로 보이는 밤하늘 팔레트(설계)인데,
     낮 안내(#liveDayHint)는 .live-foot 안에 있어 폰에서는 display:none 이었습니다.
     컴퓨터는 「지금 볼 수 있는 것」 카드가 그 자리에서 「지금은 낮이라…」를 말하지만
     폰은 ⚙ 조작 시트를 열어야만 보였습니다. → HUD 칩 줄에 「☀️ 지금은 낮」 칩(누르면 하늘 시각 카드).
  ② 사용 설명서 조작 사전 — 🔴 레드 「오른쪽 위 버튼(데스크톱은 R 키)」 · A− A+ 「헤더의 두 버튼」 ·
     🍪 쿠키 「더보기 → 빠른 실행」. 폰에는 머리말도 「빠른 실행」 묶음도 없습니다
     (v3.150 부터 레드·글자 크기는 ☰ 더보기 「화면」 줄, 쿠키는 「설정 · 실행」 묶음).
  ③ 조작 사전 개수 — 머리 「라이브 16 · 지도 7」 ↔ 묶음 배지 「17」·「6」 ↔ 실제 항목 18·7.

  A 판·소스 계약        — v3.173 · 캐시 2026-12-16.2 · 칩/설명서 규칙 · 단일 파일판
  B 사용 설명서          — 배지 = 항목 수 · 머리 숫자 = 배지 · 폰 안내 길 · 넘침 0
  C 폰 라이브 낮 칩      — 390/360/320 자리·겹침 0 · 누르면 하늘 시각 · 22시 숨김 · 레드라이트
  D 전수                — 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3173.py
  실서버: python3 tools/test_v3173.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3173_remote' if REMOTE else 'v3173')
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


def _no_blue(c):
    return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))


# ---------------------------------------------------------------- 계측 JS
MANUAL = r"""() => {
  const sec = document.getElementById('manual');
  const cats = [...sec.querySelectorAll('.op-cat')].map(c => {
    const h = c.querySelector('.op-cat-head');
    return { label: h ? h.textContent.replace(/\s+/g, ' ').trim() : '',
             badge: Number((c.querySelector('.op-cat-n') || {}).textContent || 0),
             items: c.querySelectorAll('.op-item').length };
  });
  const hs = [...sec.querySelectorAll('.mn-h')].filter(h => h.textContent.indexOf('조작 사전') >= 0);
  const small = hs.length ? (hs[0].querySelector('small') || {}).textContent || '' : '';
  const txt = sec.innerText.replace(/\s+/g, ' ');
  return JSON.stringify({ cats: cats, small: small.trim(), txt: txt,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""

CHIP = r"""() => {
  const vis = e => e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 1;
  const g = sel => { const e = document.querySelector(sel); if (!e) return null;
    const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right), vis: vis(e), hidden: !!e.hidden,
             disp: c.display, color: c.color, bg: c.backgroundColor, bc: c.borderColor,
             t: (e.textContent || '').replace(/\s+/g, ' ').trim() }; };
  const hud = document.querySelector('.live-hud-top');
  const chips = [...document.querySelectorAll('.live-hud-top .live-chip')].filter(vis).map(e => {
    const r = e.getBoundingClientRect();
    return { id: e.id, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width),
             h: Math.round(r.height), b: Math.round(r.bottom), r: Math.round(r.right) };
  });
  const stage = document.getElementById('liveStage');
  const sr = stage ? stage.getBoundingClientRect() : null;
  return JSON.stringify({ chip: g('#liveDayChip'), art: g('#liveArtChip'), deep: g('#liveDeepChip'),
    hud: g('.live-hud-top'), chips: chips,
    stage: sr ? { x: Math.round(sr.x), y: Math.round(sr.y), w: Math.round(sr.width), h: Math.round(sr.height) } : null,
    cardHidden: document.getElementById('liveTimeCard').hidden,
    timeExpanded: (document.getElementById('liveTimeBtn') || {}).getAttribute
      ? document.getElementById('liveTimeBtn').getAttribute('aria-expanded') : null,
    red: document.body.classList.contains('red'),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""


def _overlap(a, b):
    return not (a['r'] <= b['x'] or b['r'] <= a['x'] or a['b'] <= b['y'] or b['b'] <= a['y'])


def _set_time(pg, hhmm):
    """하늘 시각 카드의 시각 칸을 바꿔 그 시각의 하늘로 (낮/밤을 실제 시계와 무관하게 확인)."""
    pg.evaluate("""(v) => {
      const card = document.getElementById('liveTimeCard');
      if (card && card.hidden) { const b = document.getElementById('liveTimeBtn'); if (b) b.click(); }
      const t = document.getElementById('ltcTime');
      t.value = v; t.dispatchEvent(new Event('change', { bubbles: true }));
    }""", hhmm)
    pg.wait_for_timeout(900)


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
    T.ok('A1 판 표기 v3.173 이상', _vnum(label) >= _vnum('v3.173'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-16.2 이상', _swnum(swv) >= _swnum('2026-12-16.2'), swv)

    T.ok('A3 README 머리말이 v3.173 이상', _vnum(readme.split('\n')[0]) >= _vnum('v3.173'),
         readme.split('\n')[0][:90])

    T.ok('A4 index.html — HUD 칩 줄에 #liveDayChip(기본 hidden · 누르면 시각 카드)',
         'id="liveDayChip"' in idx and '☀️ 지금은 낮' in idx
         and '<button class="live-chip live-daychip" id="liveDayChip" type="button" hidden' in idx,
         '')

    # v3.174 계약 갱신 — 칩이 「🌆 아직 박명」도 맡으면서 켜고 끄는 줄이 `if (dayChip) { ... }` 안으로 들어갔습니다.
    T.ok('A5 app.js — 해 고도 −17.6° 기준으로 낮 칩·안내를 함께 켜고 끔',
         'const dayNow = sunAlt > -17.6;' in app and "dayChip.hidden = !dayNow;" in app
         and "if (hint) hint.hidden = !dayNow;" in app, '')

    T.ok('A6 app.js — 낮 칩을 누르면 하늘 시각 카드를 엶',
         "const dayChip = $('#liveDayChip');\n    if (dayChip) dayChip.addEventListener('click', function () { setLiveTimeCard(true); });" in app,
         '')

    T.ok('A7 styles.css — 낮 칩은 폰 라이브 HUD 에서만 보이고 [hidden]·레드라이트 규칙이 있음',
         '.live-daychip { display: none; }' in cst
         and 'html[data-layout="mobile"] #live .live-hud-top .live-daychip[hidden] { display: none; }' in cst
         and 'body.red #live .live-hud-top .live-daychip' in cst, '')

    T.ok('A8 단일 파일판에도 낮 칩·규칙이 들어감',
         'id="liveDayChip"' in single and 'const dayNow = sunAlt > -17.6;' in single
         and '.live-daychip { display: none; }' in single, '')

    # 설명서 개수 — 머리 <small> 과 배지, 그리고 실제 항목 수
    m = re.search(r'조작 사전 <small>([^<]+)</small>', idx)
    small = m.group(1) if m else ''
    T.ok('A9 설명서 머리 숫자 — 라이브 19 · 지도 7 · 달력 2 · 공통 9',
         '라이브 19' in small and '지도 7' in small and '달력 2' in small and '공통 9' in small, small)
    heads = re.findall(r'op-cat-head.*?op-cat-n">(\d+)</span></p>\s*<ul class="op-list">(.*?)</ul>', idx, re.S)
    counted = all(int(n) == c.count('class="op-item"') for n, c in heads)
    T.ok('A10 설명서 배지 숫자 == 묶음 항목 수 (19·7·2·9)',
         len(heads) == 4 and counted and [int(n) for n, _ in heads] == [19, 7, 2, 9],
         [(n, c.count('class="op-item"')) for n, c in heads])

    T.ok('A11 설명서 — 폰에서 찾을 수 없는 자리(오른쪽 위·헤더의 두 버튼·빠른 실행)를 고침',
         '오른쪽 위 버튼(데스크톱은 R 키)' not in idx and '헤더의 두 버튼으로' not in idx
         and '빠른 실행' not in idx
         and '폰은 ☰ 더보기 「화면」 줄의 「🔴 레드」' in idx
         and '폰은 ☰ 더보기 「화면」 줄의 A− · A+' in idx
         and '「설정 · 실행」의 「🍪 떠다니는 우주 쿠키」' in idx, '')

    # v3.174 계약 갱신 — 같은 항목이 「🌆 아직 박명」까지 맡으면서 제목이 「낮·박명에는 밤하늘 기준 안내」로.
    T.ok('A12 설명서 — 새 「☀️ 지금은 낮」 항목이 라이브 묶음에 있음',
         '<kbd>☀️ 지금은 낮</kbd>' in idx and '낮·박명에는 밤하늘 기준 안내' in idx, '')


# ------------------------------------------------------------------ B 사용 설명서
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1000)
    d = J(pg.evaluate(MANUAL))
    pg.evaluate("() => { const e = [...document.querySelectorAll('#manual .mn-h')].find(h => h.textContent.indexOf('조작 사전') >= 0); if (e) e.scrollIntoView({ block: 'start' }); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(SHOT / ('%sm390_manual_counts.png' % ('r_' if REMOTE else ''))))

    T.ok('B1 390 — 묶음 배지 = 실제 항목 수 (19·7·2·9)',
         [c['badge'] for c in d['cats']] == [19, 7, 2, 9]
         and all(c['badge'] == c['items'] for c in d['cats']),
         [(c['label'][:16], c['badge'], c['items']) for c in d['cats']])
    T.ok('B2 390 — 머리 <small> 숫자가 배지와 같다',
         '라이브 19' in d['small'] and '지도 7' in d['small']
         and '달력 2' in d['small'] and '공통 9' in d['small'], d['small'])
    T.ok('B3 390 — 폰 안내 길 — 레드·글자 크기는 「화면」 줄, 쿠키는 「설정 · 실행」',
         '폰은 ☰ 더보기 「화면」 줄의 「🔴 레드」' in d['txt']
         and '폰은 ☰ 더보기 「화면」 줄의 A− · A+' in d['txt']
         and '☰ 더보기 → 「설정 · 실행」의 「🍪 떠다니는 우주 쿠키」' in d['txt'],
         '')
    T.ok('B4 390 — 「☀️ 지금은 낮」 항목이 보인다 · 빠른 실행 0건',
         '☀️ 지금은 낮' in d['txt'] and '낮·박명에는 밤하늘 기준 안내' in d['txt']
         and '빠른 실행' not in d['txt'], '')
    T.ok('B5 390 — 설명서 가로 넘침 0 · 콘솔 오류 0', d['over'] == 0 and not errs,
         {'over': d['over'], 'errs': errs[:2]})
    ctx.close()

    # 1280 데스크톱에서도 같은 숫자
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#manual', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1400)
    d2 = J(pg.evaluate(MANUAL))
    T.ok('B6 1280 — 같은 배지 19·7·2·9 · 머리 숫자 일치 · 넘침 0 · 오류 0',
         [c['badge'] for c in d2['cats']] == [19, 7, 2, 9] and '라이브 19' in d2['small']
         and d2['over'] == 0 and not errs, {'small': d2['small'], 'errs': errs[:2]})
    ctx.close()


# ------------------------------------------------------------------ C 폰 라이브 낮 칩
def part_c(br, base):
    # 390 — 12:00(낮)으로 두고 확인
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    _set_time(pg, '12:00')
    d = J(pg.evaluate(CHIP))
    pg.screenshot(path=str(SHOT / ('%sm390_live_day_chip.png' % ('r_' if REMOTE else ''))))

    T.ok('C1 390 12:00 — 「☀️ 지금은 낮」 칩이 보인다 · HUD 맨 윗줄 안',
         d['chip'] and d['chip']['vis'] and '지금은 낮' in d['chip']['t']
         and d['chip']['y'] == d['hud']['y'] and d['chip']['b'] <= d['hud']['b'] + 1
         and d['stage'] and d['chip']['y'] >= d['stage']['y']
         and d['chip']['r'] <= d['stage']['x'] + d['stage']['w'],
         {'chip': d['chip'], 'hud': d['hud'], 'stage': d['stage']})
    T.ok('C2 390 12:00 — 다른 HUD 칩·별자리 그림 칩·딥스카이 칩과 겹침 0',
         all(not _overlap(d['chip'], c) for c in d['chips'] if c['id'] != 'liveDayChip')
         and not _overlap(d['chip'], d['art']) and not _overlap(d['chip'], d['deep']),
         {'chip': d['chip'], 'chips': d['chips'], 'art': d['art'], 'deep': d['deep']})
    # v3.182 — HUD 칩을 손끝 크기(30px)로 키운 판에 맞춰 기대값을 30 으로 옮겼습니다
    #          (「지금은 낮/박명」 칩도 같은 .live-chip 이라 함께 30px).
    T.ok('C3 390 — 칩 높이 30px(다른 HUD 칩과 같음) · 가로 넘침 0',
         d['chip']['h'] == 30 and d['over'] == 0,
         {'h': d['chip']['h'], 'over': d['over']})

    # 누르면 하늘 시각 카드가 열립니다
    pg.click('#liveDayChip')
    pg.wait_for_timeout(600)
    d2 = J(pg.evaluate(CHIP))
    pg.screenshot(path=str(SHOT / ('%sm390_live_day_chip_card.png' % ('r_' if REMOTE else ''))))
    T.ok('C4 390 — 칩을 누르면 하늘 시각 카드가 열린다(aria-expanded true)',
         d2['cardHidden'] is False and d2['timeExpanded'] == 'true',
         {'hidden': d2['cardHidden'], 'exp': d2['timeExpanded']})

    # 22시 프리셋 → 밤 → 칩 숨김
    pg.locator('#ltcPresets [data-ltc="22"]').click()
    pg.wait_for_timeout(900)
    d3 = J(pg.evaluate(CHIP))
    T.ok('C5 390 22:00 — 밤에는 칩이 숨는다(display none)',
         d3['chip']['hidden'] is True and d3['chip']['vis'] is False,
         {'hidden': d3['chip']['hidden'], 'disp': d3['chip']['disp']})
    pg.screenshot(path=str(SHOT / ('%sm390_live_night_no_chip.png' % ('r_' if REMOTE else ''))))

    # 다시 12:00 → 칩이 돌아옴
    _set_time(pg, '12:00')
    d4 = J(pg.evaluate(CHIP))
    T.ok('C6 390 다시 12:00 — 칩이 돌아온다', d4['chip']['vis'] is True, d4['chip'])
    T.ok('C7 390 — 콘솔 오류 0', not errs, errs[:3])

    # 레드라이트 — 칩이 붉은 톤(파란 우세 0)
    pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b) b.click(); }")
    pg.wait_for_timeout(800)
    dr = J(pg.evaluate(CHIP))
    pg.screenshot(path=str(SHOT / ('%sm390_live_day_chip_red.png' % ('r_' if REMOTE else ''))))
    T.ok('C8 레드라이트 — 낮 칩 글자·면·테두리 파란 우세 0',
         dr['red'] and _no_blue(dr['chip']['color']) and _no_blue(dr['chip']['bg']) and _no_blue(dr['chip']['bc']),
         {'color': dr['chip']['color'], 'bg': dr['chip']['bg'], 'bc': dr['chip']['bc']})
    ctx.close()

    # 360 — 겹침 0 · 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(360, 800), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    _set_time(pg, '12:00')
    d = J(pg.evaluate(CHIP))
    pg.screenshot(path=str(SHOT / ('%sm360_live_day_chip.png' % ('r_' if REMOTE else ''))))
    T.ok('C9 360 — 칩이 보이고 다른 HUD 칩·그림/딥스카이 칩과 겹침 0 · 넘침 0',
         d['chip']['vis'] and all(not _overlap(d['chip'], c) for c in d['chips'] if c['id'] != 'liveDayChip')
         and not _overlap(d['chip'], d['art']) and not _overlap(d['chip'], d['deep']) and d['over'] == 0,
         {'chip': d['chip'], 'art': d['art'], 'deep': d['deep'], 'over': d['over']})
    T.ok('C10 360 — 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 320 — 가장 좁은 화면: 칩이 줄을 넘어가도 겹침 0 (HUD 높이를 그림·딥스카이 칩이 따라감)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(320, 640), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    _set_time(pg, '12:00')
    d = J(pg.evaluate(CHIP))
    T.ok('C11 320 — 칩 보임 · HUD 아래로 그림/딥스카이 칩이 비켜남 · 겹침 0 · 넘침 0',
         d['chip']['vis'] and d['art']['y'] >= d['hud']['b'] - 1 and d['deep']['y'] >= d['hud']['b'] - 1
         and all(not _overlap(d['chip'], c) for c in d['chips'] if c['id'] != 'liveDayChip')
         and not _overlap(d['chip'], d['art']) and not _overlap(d['chip'], d['deep'])
         and d['over'] == 0,
         {'chip': d['chip'], 'hud': d['hud'], 'art': d['art'], 'deep': d['deep'], 'over': d['over']})
    ctx.close()

    # 1280 데스크톱 — 칩은 숨김(기존 「지금 볼 수 있는 것」 카드·안내 그대로)
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1400)
    _set_time(pg, '12:00')
    dd = J(pg.evaluate(CHIP))
    hint = pg.evaluate("""() => { const h=document.getElementById('liveDayHint'); return {exists:!!h, hidden: h?h.hidden:null}; }""")
    T.ok('C12 1280 — 데스크톱에는 낮 칩을 띄우지 않는다(기존 #liveDayHint 안내는 그대로)',
         dd['chip']['vis'] is False and hint['exists'] is True and hint['hidden'] is False,
         {'chip': dd['chip']['disp'], 'hint': hint})
    ctx.close()


# ------------------------------------------------------------------ D 전수
def part_d(br, base):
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
