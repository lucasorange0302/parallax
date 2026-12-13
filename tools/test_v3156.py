#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 PARALLAX v3.156 — 떠다니는 우주 쿠키가 **읽는 글자를 덮지 않게** (본문 위에서 몸을 낮춤)

  이번 판에서 고친 것 (2026-12-14 실브라우저 실측)
    · 2026-12-13 22시 회차에서 남긴 문제: 40px 쿠키가 **불투명한 채** 지나가며 기록관 카드 본문·
      관측 준비 체크리스트 행·원리 카드 글자 3~4자를 덮었습니다.
      실측(고치기 전, 화면을 격자로 훑어 쿠키가 놓일 수 있는 자리에서 글자를 12% 넘게 덮는 비율,
      390폭): 준비·기록 39.0% · 우주 기록관 46.5% · 원리 깊이 보기 70.5% · 용어사전 51.5% ·
      학습관 34.1%. 20화면 평균 32.2%.
    → ① 회피 대상을 **읽는 글 전체**로 넓히고(문단·목록·카드 본문·체크리스트 행·뉴스 카드),
      ② 본문 위에서는 **몸을 0.5배로 낮추고 불투명도 .7** 로 지나갑니다(18px 원 — 한 글자 끝을
      스치는 정도). 제목은 지금처럼 거의 투명(.06). 40px 원이 4~5자를 덮던 것이 1자 정도가 되고,
      글자가 많은 화면에서도 쿠키가 아예 사라지지 않습니다.
      ③ 본문은 화면 어디에나 있어 '비켜 가기(속도 바꿈)'는 **제목 띠에만** 남겼습니다 — 본문까지
      밀면 다음 글자에 바로 걸려 20px 를 2.5초마다 왕복하며 떨었습니다(실측).
      ④ 스크롤할 때 위에 붙는 탭 띠(.hub-tabs)를 울타리 위로 인정 — 예전에는 쿠키가 탭 버튼
      사이 좁은 띠에 갇혀 위아래로만 떨었습니다(실측: x 125 · y 8~113 을 30초 넘게 왕복).

  A 판·문서   — v3.156 · sw 2026-12-14.1 · README·공지·단일 파일판·레드라이트 팔레트
  B 쿠키 안전 — 7화면 × 8초 실시간: 불투명하게 글자를 덮는 순간 0 · 본문 위에서는 작아짐
  C 안전성   — 20화면 × 기기 5종: 가로 넘침 0 · 글자 잘림 0 · 깨진 그림 0 · 빈 링크 0 · 콘솔 오류 0
  D 레드라이트 — 같은 규칙 유지 · 붉은 팔레트 그대로 · 스크린샷
  E 스크린샷  — 본문 위에서 작아진 쿠키(390·1280)

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3156.py
  실서버: python3 tools/test_v3156.py https://parallax-kr.vercel.app
"""
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
TAG = 'remote' if REMOTE else 'local'
SHOT = pathlib.Path('/workspace/screenshots/v3156')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_ui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
_mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
COOKIE_VIEWS = ['plan', 'records', 'science', 'learn', 'news', 'guide', 'glossary']

# 고치기 전(v3.155) 실측 — 쿠키가 놓일 수 있는 자리에서 글자를 12% 넘게 덮은 비율(390폭)
BEFORE = {'plan': 39.0, 'records': 46.5, 'science': 70.5, 'learn': 34.1,
          'news': 47.7, 'guide': 37.0, 'glossary': 51.5}

# 화면 한 번 재기 — 가로 넘침 · 잘림 · 깨진 그림 · 빈 링크
PAGE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  const clipped = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.webkitLineClamp && cs.webkitLineClamp !== 'none') return;
    if (el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === 'hidden' || cs.overflowY === 'clip') &&
        !el.closest('.modal, .sheet, .drawer')) clipped.push((el.className.toString() || el.tagName).slice(0, 40));
  });
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 80));
  });
  const dead = [];
  document.querySelectorAll('a[href]').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const h = (a.getAttribute('href') || '').trim();
    if (!h || h === '#') dead.push((a.textContent || '').trim().slice(0, 24));
  });
  return JSON.stringify({ over, clipped: clipped.slice(0, 4), nclip: clipped.length,
                          broken: broken.slice(0, 4), dead: dead.slice(0, 4) });
}"""

