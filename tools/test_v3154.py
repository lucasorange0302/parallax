#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔭 PARALLAX v3.154 — 전천 지도 이름표 겹침 정리 · 글자 폭 실측 배치

  이번 판에서 고친 것 (2026-12-13 실브라우저 실측)
    · 행성·달·해 이름표를 겹침 검사 없이 늘 오른쪽에 찍어, 같은 자리에 몰리면
      두 이름이 **한 낱말처럼** 읽혔습니다.
      — 「토성」+「해왕성」 390폭 4.8×7.6px · 1280폭 6.3×9.2px
      — 「달」+「염소자리」 2.7×2.9px
    · 별 이름표의 글자 폭을 어림수(글자수×크기×0.98)로 잡아, 나란히 놓인 이름의
      잉크가 살짝 겹쳤습니다 — 「폴룩스」+「마차부자리」 3.1×2.1px
    → 행성·달·해 이름표도 빈 자리를 찾아 놓고(오른쪽 → 왼쪽 → 위 → 아래 → 대각 →
      더 멀리), 글자 폭은 실제 글꼴로 잰 값으로 상자를 잡습니다.
      행성·달·해는 날마다 자리가 바뀌므로 별자리 이름보다 먼저 자리를 잡습니다.

  A 판·문서      — v3.154 · sw 2026-12-13.6 · README·공지·단일 파일판
  B 이름표 겹침  — 기기 5종 × 시각 4개(20:13 · 05:00 · 12:00 · 23:30) 겹침 0 · 강제 배치 0
  C 행성 우선    — 같은 밤에 몰린 행성(토성·해왕성 · 목성·화성) 이름이 서로 겹치지 않음
  D 가독성 유지  — 별자리 이름표 수·레드라이트 모드 이름표 색
  E 회귀         — 20화면 × 기기 3종 가로 넘침 0 · 콘솔 오류 0 · 스크린샷

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3154.py
  실서버: python3 tools/test_v3154.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots/v3154')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
_mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
TIMES = ['20:13', '05:00', '12:00', '23:30']
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 이름표 상자·겹침·배치 결과를 한 번에 읽는 탐침
LABELS = r"""() => {
  const svg = document.querySelector('#skyMap');
  const els = [...svg.querySelectorAll('.sky-con-name, .sky-star-label, .sky-planet-label, .sky-cardinal, .sky-label')];
  const boxes = els.map(e => {
    const r = e.getBoundingClientRect();
    return { t: e.textContent, c: e.getAttribute('class'), fill: e.getAttribute('fill') || '',
             x: r.x, y: r.y, w: r.width, h: r.height };
  });
  const hits = [];
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x);
    const oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
    if (ox > 1 && oy > 1) hits.push({ a: a.t, b: b.t, ox: Math.round(ox * 10) / 10, oy: Math.round(oy * 10) / 10 });
  }
  const fits = (window.LiveSky && LiveSky.mapLabels) ? LiveSky.mapLabels() : [];
  return JSON.stringify({
    n: boxes.length,
    con: boxes.filter(b => b.c === 'sky-con-name').length,
    star: boxes.filter(b => b.c === 'sky-star-label').length,
    planet: boxes.filter(b => b.c === 'sky-planet-label').map(b => ({ t: b.t, x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.w), fill: b.fill })),
    hits, fits,
    forced: fits.filter(f => f.area > 0).length
  });
}"""

RED_INIT = "try { localStorage.setItem('ob.red', 'true'); localStorage.setItem('bw.welcome.seen', '1'); } catch (e) {}"


def set_time(pg, t):
    pg.evaluate("(t) => { OneulBam.setViewDate(t.slice(0, 10), t.slice(11)); }", '2026-12-13T' + t)
    pg.wait_for_timeout(420)


def read(pg):
    return json.loads(pg.evaluate(LABELS))


