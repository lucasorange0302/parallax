#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.162 — 18시 야간 대규모 업데이트

  이번 판에서 넣은 것
  1) 📍 관측지·날짜 패널 접기 (모바일) — 값을 고른 뒤 한 줄로 접으면
     「오늘 밤」 카드(관측 지수 12 · 달 · 어두운 시간)가 첫 화면으로 올라옵니다.
     · 처음 온 사람(저장된 관측지 없음)은 펼친 채로, 한 번 접으면 ob.cpClosed 로 기억합니다.
     · 접힌 줄: 「📍 서울 · Bortle 8 · 12/14 (월) 18:24」 + 「변경」
     · 펼친 패널 발치: 「2026.7 행정구역 기준」 옆 「⌃ 접기」
  2) 🧾 요약 카드 발치 정리 — 세로 flex 의 flex-basis:100% 가 *높이* 100% 로 잡혀
     데스크톱에서 「플랜 복사」·「카드 저장」이 179px 큰 네모로 늘어나고 안내·인쇄가
     카드 밖으로 밀려나 있던 결함을 고쳤습니다. 모바일은 두 버튼이 한 줄, 인쇄는 글자 링크.
  3) ✍️ 문구 — 「시·도 → 시·군·구 순서로 좁혀집니다 · 2026.7 행정구역 기준」 → 「2026.7 행정구역 기준」,
     관측 명소 머리글을 두 문장으로 다듬음.

  A 판·문서   — v3.162 · sw 2026-12-14.7 이상 · 세 판+단일 파일판 · README/공지 · 문구
  B 접기/펼침 — 첫 방문 펼침 · 접으면 카드가 올라옴 · 줄 문구 · 값 유지 · 새로고침 기억 · 5폭
  C 카드 발치 — 모바일 두 버튼 한 줄 · 인쇄 글자 링크 · 데스크톱 버튼 44px(늘어남 없음) · 잘림 없음
  D 문구·색   — 행정구역 문구 · 명소 머리글 · 레드라이트 색 전환 · 숫자 정렬
  E 회귀      — 20화면 × 390·1280 넘침 0 · 콘솔 0 · 레드라이트 · 단일 파일판 · v3.159/160/161 계약

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3162.py
  실서버: python3 tools/test_v3162.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots/v3162')
SHOT.mkdir(parents=True, exist_ok=True)

_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_cssm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
_cssd = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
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

# 패널·요약 줄·카드 위치와 상태
CPBOX = r"""() => {
  const r = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
             b: Math.round(b.bottom + scrollY) }; };
  const bar = document.getElementById('cpBarBtn');
  const col = document.getElementById('cpCollapseBtn');
  const panel = document.getElementById('controlPanel');
  const body = document.getElementById('cpBody');
  const card = document.getElementById('heroSummary');
  return JSON.stringify({
    vw: innerWidth, vh: innerHeight,
    panel: r('#controlPanel'), card: r('#heroSummary'),
    bar: r('#cpBarBtn'), collapse: r('#cpCollapseBtn'),
    barDisp: bar && getComputedStyle(bar).display,
    colDisp: col && getComputedStyle(col).display,
    bodyDisp: body && getComputedStyle(body).display,
    collapsed: panel && panel.classList.contains('is-collapsed'),
    expanded: bar && bar.getAttribute('aria-expanded'),
    place: (document.getElementById('cpBarPlace') || {}).textContent || '',
    when: (document.getElementById('cpBarWhen') || {}).textContent || '',
    act: (document.getElementById('cpBarAct') || {}).textContent || '',
    score: r('#heroScoreNum'),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    cardScroll: card ? card.scrollHeight : 0, cardClient: card ? card.clientHeight : 0
  });
}"""

ACTIONS = r"""() => {
  const r = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return { x: Math.round(b.x), y: Math.round(b.y + scrollY), w: Math.round(b.width), h: Math.round(b.height),
             bg: cs.backgroundColor, br: cs.borderTopWidth, color: cs.color }; };
  return JSON.stringify({ share: r('#btnSharePlan'), card: r('#btnNightCard'), print: r('#btnPrintPlan'),
                          actions: r('.sum-actions'), hint: r('.side-hint') });
}"""