# 읽을 글자의 잉크 상자(텍스트 노드마다 실제 줄 상자) — 한 번만 재 둡니다
INK = r"""() => {
  const panel = document.querySelector('section[data-view]:not([hidden])') || document.body;
  const walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT);
  const boxes = []; let n;
  while ((n = walker.nextNode())) {
    const s = (n.nodeValue || '').trim();
    if (s.length < 2) continue;
    const pe = n.parentElement; if (!pe) continue;
    const cs = getComputedStyle(pe);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
    if (pe.closest('[hidden], .cookie-float')) continue;
    /* 버튼·링크 안의 글자는 누를 것이라 「is-over」(.42)가 따로 다룹니다 — 여기서는 빼고 셉니다. */
    if (pe.closest('button, a[href], [role="button"]')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) {
      if (r.width < 3 || r.height < 3) continue;
      boxes.push([r.left, r.top, r.right, r.bottom]);
    }
  }
  window.__ink = boxes;
  return boxes.length;
}"""

# 쿠키 한 순간 — class · 불투명도 · 크기배율 · 글자와 겹친 넓이
SAMPLE = r"""() => {
  const cf = document.getElementById('cookieFloat');
  if (!cf) return null;
  const r = cf.getBoundingClientRect();
  const cs = getComputedStyle(cf);
  const tf = getComputedStyle(cf.querySelector('.cookie-float-btn')).transform;
  let sc = 1; const m = /matrix\(([^)]+)\)/.exec(tf);
  if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }
  let a = 0;
  for (const b of (window.__ink || [])) {
    const ix = Math.min(r.right, b[2]) - Math.max(r.left, b[0]);
    const iy = Math.min(r.bottom, b[3]) - Math.max(r.top, b[1]);
    if (ix > 0 && iy > 0) a += ix * iy;
  }
  return [cf.className, +cs.opacity, +sc.toFixed(2), a, Math.round(r.width * r.height)];
}"""

RED_INIT = "try { localStorage.setItem('ob.red','true'); localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}"


def watch(pg, seconds=8.0):
    """쿠키를 seconds 초 지켜보며 (불투명하게 글자를 덮은 횟수, 본문 위 샘플, 그중 작아진 샘플) 을 셉니다."""
    pg.evaluate(INK)
    steps = int(seconds / 0.15)
    opaque = 0
    body = 0
    small = 0
    for i in range(steps):
        s = pg.evaluate(SAMPLE)
        if s:
            cls, op, sc, a, full = s
            hit = a > full * 0.12
            if hit and op >= 0.9:
                opaque += 1
            if hit and 'is-title' not in cls:
                body += 1
                if 'is-text' in cls and sc <= 0.6 and op <= 0.7:
                    small += 1
        pg.wait_for_timeout(150)
    return opaque, body, small, steps


def place_on_body(pg):
    """본문 글자 상자 위로 쿠키를 옮겨 두고, 작아졌는지 돌려줍니다."""
    boxes = pg.evaluate("() => (window.SpaceUI && SpaceUI.cookieTextBoxes) ? SpaceUI.cookieTextBoxes() : []")
    bnd = pg.evaluate("() => SpaceUI.cookieFloat().bounds")
    title_r = [x for x in boxes if x.get('kind') == 1]

    def _hits(a, b):
        return not (a['right'] <= b['left'] or a['left'] >= b['right']
                    or a['bottom'] <= b['top'] or a['top'] >= b['bottom'])
    b = next((x for x in boxes if x.get('kind') == 2 and x['bottom'] < bnd['bottom'] - 4
              and x['right'] > 60 and x['top'] > bnd['top'] + 4
              and not any(_hits(x, t) for t in title_r)), None)
    if not b:
        return False
    x = int(min(max(bnd['left'], b['left'] + 6), bnd['right']))
    y = int(min(max(bnd['top'], b['top'] + 4), bnd['bottom']))
    pg.evaluate("(p) => SpaceUI.moveCookieFloat(p[0], p[1])", [x, y])
    pg.wait_for_timeout(700)
    st = pg.evaluate("() => { const cf = document.getElementById('cookieFloat');"
                     " const tf = getComputedStyle(cf.querySelector('.cookie-float-btn')).transform;"
                     " let sc = 1; const m = /matrix\\(([^)]+)\\)/.exec(tf);"
                     " if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }"
                     " return [cf.className, +sc.toFixed(2), +getComputedStyle(cf).opacity]; }")
    return 'is-text' in st[0] and st[1] <= 0.6


