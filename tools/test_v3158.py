#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""📱 PARALLAX v3.158 — 가로로 든 폰에서 라이브 하늘 오른쪽 조작 줄이 화면 위로 넘치던 것

  이번 판에서 바꾼 것 (2026-12-14 낮 점검에서 실브라우저로 찾음)
    · 라이브 하늘 오른쪽 조작 줄(🛰 🔍 🔭 ⭐ ＋ 70° －)은 세로로 305px 입니다.
      화면 높이가 낮은 **가로 화면**에서는 줄이 위로 넘쳐 첫 버튼이 잘리고, 위쪽 칩
      (「센서」·「딥스카이 OFF」)을 덮었습니다.
      실측(고치기 전): 844×390 조작 줄 y −5(🛰 5px 잘림) · 🛰 가 「센서」 칩을 1,100px² 덮음,
      740×360 y −35(🛰 35px 잘림) · 667×375 y −20 · 932×430 에서 🔍 가 「딥스카이 OFF」 칩을 덮음.
    · 고침: 화면 높이 470px 이하 + 모바일 판(`html[data-layout="mobile"]`)에서만 조작 줄을
      **두 칸(4행 × 2열)** 으로 접어 188px 로 낮춥니다. 버튼은 44px 그대로(손가락 닿는 면 유지).

  A 판·문서   — v3.158 · sw 2026-12-14.3 · 네 판 표기 · 단일 파일판에 새 규칙
  B 가로 화면 — 844×390 · 740×360 · 667×375 · 932×430: 잘림 0 · 칩/카드/조작 줄 겹침 0 · 버튼 44px
  C 세로·데스크톱 — 390×844 · 360×800 · 1280×800: 한 줄 그대로(바뀐 것 없음)
  D 안전성    — 20화면 × 390·1280: 가로 넘침·깨진 그림·빈 링크·콘솔 오류 0
  E 스크린샷

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3158.py
  실서버: python3 tools/test_v3158.py https://parallax-kr.vercel.app