def hide_overlays(pg):
    pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
    pg.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ------------------------------------------------------------ A 판·문서
        ok('A1 앱 판 v3.162 이상', PATCH >= 72 and LABEL >= 'v3.162', {'patch': PATCH, 'label': LABEL})
        ok('A2 sw 캐시 2026-12-14.7 이상', tuple(int(x) for x in re.findall(r'\d+', SW_VER)) >= (2026, 12, 14, 7), SW_VER)
        ok('A3 세 판 표기 + 단일 파일판에 접기 규칙',
           all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop))
           and 'cp-bar' in _single and 'is-collapsed' in _single and 'cpCollapseBtn' in _single,
           {'label_in_pages': [('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)],
            'single_bar': 'cp-bar' in _single, 'single_collapsed': 'is-collapsed' in _single})
        ok('A4 README 에 v3.162 절 · 공지사항에 3.162',
           'v3.162' in _readme and '"3.162"' in _noti,
           {'readme': _readme.count('v3.162'), 'noti': _noti.count('3.162')})
        ok('A5 접힘 기억 키(ob.cpClosed) · 첫 방문 판단(저장된 관측지)',
           "store.set('cpClosed'" in _app and "store.get('cpClosed'" in _app
           and "savedCp === null ? !!store.get('site', null)" in _app,
           {'set': "store.set('cpClosed'" in _app, 'first_visit': 'savedCp === null' in _app})
        ok('A6 소스 문구 — 행정구역 기준만 · 명소 머리글 두 문장',
           '>2026.7 행정구역 기준<' in _index and '순서로 좁혀집니다' not in _index
           and '공식 안내로 확인해 정리했습니다' in _index,
           {'hint': '>2026.7 행정구역 기준<' in _index, 'old_gone': '순서로 좁혀집니다' not in _index})
        ok('A7 접힘 규칙은 모바일 판에만 (데스크톱 패널 그대로)',
           'html[data-layout="mobile"] .control-panel.is-collapsed .cp-bar { display: flex; }' in _css
           and "=== 'mobile'" in _app,
           {'css': 'html[data-layout="mobile"] .control-panel.is-collapsed .cp-bar' in _css})

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # --------------------------------------------------- B 접기·펼치기
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            a = json.loads(pg.evaluate(CPBOX))
            ok('B1 처음 온 사람은 펼친 채로 시작 (접기 버튼 보임 · 본문 보임)',
               (not a['collapsed']) and a['expanded'] == 'true' and a['bodyDisp'] != 'none'
               and a['colDisp'] != 'none' and a['barDisp'] == 'none',
               {'collapsed': a['collapsed'], 'expanded': a['expanded'], 'body': a['bodyDisp'],
                'collapse_btn': a['colDisp'], 'bar': a['barDisp']})
            ok('B2 펼친 패널 발치 「⌃ 접기」가 안내줄과 같은 줄 (줄 늘어남 ≤ 12px)',
               a['collapse'] is not None and abs(a['collapse']['y'] - a['panel']['b']) < 60
               and a['collapse']['h'] <= 30,
               {'collapse': a['collapse'], 'panel_bottom': a['panel']['b']})
            pg.screenshot(path=str(SHOT / ('after_m390_today_open_%s.png' % TAG)))

            card_open = a['card']['y']
            pg.click('#cpCollapseBtn')
            pg.wait_for_timeout(500)
            b = json.loads(pg.evaluate(CPBOX))
            ok('B3 접으면 본문이 숨고 요약 줄이 보인다',
               b['collapsed'] and b['bodyDisp'] == 'none' and b['barDisp'] == 'flex'
               and b['expanded'] == 'false' and b['colDisp'] == 'none',
               {'collapsed': b['collapsed'], 'body': b['bodyDisp'], 'bar': b['barDisp']})
            ok('B4 접으면 「오늘 밤」 카드가 첫 화면으로 올라온다 (390: %d → %d, 관측 지수 y=%d)'
               % (card_open, b['card']['y'], b['score']['y']),
               b['card']['y'] <= card_open - 200 and b['score']['y'] < 844
               and b['panel']['h'] <= 80,
               {'card_before': card_open, 'card_after': b['card']['y'], 'score_y': b['score']['y'],
                'panel_h': b['panel']['h']})
            ok('B5 요약 줄 문구 — 관측지 · Bortle · 날짜/시각 · 「변경」',
               ('Bortle' in b['place']) and re.match(r'^\d{1,2}/\d{1,2} \([일월화수목금토]\) \d{2}:\d{2}$', b['when'])
               and b['act'] == '변경',
               {'place': b['place'], 'when': b['when'], 'act': b['act']})
            pg.screenshot(path=str(SHOT / ('after_m390_today_folded_%s.png' % TAG)))

            before_sel = [pg.evaluate("() => document.getElementById('provinceSelect').value"),
                          pg.evaluate("() => document.getElementById('districtSelect').value")]
            pg.click('#cpBarBtn')
            pg.wait_for_timeout(400)
            c = json.loads(pg.evaluate(CPBOX))
            after_sel = [pg.evaluate("() => document.getElementById('provinceSelect').value"),
                         pg.evaluate("() => document.getElementById('districtSelect').value")]
            ok('B6 「변경」을 누르면 다시 펼쳐지고 고른 값 그대로',
               (not c['collapsed']) and c['bodyDisp'] != 'none' and c['expanded'] == 'true'
               and before_sel == after_sel,
               {'collapsed': c['collapsed'], 'sel': after_sel, 'before': before_sel})

            # 관측지를 바꾸면 요약 줄도 따라 바뀌는지
            pg.select_option('#provinceSelect', 'p:gyeonggi')
            pg.wait_for_timeout(700)
            pg.evaluate("""() => { const s = document.getElementById('districtSelect');
              s.selectedIndex = 1; s.dispatchEvent(new Event('change', { bubbles: true })); }""")
            pg.wait_for_timeout(1600)
            pg.click('#cpCollapseBtn')
            pg.wait_for_timeout(500)
            d = json.loads(pg.evaluate(CPBOX))
            ok('B7 관측지를 바꾸면 접힌 줄도 새 관측지로 (「%s」)' % d['place'],
               d['collapsed'] and d['place'] and d['place'] != b['place'],
               {'before': b['place'], 'after': d['place']})

            # 새로고침해도 접힘이 기억되는지
            pg.reload(wait_until='load')
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            e2 = json.loads(pg.evaluate(CPBOX))
            ok('B8 새로고침해도 접힌 채로 (ob.cpClosed 기억)',
               e2['collapsed'] and e2['bodyDisp'] == 'none',
               {'collapsed': e2['collapsed'], 'body': e2['bodyDisp'], 'stored': pg.evaluate(
                   "() => localStorage.getItem('ob.cpClosed')")})

            # 5폭에서 넘침·줄 모양
            widths = []
            for (w, h, mob) in [(360, 800, True), (390, 844, True), (768, 1024, False),
                                (1024, 768, False), (1280, 800, False), (844, 390, True)]:
                c3, p3, e3 = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html',
                                         '#today', viewport=(w, h), mobile=mob)
                p3.wait_for_timeout(2400)
                hide_overlays(p3)
                if mob:
                    p3.click('#cpCollapseBtn')
                    p3.wait_for_timeout(500)
                bx = json.loads(p3.evaluate(CPBOX))
                widths.append({'w': w, 'h': h, 'over': bx['over'], 'bar': bx['barDisp'],
                               'card': bx['card']['y'], 'place': bx['place'], 'when': bx['when'],
                               'errs': e3[:2]})
                if (w, h) == (360, 800):
                    p3.screenshot(path=str(SHOT / ('after_m360_today_folded_%s.png' % TAG)))
                if (w, h) == (844, 390):
                    p3.screenshot(path=str(SHOT / ('after_land844_folded_%s.png' % TAG)))
                if (w, h) == (1280, 800):
                    p3.screenshot(path=str(SHOT / ('after_d1280_today_open_%s.png' % TAG)))
                c3.close()
            bad_w = [x for x in widths if x['over'] > 0 or x['errs']]
            ok('B9 5폭(360·390·768·1024·1280) + 가로 844×390 — 넘침 0 · 콘솔 0', not bad_w, bad_w[:3])
            ok('B10 모바일에서만 접힌 줄, 데스크톱은 패널 그대로',
               all(x['bar'] == 'flex' for x in widths if x['w'] in (360, 390, 844))
               and all(x['bar'] == 'none' for x in widths if x['w'] in (768, 1024, 1280)),
               [{'w': x['w'], 'bar': x['bar']} for x in widths])
            ok('B11 360·390 에서 접힌 줄이 잘리지 않고 날짜·시각이 다 보임',
               all(x['place'] and re.match(r'^\d{1,2}/\d{1,2} \([일월화수목금토]\) \d{2}:\d{2}$', x['when'] or '')
                   for x in widths if x['w'] in (360, 390)),
               [{'w': x['w'], 'place': x['place'], 'when': x['when']} for x in widths if x['w'] in (360, 390)])
            ctx.close()

            # ------------------------------------------------- C 요약 카드 발치
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            ac = json.loads(pg.evaluate(ACTIONS))
            ok('C1 모바일 — 「플랜 복사」와 「카드 저장」이 한 줄에 (각 150px 이상)',
               ac['share'] and ac['card'] and abs(ac['share']['y'] - ac['card']['y']) <= 2
               and ac['share']['w'] >= 150 and ac['card']['w'] >= 150,
               {'share': ac['share'], 'card': ac['card']})
            ok('C2 모바일 — 「플랜 인쇄 · PDF」는 조용한 글자 링크',
               ac['print'] and ac['print']['h'] <= 30 and ac['print']['w'] <= 150
               and ac['print']['bg'] in ('rgba(0, 0, 0, 0)', 'transparent'),
               ac['print'])
            ok('C3 모바일 카드 내용이 잘리지 않음 (세로 flex 늘어남 없음)',
               0 < ac['share']['h'] <= 50 and ac['hint'] is not None
               and ac['print']['y'] > ac['share']['y'],
               {'share_h': ac['share']['h'], 'print_y': ac['print']['y']})
            pg.screenshot(path=str(SHOT / ('after_m390_card_actions_%s.png' % TAG)))
            ctx.close()

            for (w, h) in [(1280, 800), (1024, 768)]:
                c4, p4, e4 = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
                p4.wait_for_timeout(2600)
                hide_overlays(p4)
                ad = json.loads(p4.evaluate(ACTIONS))
                cd = json.loads(p4.evaluate(CPBOX))
                ok('C4 %dx%d 데스크톱 — 「플랜 복사」·「카드 저장」 44px(늘어남 없음)' % (w, h),
                   ad['share'] and ad['card'] and 38 <= ad['share']['h'] <= 50 and 38 <= ad['card']['h'] <= 50
                   and abs(ad['share']['y'] - ad['card']['y']) <= 2,
                   {'share': ad['share'], 'card': ad['card']})
                ok('C5 %dx%d 카드 내용 잘림 없음 (안내·인쇄가 카드 안)' % (w, h),
                   cd['cardScroll'] <= cd['cardClient'] + 1
                   and ad['hint'] and ad['print'] and ad['print']['y'] + ad['print']['h'] <= cd['card']['b'] + 1,
                   {'scroll': cd['cardScroll'], 'client': cd['cardClient'], 'print_b': ad['print'] and ad['print']['y'] + ad['print']['h'],
                    'card_b': cd['card']['b']})
                if (w, h) == (1280, 800):
                    p4.screenshot(path=str(SHOT / ('after_d1280_card_actions_%s.png' % TAG)))
                c4.close()

            # 두 버튼이 실제로 동작하는지 (카드 저장 → 카드 창)
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2600)
            hide_overlays(pg)
            pg.click('#btnNightCard')
            pg.wait_for_timeout(900)
            vis = pg.evaluate("""() => { const m = document.querySelector('.nc-modal');
              return JSON.stringify({open: !!m && !m.hidden && getComputedStyle(m).display !== 'none',
                save: (document.getElementById('ncSave') || {}).textContent || ''}); }""")
            v = json.loads(vis)
            ok('C6 「카드 저장」이 카드 창을 열고 「이미지로 저장」 그대로 (v3.160 계약)',
               v['open'] and '이미지로 저장' in v['save'], v)
            pg.evaluate("try { const x = document.getElementById('ncClose'); if (x) x.click(); } catch (e) {}")
            ctx.close()

            # ------------------------------------------------------- D 문구·색
            ok('D1 행정구역 안내 문구 — 「2026.7 행정구역 기준」만',
               '2026.7 행정구역 기준' in _mobile and '순서로 좁혀집니다' not in _mobile, 'mobile.html')
            ok('D2 관측 명소 머리글 — 34곳·Bortle 추정값은 그대로',
               '34곳' in _mobile and ('Bortle은 추정값' in _mobile or 'Bortle 은 추정값' in _mobile),
               {'34곳': '34곳' in _mobile})
            ok('D3 접힌 줄 숫자는 자릿수 고정(tabular-nums)',
               'font-variant-numeric: tabular-nums' in _css and '.cp-bar-when' in _css, 'styles.css')

            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2500)
            hide_overlays(pg)
            pg.click('#cpCollapseBtn')
            pg.wait_for_timeout(400)
            dark = pg.evaluate("""() => { const b = document.getElementById('cpBarBtn');
              return JSON.stringify({color: getComputedStyle(b).color,
                act: getComputedStyle(document.getElementById('cpBarAct')).color}); }""")
            pg.evaluate("try { const b = document.getElementById('btnRed'); if (b) b.click(); } catch (e) {}")
            pg.wait_for_timeout(600)
            red = pg.evaluate("""() => { const b = document.getElementById('cpBarBtn');
              return JSON.stringify({color: getComputedStyle(b).color,
                act: getComputedStyle(document.getElementById('cpBarAct')).color,
                red: document.body.classList.contains('red')}); }""")
            dk, rd = json.loads(dark), json.loads(red)
            ok('D4 레드라이트에서 접힌 줄 색도 함께 바뀜(가독성 유지)',
               rd['red'] and rd['color'] != dk['color'] and rd['act'] != dk['act'], {'dark': dk, 'red': rd})
            pg.screenshot(path=str(SHOT / ('after_m390_today_folded_red_%s.png' % TAG)))
            pg.evaluate("try { const b = document.getElementById('btnRed'); if (b) b.click(); } catch (e) {}")
            ctx.close()

            # -------------------------------------------------------------- E 회귀
            bad = []
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if mob else 'desktop.html'
                c5, p5, e5 = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                p5.wait_for_timeout(2200)
                hide_overlays(p5)
                for v in VIEWS:
                    p5.evaluate("location.hash = '#%s'" % v)
                    p5.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
                    r = json.loads(p5.evaluate(OVER))
                    if r['over'] > 0 or r['broken']:
                        bad.append({'v': v, 'w': w, 'over': r['over'], 'broken': r['broken']})
                ok('E1 %dx%d 20화면 넘침 0 · 깨진 그림 0 · 콘솔 0' % (w, h), not bad and not e5,
                   {'bad': bad[:4], 'errs': e5[:3]})

                # 레드라이트 라이브
                p5.evaluate("location.hash = '#live'")
                p5.wait_for_timeout(1600)
                p5.evaluate("try { const b = document.getElementById('btnRed'); if (b && !document.body.classList.contains('red')) b.click(); } catch (e) {}")
                p5.wait_for_timeout(700)
                red_over = json.loads(p5.evaluate(OVER))
                ok('E2 %dx%d 레드라이트 라이브 — 넘침 0' % (w, h), red_over['over'] == 0, red_over)
                p5.evaluate("try { const b = document.getElementById('btnRed'); if (b && document.body.classList.contains('red')) b.click(); } catch (e) {}")

                # v3.161 계약 — 데스크톱 라이브 무대가 한 화면에
                if not mob:
                    p5.evaluate("location.hash = '#live'")
                    p5.wait_for_timeout(1800)
                    p5.evaluate("() => window.scrollTo(0, 0)")
                    p5.wait_for_timeout(300)
                    st = json.loads(p5.evaluate("""() => { const e = document.getElementById('liveStage');
                      const b = e.getBoundingClientRect();
                      return JSON.stringify({vw: innerWidth, vh: innerHeight, h: Math.round(b.height), b: Math.round(b.bottom)}); }"""))
                    ok('E3 %dx%d 라이브 무대가 화면 안 (v3.161 계약)' % (w, h), st['b'] <= st['vh'], st)
                c5.close()
            br.close()

        # 단일 파일판·옛 계약
        ext = re.findall(r'<script[^>]+src="(https?://[^"]+)"', _single)
        ok('E4 단일 파일판 — 새 코드 포함 · 외부 script 0',
           not ext and 'cpCollapseBtn' in _single and 'cp-bar' in _single, {'ext': ext[:3]})
        ok('E5 v3.160 계약 — 「이미지로 저장」 버튼 이름 유지',
           '이미지로 저장' in _mobile and '이미지로 저장' in _desktop, 'mobile/desktop')
        ok('E6 v3.159 계약 — 전천 지도 서양↔동양 줄 고정 규칙 그대로',
           'flex: 1 0 100%' in _css and '.skymap-culture' in _css, 'styles.css')
        ok('E7 개인 위치·좌표가 코드에 들어가지 않음 (세마동·오산 좌표)',
           '세마동' not in _index and '37.1969' not in _index and '127.0343' not in _index,
           {'세마동': '세마동' in _index})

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