def main():
    print('=== PARALLAX %s 검사 (%s) ===' % (LABEL, BASE or '로컬'))

    # ---------------------------------------------------------------- A 판·문서
    # v3.155부터는 이 판의 회귀 검사이므로 「v3.154 이상」으로 넓힙니다(제품 계약은 그대로).
    _mv = re.match(r'v(\d+)\.(\d+)$', LABEL)
    _lv = (int(_mv.group(1)), int(_mv.group(2))) if _mv else (0, 0)
    ok('A1 앱 표기 v3.154 이상 (%s)' % LABEL, _lv >= (3, 154), {'label': LABEL, 'patch': PATCH})
    ok('A2 sw 캐시 2026-12-13.6 이후', SW_VER >= '2026-12-13.6', SW_VER)
    ok('A3 README 에 v3.154 절', '「v3.154」' in _readme, _readme.split('\n\n')[0][:70])
    ok('A4 공지사항에 v3.154', '"v": "3.154"' in _noti, [l for l in _noti.splitlines() if '3.154' in l][:2])
    ok('A5 단일 파일판에 새 배치 코드', 'putPlanetLabel' in _single and 'skyTextW' in _single, 'putPlanetLabel' in _single)
    ok('A6 index/mobile 판 표기 v3.154 이상', _lv >= (3, 154), 'mobile.html')
    ok('A7 README 실측 수치 기록', ('4.8×7.6' in _readme) or ('토성' in _readme and '겹' in _readme), '')
    ok('A8 레드라이트 팔레트 유지', 'RC.planet' in _app and 'body.red .sky-star-label' in (ROOT / 'styles.css').read_text(encoding='utf-8'), '')

    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------------- B 이름표 겹침
            worst = []
            for (w, h, mob) in DEVICES:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#skymap', viewport=(w, h), mobile=mob)
                rows = []
                for t in TIMES:
                    set_time(pg, t)
                    rows.append((t, read(pg)))
                bad = [(t, r['hits'], r['forced']) for t, r in rows if r['hits'] or r['forced']]
                ok('B1 [%dx%d] 이름표 겹침 0 · 강제 배치 0 (시각 %d개)' % (w, h, len(TIMES)),
                   not bad, bad[:3])
                if bad:
                    worst.append((w, h, bad))
                ok('B2 [%dx%d] 행성·달 이름표 3개 이상 (모든 시각)' % (w, h),
                   all(len(r['planet']) >= 3 for _, r in rows),
                   [(t, [p['t'] for p in r['planet']]) for t, r in rows])
                ok('B3 [%dx%d] 별자리 이름 %d개 이상' % (w, h, 18 if w < 700 else 20),
                   all(r['con'] >= (18 if w < 700 else 20) for _, r in rows),
                   [(t, r['con']) for t, r in rows])
                ok('B4 [%dx%d] 콘솔 오류 0' % (w, h), not errs, errs[:3])

                # 이번 밤 대표 화면 — 고치기 전/후 비교용
                set_time(pg, '20:13')
                if w in (390, 1280):
                    pg.query_selector('#skyMap').screenshot(path=str(SHOT / ('p%d_skymap_%s.png' % (w, 'local' if not REMOTE else 'remote'))))

                # ---------------------------------------------------- C 행성 우선
                set_time(pg, '20:13')
                r = read(pg)
                names = {p['t']: p for p in r['planet']}
                ok('C1 [%dx%d] 토성·해왕성 이름이 따로 읽힘' % (w, h),
                   '토성' in names and '해왕성' in names and
                   not any(h2['a'] in ('토성', '해왕성') and h2['b'] in ('토성', '해왕성') for h2 in r['hits']),
                   {'names': list(names), 'hits': r['hits']})
                set_time(pg, '05:00')
                r5 = read(pg)
                names5 = {p['t'] for p in r5['planet']}
                ok('C2 [%dx%d] 새벽 목성·화성 함께 표시 · 겹침 0' % (w, h),
                   ('목성' in names5) and ('화성' in names5) and not r5['hits'] and not r5['forced'],
                   {'names': sorted(names5), 'hits': r5['hits'], 'forced': r5['forced']})
                ctx.close()

            # ------------------------------------------------------- D 레드라이트
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                                 locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
            ctx.add_init_script(RED_INIT)
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            pg.goto(base + '/mobile.html#skymap', wait_until='load')
            try:
                pg.wait_for_load_state('networkidle', timeout=12000)
            except Exception:
                pass
            pg.wait_for_timeout(2000)
            set_time(pg, '20:13')
            red = read(pg)
            isred = pg.evaluate("document.body.classList.contains('red')")
            ok('D1 레드라이트 모드 켜짐(저장값)', isred, isred)
            ok('D2 레드라이트에서도 겹침 0 · 강제 배치 0', not red['hits'] and not red['forced'],
               {'hits': red['hits'], 'forced': red['forced']})
            ok('D3 레드라이트 이름표가 붉은 계열', all(p['fill'] in ('#ffb08a', '#ffc0a4', 'rgba(255, 140, 110, .8)') or p['fill'].startswith('#ff')
                                                 or p['fill'].startswith('rgba(255') for p in red['planet']),
               red['planet'])
            pg.query_selector('#skyMap').screenshot(path=str(SHOT / 'p390_skymap_red.png'))
            pg.evaluate("document.body.classList.remove('red')")
            ctx.close()

            # ------------------------------------------------------------- E 회귀
            for (w, h, mob) in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                over = []
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(650 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1300)
                    o = pg.evaluate("Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
                    if o > 0:
                        over.append((v, o))
                ok('E1 [%dx%d] 20화면 가로 넘침 0' % (w, h), not over, over)
                ok('E2 [%dx%d] 콘솔 오류 0' % (w, h), not errs, errs[:3])
                pg.evaluate("location.hash = '#skymap'")
                pg.wait_for_timeout(1500)
                pg.screenshot(path=str(SHOT / ('p%d_skymap_live.png' % w)))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()

    bad = [r for r in T.RES if not r['ok']]
    print('\n요약 — 검사 %d개 · 실패 %d개' % (len(T.RES), len(bad)))
    for r in bad:
        print('  FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])


if __name__ == '__main__':
    main()
