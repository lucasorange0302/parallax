#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.161 — 17시 야간 대규모 업데이트

  이번 판에서 고친 것
  1) 「밤새 관측 지수가 비슷합니다」가 값이 모두 같을 때도 「12~12점」으로 적히던 것 → 「12점」
     (화면 카드 + AI 답변·복사한 계획 두 곳)
  2) 쌍둥이자리 유성우(2026-12-14) 카드의 달 문구 「없음 · 가는 달 21:52 월몰」
     → 「달 23% · 21:52 월몰」 (그날 달은 4.7일 된 초승달이고 밝기 23%, 21:52 에 집니다)
  3) 데스크톱 라이브 하늘: 1280×800 에서 무대가 542px 까지 커져 아래 83px 이 화면 밖으로 나가
     확대/축소 열·시야 중앙 카드·시간 도크를 보려면 스크롤해야 했습니다
     → layout.js 가 무대 꼭대기를 재어 --live-top 으로 넘기고, 데스크톱 CSS 가
       '화면 높이 - 무대 꼭대기 - 18px' 로 높이를 제한합니다.
  4) 가로로 넘치는 칩·탭 줄: 다음 칩이 글자 중간에서 뚝 끊겨 보이던 것을 오른쪽 끝 페이드로 마감
     (넘치는 줄에만, 스크롤 끝에서는 그쪽 페이드가 사라집니다)
  5) 라이브 히어로 설명 3문장 → 2문장(센서 설명은 조작 패널이 이미 합니다)

  A 판·문서      — v3.161 · sw 2026-12-14.6 이상 · 세 판+단일 파일판 · README/공지 · 유성우 달 문구
  B 밤새 지수 문구 — 소스 2곳 분기 · 화면에 「N~N점」 같은값 표기 없음 · 값이 하나면 「N점」
  C 데스크톱 무대  — 1280×800·1440×900·1024×768·1920×1080 에서 무대·확대 열·조작 줄이 한 화면에
  D 칩 줄 페이드  — 넘치는 줄에만 클래스·mask · 끝까지 굴리면 오른쪽 페이드가 꺼짐
  E 회귀          — 20화면 × 390·1280 넘침 0 · 콘솔 0 · 레드라이트 · 단일 파일판 · 기존 버튼 이름

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3161.py
  실서버: python3 tools/test_v3161.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots/v3161')
SHOT.mkdir(parents=True, exist_ok=True)