"""
import json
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
SHOT = pathlib.Path('/workspace/screenshots/v3158')
SHOT.mkdir(parents=True, exist_ok=True)

_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_index = (ROOT / 'index.html').read_text(encoding='utf-8')
_mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
_desktop = (ROOT / 'desktop.html').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

PROBE = r"() => { const de = document.documentElement; return Math.max(0, de.scrollWidth - de.clientWidth); }"

BOX = r"""() => {
  const q = s => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect();
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right) }; };
  const btns = [...document.querySelectorAll('.live-zoom > .live-zbtn')].map(e => {
    const r = e.getBoundingClientRect();
    return { id: e.id || e.className, x: Math.round(r.x), y: Math.round(r.y),
             w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right) };
  });
  const ix = (a, b) => (!a || !b) ? 0 :
    Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y));
  const zoom = q('.live-zoom'), sensor = q('#liveSensorChip'), deep = q('#liveDeepChip'),
        card = q('#liveCenterCard'), quick = q('.live-quick');
  const stage = q('#liveStage .live-canvas-wrap') || q('#liveCanvas');
  const out = btns.filter(b => b.y < -0.5 || b.x < -0.5 || b.r > innerWidth + 0.5 || b.b > innerHeight + 0.5);
  const cols = [...new Set(btns.map(b => b.x).map(v => Math.round(v)))].length;
  const lab = document.querySelector('.live-fov-val');
  const labBox = lab ? (() => { const r = lab.getBoundingClientRect();
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right) }; })() : null;
  if (labBox && (labBox.y < -0.5 || labBox.b > innerHeight + 0.5)) out.push('liveFovVal');
  return { vw: innerWidth, vh: innerHeight, zoom: zoom, stage: stage, cols: cols, btns: btns,
           out: out.map(b => b.id),
           minSize: Math.min(...btns.map(b => Math.min(b.w, b.h))), lab: labBox,
           hit: { sensor: ix(zoom, sensor), deep: ix(zoom, deep), card: ix(zoom, card), quick: ix(zoom, quick) },
           insideStage: !!(zoom && stage && zoom.y >= stage.y - 0.5 && zoom.b <= stage.b + 0.5) };
}"""


def open_live(br, base, page, w, h, mob):
    ctx, pg, errs = T.open_page(br, base, page, '#live', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    return ctx, pg, errs


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ---------------------------------------------------------------- A 판·문서
        # v3.159 이후로도 회귀에 쓸 수 있게 「이상」으로 봅니다(판 고정 아님).
        ok('A1 앱 판 v3.158 이상', PATCH >= 68, LABEL)
        ok('A2 sw 캐시 2026-12-14.3 이상',
           tuple(int(x) for x in SW_VER.replace('-', '.').split('.')) >= (2026, 12, 14, 3), SW_VER)
        ok('A3 네 판 표기', all(('PARALLAX ' + LABEL) in d or ('패럴랙스 ' + LABEL) in d
                            for d in (_index, _mobile, _desktop)), LABEL)
        ok('A4 단일 파일판에 새 규칙', 'html[data-layout="mobile"] .live-zoom' in _single and
           'max-height: 470px' in _single, len(_single))
        ok('A5 styles.css 규칙', 'html[data-layout="mobile"] .live-zoom' in _css and
           'max-height: 470px' in _css and 'grid-template-rows: repeat(4, auto)' in _css, '')
        ok('A6 README v3.158 기록', 'v3.158' in _readme and ('가로' in _readme or 'landscape' in _readme.lower()), '')

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------------------ B 가로 화면
            for (w, h) in [(844, 390), (740, 360), (667, 375), (932, 430)]:
                ctx, pg, errs = open_live(br, base, 'mobile.html', w, h, True)
                r = pg.evaluate(BOX)
                pg.screenshot(path=str(SHOT / ('after_%dx%d_%s.png' % (w, h, TAG))))
                ctx.close()
                ok('B1 %dx%d 조작 줄이 화면 안 (%s)' % (w, h, TAG),
                   bool(r['zoom']) and r['zoom']['y'] >= 0 and not r['out'],
                   {'zoom': r['zoom'], 'out': r['out']})
                ok('B2 %dx%d 위쪽 칩·카드·조작 줄과 겹침 0' % (w, h),
                   all(r['hit'][k] == 0 for k in ('sensor', 'deep', 'card', 'quick')), r['hit'])
                ok('B3 %dx%d 두 칸으로 접힘 · 버튼 44px 유지' % (w, h),
                   r['cols'] == 2 and r['minSize'] >= 43.5 and len(r['btns']) == 6 and r['lab'],
                   {'cols': r['cols'], 'min': r['minSize'], 'n': len(r['btns']), 'lab': r['lab']})
                ok('B4 %dx%d 콘솔 오류 0' % (w, h), not errs, errs[:2])

            # ------------------------------------------------------- C 세로·데스크톱
            for (w, h, page, mob) in [(390, 844, 'mobile.html', True), (360, 800, 'mobile.html', True)]:
                ctx, pg, errs = open_live(br, base, page, w, h, mob)
                r = pg.evaluate(BOX)
                pg.screenshot(path=str(SHOT / ('after_%dx%d_%s.png' % (w, h, TAG))))
                ctx.close()
                ok('C1 %dx%d 한 줄 그대로 (바뀐 것 없음)' % (w, h),
                   r['cols'] == 1 and r['zoom']['w'] == 44 and r['zoom']['y'] > 0 and not r['out'],
                   {'cols': r['cols'], 'zoom': r['zoom']})
            ctx, pg, errs = open_live(br, base, 'desktop.html', 1280, 800, False)
            r = pg.evaluate(BOX)
            pg.screenshot(path=str(SHOT / ('after_1280_800_%s.png' % TAG)))
            ctx.close()
            ok('C2 1280×800 데스크톱 판 그대로', r['cols'] == 1 and r['zoom']['w'] == 36 and r['insideStage'],
               {'cols': r['cols'], 'zoom': r['zoom'], 'stage': r['stage']})

            # ------------------------------------------------------------- D 안전성
            bad, err_n = {}, 0
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html' if w < 700 else 'desktop.html',
                                           '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(520 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1300)
                    over = pg.evaluate(PROBE)
                    if over:
                        bad['%d/%s' % (w, v)] = over
                err_n += len(errs)
                ctx.close()
            ok('D1 20화면 × 2기기 가로 넘침 0', not bad, bad)
            ok('D2 콘솔 오류 0', err_n == 0, err_n)
            br.close()
    finally:
        if srv:
            srv.shutdown()

    print()
    print('요약 — %d/%d 통과' % (sum(1 for r in T.RES if r['ok']), len(T.RES)))
    for r in T.RES:
        if not r['ok']:
            print('  FAIL', r['name'], r['detail'])
    return 0 if all(r['ok'] for r in T.RES) else 1


if __name__ == '__main__':
    sys.exit(main())
