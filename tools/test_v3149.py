#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🧭 PARALLAX v3.149 — 「오늘 밤」 관측지 줄: 안내문이 낱말 중간에서 끊기던 것 · 위경도 펼침이 세로로 쌓이던 것

  v3.143 에 「전국 관측 지수 지도」 버튼이 이 줄에 들어오면서 두 번째 칸이 163px(모바일) ·
  65~89px(태블릿)로 좁아졌고, 그 안에 「시·도 → 시·군·구 순서로 좁혀집니다 · 2026.7 행정구역 기준」
  이 들어가면서 ① 「좁혀집니 / 다」처럼 낱말 중간에서 끊겨 좌표 줄과 한 줄에 섞이고
  ② 위경도를 펼치면 위도·경도·적용이 세로로 세 줄 쌓여 패널이 236px 로 길어졌습니다.

  A 판·문서   — v3.149 · sw 2026-12-13.1 · README·공지
  B 390       — 안내문·좌표가 각각 제 줄 · 한 줄 · 겹침 0 · 넘침 0
  C 360       — 같은 계약
  D 768·1024  — 안내문이 제 줄(500px 이상) · 한 줄 · 넘침 0
  E 1280      — 넓은 화면은 그대로(좌표와 같은 줄 · 한 줄) · 겹침 0
  F 위경도     — 펼치면 한 줄(높이 50 이하) · 위도·경도·적용 같은 줄 · 값 적용 그대로
  G 흐름       — 지역 바꾸면 좌표가 바뀐다 · 콘솔 오류 0

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3149.py
  실서버: python3 tools/test_v3149.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOT = ROOT.parent / 'screenshots' / 'v3149'
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

BOX = """() => {
  const g = id => { const e = document.getElementById(id); if (!e) return null; const b = e.getBoundingClientRect();
    return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
            right: Math.round(b.right), bottom: Math.round(b.bottom), clip: e.scrollWidth - e.clientWidth,
            txt: (e.textContent || '').trim()}; };
  const c = g('coordNote'), h = g('regionHint'), b1 = g('btnCustom'), b2 = g('krMapJump'), cc = g('customCoords');
  const row = document.querySelector('.control-row-sub');
  const overlap = (p, q) => !!p && !!q && !(p.x >= q.right || q.x >= p.right || p.y >= q.bottom || q.y >= p.bottom);
  return {coord: c, hint: h, btn1: b1, btn2: b2, cc: cc,
          sameRow: (c && h) ? Math.abs(c.y - h.y) < 6 : null,
          overlapCH: overlap(c, h), overlapBH: overlap(b1, h) || overlap(b2, h),
          docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
          rowW: row ? Math.round(row.getBoundingClientRect().width) : 0,
          rowH: row ? Math.round(row.getBoundingClientRect().height) : 0};
}"""

CC_KIDS = """() => { const cc = document.getElementById('customCoords');
  return [...cc.children].map(c => { const b = c.getBoundingClientRect();
    return {tag: c.tagName, y: Math.round(b.y), x: Math.round(b.x), w: Math.round(b.width), h: Math.round(b.height)}; }); }"""