_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_lay = (ROOT / 'layout.js').read_text(encoding='utf-8')
_cssd = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_data = (ROOT / 'data.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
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

OVER = r"""() => {
  const de = document.documentElement;
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 80));
  });
  return JSON.stringify({ over: Math.max(0, de.scrollWidth - de.clientWidth), broken: broken.slice(0, 4) });
}"""

# 라이브 무대·확대 열·조작 줄이 화면 안에 들어오는지 (스크롤 0 기준)
LIVEBOX = r"""() => {
  window.scrollTo(0, 0);
  const r = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
             b: Math.round(b.bottom), r: Math.round(b.right) }; };
  const stage = document.getElementById('liveStage');
  return JSON.stringify({
    vw: innerWidth, vh: innerHeight, scrollY: window.scrollY,
    top: getComputedStyle(document.documentElement).getPropertyValue('--live-top').trim(),
    stage: r('#liveStage'), zoom: r('.live-zoom'), quick: r('.live-quick'),
    center: r('#liveCenterCard'), dock: r('.tm-dock-live'),
    maxH: stage ? getComputedStyle(stage).maxHeight : null,
    canvasH: stage ? Math.round(stage.getBoundingClientRect().height) : 0
  });
}"""

# 가로 칩·탭 줄 상태
EDGE = r"""(sel) => {
  const el = document.querySelector(sel);
  if (!el) return JSON.stringify({ found: false });
  const cs = getComputedStyle(el);
  return JSON.stringify({
    found: true, over: el.scrollWidth - el.clientWidth, cls: el.className.toString(),
    mask: cs.webkitMaskImage || cs.maskImage || 'none',
    fadedL: el.classList.contains('is-faded-l'), fadedR: el.classList.contains('is-faded-r'),
    hscroll: el.classList.contains('is-hscroll')
  });
}"""

# 그 화면에서 「12~12점」처럼 같은 값을 범위로 적은 곳이 있는지
FLATPICK = r"""() => {
  const txt = (document.querySelector('section[data-view="today"]') || document.body).innerText || '';
  const bad = (txt.match(/(\d+)\s*~\s*\1\s*점/g) || []);
  const rec = (txt.match(/밤새 관측 지수가 비슷합니다\s*([0-9~]+점)/) || [])[1] || '';
  return JSON.stringify({ bad: bad.slice(0, 3), rec: rec, n: txt.length });
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ------------------------------------------------------------ A 판·문서
        ok('A1 앱 판 v3.161 이상', PATCH >= 71 and LABEL >= 'v3.161', {'patch': PATCH, 'label': LABEL})
        ok('A2 sw 캐시 2026-12-14.6 이상', tuple(int(x) for x in re.findall(r'\d+', SW_VER)) >= (2026, 12, 14, 6), SW_VER)
        ok('A3 세 판 표기 + 단일 파일판에 새 문구·규칙',
           all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop))
           and 'is-faded-r' in _single
           and 'scoreBest.min === scoreBest.max' in _single
           and '23% · 21:52 월몰' in _single,
           {'label_in_pages': [('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)],
            'fade_css': 'is-faded-r' in _single, 'flat_fix': 'scoreBest.min === scoreBest.max' in _single})
        ok('A4 README 에 v3.161 절 · 공지사항에 3.161',
           'v3.161' in _readme and '"3.161"' in _noti,
           {'readme': _readme.count('v3.161'), 'noti': _noti.count('3.161')})
        ok('A5 유성우 카드 달 문구 — 23% · 21:52 월몰(카드가 「달」을 붙임)',
           '23% · 21:52 월몰' in _data and '가는 달 21:52' not in _data and '달 달' not in _data,
           {'has_new': '23% · 21:52 월몰' in _data, 'old_left': '가는 달 21:52' in _data})
        ok('A6 라이브 히어로 설명 2문장(센서 설명 제거)',
           '드래그하거나 방향 버튼으로 360° 돌려 보고, 별을 누르면 그 천체 정보가 열립니다.' in _index
           and '센서를 켜면 폰을 든 대로 따라오고' not in _index,
           'index.html')

        # --------------------------------------------------------- B 밤새 지수 문구
        ok('B1 소스 — min===max 분기 2곳',
           _app.count('scoreBest.min === scoreBest.max') == 1 and _app.count('win.min === win.max') == 1,
           {'card': _app.count('scoreBest.min === scoreBest.max'), 'plan': _app.count('win.min === win.max')})

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
            pg.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")
            fj = json.loads(pg.evaluate(FLATPICK))
            ok('B2 화면에 같은 값 범위 표기(「N~N점」) 없음', not fj['bad'], fj['bad'])
            if fj['rec']:
                ok('B3 값이 하나면 「N점」', '~' not in fj['rec'], {'rec': fj['rec']})
            else:
                ok('B3 값이 하나면 「N점」', True, '이번 날씨엔 비슷한 밤이 아님(다른 항목으로 확인)')
            ok('B4 AI 답변·복사 계획 줄도 같은 규칙',
               "win.min === win.max ? win.min + '점'" in _app, 'app.js')
            ev = json.loads(pg.evaluate("""() => {
              const t = (document.querySelector('#ddayRail') || document.body).innerText || '';
              const i = t.indexOf('쌍둥이자리');
              const around = i >= 0 ? t.slice(i, i + 220) : '';
              return JSON.stringify({ around: around.replace(/\\s+/g, ' ').slice(0, 200),
                                     double: t.includes('달 달') });
            }"""))
            ok('B5 유성우 카드가 화면에서 「달 23% · 21:52 월몰」로 읽힘',
               ('달 23% · 21:52 월몰' in ev['around']) and not ev['double'], ev)

            # ---------------------------------------------------- C 데스크톱 무대
            for (w, h) in [(1280, 800), (1440, 900), (1024, 768), (1920, 1080)]:
                c2, p2, e2 = T.open_page(br, base, 'desktop.html', '#live', viewport=(w, h), mobile=False)
                p2.wait_for_timeout(2600)
                p2.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                p2.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")
                box = json.loads(p2.evaluate(LIVEBOX))
                p2.wait_for_timeout(300)
                box = json.loads(p2.evaluate(LIVEBOX))
                st, zm, qk = box['stage'], box['zoom'], box['quick']
                ok('C 무대가 한 화면 안 %dx%d' % (w, h),
                   bool(st) and st['b'] <= h and (zm is None or zm['b'] <= h) and (qk is None or qk['b'] <= h)
                   and st['h'] >= 280,
                   {'vh': h, 'live_top': box['top'], 'stage': st, 'zoom_b': zm and zm['b'],
                    'quick_b': qk and qk['b'], 'maxH': box['maxH']})
                if (w, h) == (1280, 800):
                    ok('C 1280×800 무대 높이가 줄고(542→) 확대 열이 보임',
                       st and st['h'] < 520 and zm and zm['b'] <= h and qk and qk['b'] <= h,
                       {'stage_h': st and st['h'], 'zoom_b': zm and zm['b'], 'quick_b': qk and qk['b']})
                    p2.screenshot(path=str(SHOT / ('after_d1280_live_%s.png' % TAG)))
                if (w, h) == (1440, 900):
                    p2.screenshot(path=str(SHOT / ('after_d1440_live_%s.png' % TAG)))
                c2.close()

            # -------------------------------------------------------- D 칩 줄 페이드
            pg.evaluate("location.hash = '#catalog'")
            pg.wait_for_timeout(1500)
            ed = json.loads(pg.evaluate(EDGE, '#typeFilters'))
            ok('D1 도감 갈래 줄 — 넘침·오른쪽 페이드',
               ed.get('hscroll') and ed.get('fadedR') and 'linear-gradient' in (ed.get('mask') or ''),
               ed)
            pg.evaluate("() => { const e = document.querySelector('#typeFilters'); e.scrollLeft = e.scrollWidth; }")
            pg.wait_for_timeout(500)
            ed2 = json.loads(pg.evaluate(EDGE, '#typeFilters'))
            ok('D2 끝까지 굴리면 오른쪽 페이드가 꺼지고 왼쪽이 켜짐',
               (not ed2.get('fadedR')) and ed2.get('fadedL'), ed2)
            pg.evaluate("() => { const e = document.querySelector('#typeFilters'); e.scrollLeft = 0; }")

            pg.evaluate("location.hash = '#learn'")
            pg.wait_for_timeout(2000)
            ed3 = json.loads(pg.evaluate(EDGE, '.hub-tabs-in'))
            ok('D3 학습관 서브탭 줄 — 넘칠 때만 페이드(상태 일관)',
               ed3.get('found') and ((ed3['over'] > 2 and ed3.get('hscroll') and ed3.get('fadedR'))
                                      or (ed3['over'] <= 2 and not ed3.get('hscroll'))), ed3)

            pg.evaluate("location.hash = '#today'")
            pg.wait_for_timeout(1500)
            ed4 = json.loads(pg.evaluate(EDGE, '#quickActions'))
            ok('D4 「오늘 밤」 칩 줄 — 넘침·오른쪽 페이드',
               ed4.get('found') and ed4.get('hscroll') and ed4.get('fadedR'), ed4)
            pg.screenshot(path=str(SHOT / ('chipfade_today_%s.png' % TAG)))

            # 넘치지 않는 줄에는 페이드가 걸리지 않아야 합니다(마지막 칩이 흐려지면 안 됨)
            ed5 = json.loads(pg.evaluate(EDGE, '#siteRegions'))
            if ed5.get('found') and ed5['over'] <= 2:
                ok('D5 넘치지 않는 줄에는 페이드 없음(mask none)',
                   (not ed5.get('hscroll')) and (ed5.get('mask') == 'none'), ed5)
            else:
                ok('D5 넘치지 않는 줄에는 페이드 없음(mask none)', True, ed5)

            pg.evaluate("location.hash = '#catalog'")
            pg.wait_for_timeout(1200)
            ed6 = json.loads(pg.evaluate(EDGE, '#typeFilters'))
            pg.evaluate("() => { const e = document.querySelector('#typeFilters'); e.scrollLeft = e.scrollWidth; }")
            pg.wait_for_timeout(500)
            ed7 = json.loads(pg.evaluate(EDGE, '#typeFilters'))
            ok('D6 끝에선 오른쪽 페이드가 사라져 마지막 칩이 선명함',
               (not ed7.get('fadedR')) and (ed7.get('mask') == 'none' or '270deg' in (ed7.get('mask') or '')), ed7)
            ctx.close()

            # -------------------------------------------------------------- E 회귀
            bad = []
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if mob else 'desktop.html'
                c3, p3, e3 = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                p3.wait_for_timeout(2200)
                p3.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                p3.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")
                for v in VIEWS:
                    p3.evaluate("location.hash = '#%s'" % v)
                    p3.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
                    r = json.loads(p3.evaluate(OVER))
                    if r['over'] > 0 or r['broken']:
                        bad.append({'v': v, 'w': w, 'over': r['over'], 'broken': r['broken']})
                ok('E1 %dx%d 20화면 넘침 0 · 깨진 그림 0 · 콘솔 0' % (w, h), not bad and not e3,
                   {'bad': bad[:4], 'errs': e3[:3]})

                # 레드라이트 모드에서도 라이브 화면이 멀쩡한가
                p3.evaluate("location.hash = '#live'")
                p3.wait_for_timeout(1600)
                p3.evaluate("try { const b = document.getElementById('btnRed'); if (b && !document.body.classList.contains('red')) b.click(); } catch (e) {}")
                p3.wait_for_timeout(700)
                red = json.loads(p3.evaluate(OVER))
                stage = json.loads(p3.evaluate(LIVEBOX))
                ok('E2 %dx%d 레드라이트 라이브 — 넘침 0 · 무대 있음' % (w, h),
                   red['over'] == 0 and stage['canvasH'] > 100, {'over': red['over'], 'h': stage['canvasH']})
                if w == 390:
                    p3.screenshot(path=str(SHOT / ('after_m390_live_red_%s.png' % TAG)))
                p3.evaluate("try { const b = document.getElementById('btnRed'); if (b && document.body.classList.contains('red')) b.click(); } catch (e) {}")
                c3.close()
            br.close()

        # 단일 파일판은 외부 script 를 부르지 않아야 합니다
        ext = re.findall(r'<script[^>]+src="(https?://[^"]+)"', _single)
        ok('E3 단일 파일판 — 새 코드 포함 · 외부 script 0', not ext and 'is-faded-r' in _single, {'ext': ext[:3]})
        ok('E4 기존 동작 유지 — 「이미지로 저장」 버튼 이름', '이미지로 저장' in _mobile and '이미지로 저장' in _desktop,
           {'mobile': _mobile.count('이미지로 저장')})
        n_ok = sum(1 for r in T.RES if r['ok'])
        print('\n== %s %d/%d ==' % (TAG, n_ok, len(T.RES)))
        fails = [r for r in T.RES if not r['ok']]
        for f in fails:
            print(' FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:300])
        return 0 if not fails else 1
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    sys.exit(main() or 0)