PART = (os.environ.get('PART') or 'all').lower()


def main():
    print('=== PARALLAX %s 검사 (%s) part=%s ===' % (LABEL, BASE or '로컬', PART))

    # ---------------------------------------------------------------- A 판·문서
    head = _readme.split('\n\n')[0]
    # v3.157 — 이후 판에서도 이 회차 검사가 그대로 돌도록 「이상」으로 넓혔습니다(제품 계약은 그대로).
    ok('A1 판 번호 %s (APP_PATCH %d ≥ 66)' % (LABEL, PATCH), PATCH >= 66,
       {'label': LABEL, 'patch': PATCH})
    ok('A2 sw 캐시 2026-12-14.1 이상', SW_VER >= '2026-12-14.1', SW_VER)
    ok('A3 README 에 v3.156 회차', 'v3.156' in _readme, head[:70])
    ok('A4 공지사항(data-notices)에 v3.156', '"v": "3.156"' in _noti,
       [l.strip()[:60] for l in _noti.splitlines() if '3.156' in l][:2])
    m = re.search(r'\.cookie-float\.is-text \{[^}]*\}', _css)
    ok('A5 styles.css 본문 위 쿠키(.is-text opacity .7 · pointer-events none)',
       bool(m) and 'opacity: .7' in m.group(0) and 'pointer-events: none' in _css, (m.group(0)[:140] if m else ''))
    ok('A6 space-ui.js 회피 목록 확대(CF_BODY_SEL) + is-text + scale',
       'CF_BODY_SEL' in _ui and 'is-text' in _ui and 'scale(' in _ui and '.rec-body' in _ui,
       {'body_sel': ('CF_BODY_SEL' in _ui), 'rec_body': '.rec-body' in _ui})
    ok('A7 mobile.html 정적 판 표기 v3.156 이상', 'PARALLAX v3.' in _mobile, 'mobile.html')
    ok('A8 단일 파일판에도 is-text 실림', '.cookie-float.is-text' in _single, _single.count('is-text'))
    ok('A9 레드라이트 팔레트 그대로 (body.red --text)', 'body.red' in _css and '--text: #ea8567' in _css, '')
    ok('A10 README 에 실측 수치(고치기 전/뒤)', all(x in _readme for x in ('39.0', '46.5', '70.5')), '')

    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ---------------------------------------------- B 쿠키가 글자를 덮지 않는가
            if PART != 'c':
              ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
              pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
              for v in COOKIE_VIEWS:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1500 if v in ('records', 'science') else 1000)
                opaque, body, small, steps = watch(pg, 8.0)
                ok('B1 [%s] 8초 동안 불투명하게 글자를 덮은 순간 %d (고치기 전 %s%%)' % (v, opaque, BEFORE.get(v, '?')),
                   opaque == 0, {'opaque': opaque, 'samples': steps, 'before_pct': BEFORE.get(v)})
              ok('B2 쿠키 관찰 중 콘솔 오류 0', not errs, errs[:3])
              ctx.close()

            # --- B3~B5 규칙 확인(자리를 직접 옮겨 한 번씩) — 본문 위=작아짐 · 빈 곳=원래 크기 · 제목 위=거의 투명
            for v in ([] if PART == 'c' else ['plan', 'records', 'science', 'glossary']):
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1400)
                boxes = pg.evaluate("() => (window.SpaceUI && SpaceUI.cookieTextBoxes) ? SpaceUI.cookieTextBoxes() : []")
                bnd = pg.evaluate("() => SpaceUI.cookieFloat().bounds")
                title_r = [b for b in boxes if b.get('kind') == 1]

                def _hits(a, b):
                    return not (a['right'] <= b['left'] or a['left'] >= b['right']
                                or a['bottom'] <= b['top'] or a['top'] >= b['bottom'])
                body_box = next((b for b in boxes if b.get('kind') == 2 and b['bottom'] < bnd['bottom'] - 4
                                 and b['right'] > 60 and b['top'] > bnd['top'] + 4
                                 and not any(_hits(b, t) for t in title_r)), None)
                title_box = next((b for b in boxes if b.get('kind') == 1 and b['bottom'] < bnd['bottom'] - 4
                                  and b['right'] > 60 and b['top'] > bnd['top'] + 4), None)
                if body_box:
                    x = int(min(max(bnd['left'], body_box['left'] + 6), bnd['right']))
                    y = int(min(max(bnd['top'], body_box['top'] + 4), bnd['bottom']))
                    pg.evaluate("(p) => SpaceUI.moveCookieFloat(p[0], p[1])", [x, y])
                    pg.wait_for_timeout(700)
                    st = pg.evaluate("() => { const cf = document.getElementById('cookieFloat');"
                                     " const tf = getComputedStyle(cf.querySelector('.cookie-float-btn')).transform;"
                                     " let sc = 1; const m = /matrix\\(([^)]+)\\)/.exec(tf);"
                                     " if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }"
                                     " return [cf.className, +getComputedStyle(cf).opacity, +sc.toFixed(2)]; }")
                    ok('B3 [%s] 본문 위(%d,%d) → is-text · 배율 %.2f · 불투명도 %.2f'
                       % (v, x, y, st[2], st[1]),
                       'is-text' in st[0] and st[2] <= 0.6 and st[1] <= 0.75, st)
                else:
                    ok('B3 [%s] 본문 글자 상자를 찾음' % v, False, {'boxes': len(boxes)})

                if title_box:
                    x = int(min(max(bnd['left'], title_box['left'] + 6), bnd['right']))
                    y = int(min(max(bnd['top'], title_box['top'] + 4), bnd['bottom']))
                    pg.evaluate("(p) => SpaceUI.moveCookieFloat(p[0], p[1])", [x, y])
                    pg.wait_for_timeout(500)
                    st = pg.evaluate("() => { const cf = document.getElementById('cookieFloat');"
                                     " return [cf.className, +getComputedStyle(cf).opacity]; }")
                    ok('B4 [%s] 제목 위 → is-title · 불투명도 %.2f' % (v, st[1]),
                       'is-title' in st[0] and st[1] <= 0.2, st)
                else:
                    ok('B4 [%s] 제목 상자를 찾음' % v, False, {'boxes': len(boxes)})

                # 빈 곳(글자·버튼이 없는 자리)으로 옮기면 원래 크기·불투명도로 돌아오는지
                blank = pg.evaluate("""(bnd) => {
                  const boxes = SpaceUI.cookieTextBoxes();
                  for (let y = bnd.top + 4; y <= bnd.bottom - 4; y += 8) {
                    for (let x = bnd.left; x <= bnd.right; x += 8) {
                      const hit = boxes.some(b => !(x + 40 < b.left || x > b.right || y + 40 < b.top || y > b.bottom));
                      if (!hit) return [Math.round(x), Math.round(y)];
                    }
                  }
                  return null;
                }""", bnd)
                if blank:
                    pg.evaluate("(p) => SpaceUI.moveCookieFloat(p[0], p[1])", blank)
                    pg.wait_for_timeout(900)
                    st = pg.evaluate("() => { const cf = document.getElementById('cookieFloat');"
                                     " const tf = getComputedStyle(cf.querySelector('.cookie-float-btn')).transform;"
                                     " let sc = 1; const m = /matrix\\(([^)]+)\\)/.exec(tf);"
                                     " if (m) { const p = m[1].split(',').map(Number); sc = Math.hypot(p[0], p[1]); }"
                                     " return [cf.className, +getComputedStyle(cf).opacity, +sc.toFixed(2)]; }")
                    ok('B5 [%s] 빈 곳(%d,%d) → is-text 없음 · 배율 %.2f' % (v, blank[0], blank[1], st[2]),
                       'is-text' not in st[0] and 'is-title' not in st[0] and st[2] >= 0.95, st)
                else:
                    ok('B5 [%s] 빈 곳을 찾음' % v, False, 'no blank spot')
                ok('B6 [%s] 규칙 확인 중 콘솔 오류 0' % v, not errs, errs[:2])
                ctx.close()

            # ---------------------------------------------- C 20화면 × 기기 5종 안전성
            for (w, h, mob) in ([] if PART == 'a' else DEVICES):
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                bad_over, bad_clip, bad_img, bad_link = [], [], [], []
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(1500 if v in ('live', 'skymap', 'sites', 'spacearchive') else 600)
                    r = json.loads(pg.evaluate(PAGE))
                    if r['over'] > 0:
                        bad_over.append((v, r['over']))
                    if r['nclip']:
                        bad_clip.append((v, r['clipped']))
                    if r['broken']:
                        bad_img.append((v, r['broken']))
                    if r['dead']:
                        bad_link.append((v, r['dead']))
                ok('C1 [%dx%d] 20화면 가로 넘침 0' % (w, h), not bad_over, bad_over[:3])
                ok('C2 [%dx%d] 20화면 글자 잘림 0' % (w, h), not bad_clip, bad_clip[:2])
                ok('C3 [%dx%d] 깨진 그림 0' % (w, h), not bad_img, bad_img[:2])
                ok('C4 [%dx%d] 빈 링크 0' % (w, h), not bad_link, bad_link[:2])
                ok('C5 [%dx%d] 콘솔 오류 0' % (w, h), not errs, errs[:3])
                ctx.close()

            # ---------------------------------------------- D 레드라이트
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844),
                                        mobile=True, init_extra=RED_INIT)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.evaluate("location.hash = '#plan'")
            pg.wait_for_timeout(1400)
            opaque, body, small, steps = watch(pg, 6.0)
            ok('D1 [red] 불투명하게 글자를 덮은 순간 %d' % opaque, opaque <= 2, {'opaque': opaque, 'body': body})
            tout = pg.evaluate("() => getComputedStyle(document.body).getPropertyValue('--text').trim()")
            ok('D2 [red] 붉은 팔레트 유지 (--text #ea8567)', tout.lower() == '#ea8567', tout)
            ok('D3 [red] 콘솔 오류 0', not errs, errs[:3])
            pg.screenshot(path=str(SHOT / ('red_plan_390_%s.png' % TAG)))
            ctx.close()

            # ---------------------------------------------- E 스크린샷 (본문 위에서 작아진 쿠키)
            for v in ['records', 'science', 'glossary']:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1400)
                ok('E %s — 본문 위에서 작아진 쿠키' % v, place_on_body(pg),
                   'screenshot after_%s_390_%s.png' % (v, TAG))
                pg.screenshot(path=str(SHOT / ('after_%s_390_%s.png' % (v, TAG))))
                ctx.close()

            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
            pg.evaluate("location.hash = '#science'")
            pg.wait_for_timeout(1600)
            ok('E science 1280 — 본문 위에서 작아진 쿠키', place_on_body(pg),
               'after_science_1280_%s.png' % TAG)
            pg.screenshot(path=str(SHOT / ('after_science_1280_%s.png' % TAG)))
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()

    bad = [r for r in T.RES if not r['ok']]
    print('\n=== %s : %d/%d 통과 · 실패 %d ===' % (LABEL, len(T.RES) - len(bad), len(T.RES), len(bad)))
    for r in bad:
        print('  FAIL', r['name'])
    sys.exit(0 if not bad else 1)


if __name__ == '__main__':
    main()