def section_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
    pg.wait_for_timeout(900)
    r = pg.evaluate(BOX)
    h, c = r['hint'], r['coord']
    T.ok('B1 390 안내문이 제 줄을 다 쓴다', h and h['w'] >= r['rowW'] - 4, {'hint': h and h['w'], 'row': r['rowW']})
    T.ok('B2 390 안내문이 한 줄(낱말 중간에서 끊기지 않음)', h and h['h'] <= 18, {'h': h and h['h']})
    T.ok('B3 390 좌표 줄도 제 줄', c and c['w'] >= r['rowW'] - 4, {'coord': c and c['w'], 'row': r['rowW']})
    T.ok('B4 390 안내문이 좌표 줄과 같은 줄이 아니다', r['sameRow'] is False, {'sameRow': r['sameRow'],
                                                                            'cy': c and c['y'], 'hy': h and h['y']})
    T.ok('B5 390 안내문·좌표·버튼 겹침 0', not r['overlapCH'] and not r['overlapBH'],
         {'coordHint': r['overlapCH'], 'btnHint': r['overlapBH']})
    T.ok('B6 390 안내문 전문이 그대로', h and '2026.7 행정구역 기준' in h['txt'] and '좁혀집니다' in h['txt'],
         h and h['txt'])
    T.ok('B7 390 가로 넘침 0', r['docOver'] == 0, r['docOver'])
    T.ok('B8 390 두 버튼이 첫 줄에 44px 안', r['btn1'] and r['btn2'] and abs(r['btn1']['y'] - r['btn2']['y']) <= 10
         and r['btn1']['h'] >= 34 and r['btn2']['h'] >= 34,
         {'b1': r['btn1'] and [r['btn1']['y'], r['btn1']['h']], 'b2': r['btn2'] and [r['btn2']['y'], r['btn2']['h']]})
    SHOT.mkdir(parents=True, exist_ok=True)
    pg.query_selector('#controlPanel').screenshot(path=str(SHOT / 'p390_control_panel.png'))

    # F 위경도 펼침
    pg.click('#btnCustom')
    pg.wait_for_timeout(500)
    r2 = pg.evaluate(BOX)
    kids = pg.evaluate(CC_KIDS)
    T.ok('F1 390 위경도 펼침이 제 줄·한 줄', r2['cc'] and r2['cc']['w'] >= r2['rowW'] - 4 and r2['cc']['h'] <= 50,
         r2['cc'])
    ys = [k['y'] for k in kids]
    T.ok('F2 390 위도·경도·적용이 한 줄', len(kids) == 3 and max(ys) - min(ys) <= 6, kids)
    T.ok('F3 390 펼친 상태 넘침 0', r2['docOver'] == 0, r2['docOver'])
    pg.query_selector('#controlPanel').screenshot(path=str(SHOT / 'p390_custom_open.png'))
    pg.fill('#latInput', '33.45')
    pg.fill('#lonInput', '126.53')
    pg.click('#btnApplyCoords')
    pg.wait_for_timeout(1100)
    got = pg.evaluate("() => document.getElementById('coordNote').textContent.trim()")
    T.ok('F4 값 적용은 그대로 동작(33.45/126.53)', '33.45' in got and '126.53' in got, got)

    # G 지역 바꾸면 좌표가 바뀐다
    before = pg.evaluate("() => document.getElementById('coordNote').textContent.trim()")
    provs = pg.evaluate("() => [...document.getElementById('provinceSelect').options].map(o => o.value)")
    pg.select_option('#provinceSelect', value=provs[1])
    pg.wait_for_timeout(700)
    pg.evaluate("""() => { const s = document.getElementById('districtSelect'); s.selectedIndex = 1;
      s.dispatchEvent(new Event('change', {bubbles: true})); }""")
    pg.wait_for_timeout(1200)
    after = pg.evaluate("() => document.getElementById('coordNote').textContent.trim()")
    T.ok('G1 지역을 바꾸면 좌표가 바뀐다', after != before, {'before': before, 'after': after})
    T.ok('G2 390 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


def section_360(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
    pg.wait_for_timeout(900)
    r = pg.evaluate(BOX)
    h = r['hint']
    T.ok('C1 360 안내문이 제 줄·한 줄', h and h['w'] >= r['rowW'] - 4 and h['h'] <= 18, h)
    T.ok('C2 360 안내문·버튼 겹침 0', not r['overlapCH'] and not r['overlapBH'],
         {'coordHint': r['overlapCH'], 'btnHint': r['overlapBH']})
    T.ok('C3 360 넘침 0', r['docOver'] == 0, r['docOver'])
    pg.query_selector('#controlPanel').screenshot(path=str(SHOT / 'p360_control_panel.png'))
    T.ok('C4 360 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


def section_wide(br, base):
    for w, minw in ((768, 500), (1024, 500)):
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, 900), mobile=False)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        pg.wait_for_timeout(900)
        r = pg.evaluate(BOX)
        h = r['hint']
        T.ok('D%d 안내문이 제 줄(폭 %d 이상)' % (w, minw), h and h['w'] >= minw, h and h['w'])
        T.ok('D%d 안내문이 한 줄' % w, h and h['h'] <= 18, h and h['h'])
        T.ok('D%d 안내문·버튼 겹침 0 · 넘침 0' % w, not r['overlapBH'] and not r['overlapCH'] and r['docOver'] == 0,
             {'btnHint': r['overlapBH'], 'over': r['docOver']})
        pg.query_selector('#controlPanel').screenshot(path=str(SHOT / ('t%d_control_panel.png' % w)))
        T.ok('D%d 콘솔 오류 0' % w, not errs, errs[:3])
        ctx.close()

    # 1280 — 넓은 화면은 예전 그대로(좌표와 같은 줄)
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
    pg.wait_for_timeout(900)
    r = pg.evaluate(BOX)
    h = r['hint']
    T.ok('E1 1280 안내문은 좌표와 같은 줄', r['sameRow'] is True, {'sameRow': r['sameRow']})
    T.ok('E2 1280 안내문 한 줄·폭 250~340', h and h['h'] <= 18 and 250 <= h['w'] <= 340, h and [h['w'], h['h']])
    T.ok('E3 1280 겹침 0 · 넘침 0', not r['overlapCH'] and not r['overlapBH'] and r['docOver'] == 0,
         {'over': r['docOver']})
    pg.query_selector('#controlPanel').screenshot(path=str(SHOT / 'd1280_control_panel.png'))
    T.ok('E4 1280 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


def section_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    m = re.search(r"const APP_PATCH = '(\d+)'", app)
    T.ok('A1 app.js APP_PATCH 59 → v3.149', bool(m) and m.group(1) == '59', m.group(1) if m else None)
    m = re.search(r"var VERSION = '([^']+)'", sw)
    T.ok('A2 sw.js 캐시 2026-12-13.1', bool(m) and m.group(1) == '2026-12-13.1', m.group(1) if m else None)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        s = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A3 %s 정적 표기 v3.149' % f, 'PARALLAX v3.149' in s,
             re.findall(r'PARALLAX v[\d.]+', s)[:1])
    T.ok('A4 README 최상단이 v3.149', readme.lstrip().splitlines()[0].find('v3.149') > 0,
         readme.lstrip().splitlines()[0][:90])
    T.ok('A5 공지 첫 항목이 3.149', re.search(r'"v": "3\.149"', notices[:4000]) is not None,
         notices[:120])


def main():
    SHOT.mkdir(parents=True, exist_ok=True)
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            section_390(br, base)
            section_360(br, base)
            section_wide(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    section_source()
    bad = [r for r in T.RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(T.RES) - len(bad), len(T.RES)))
    for b in bad:
        print('  FAIL', b['name'], json.dumps(b['detail'], ensure_ascii=False)[:300])
    (SHOT / 'result.json').write_text(json.dumps(T.RES, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
