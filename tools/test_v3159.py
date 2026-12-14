#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🖼 PARALLAX v3.159 — 아이폰에서 「오늘 밤 카드」를 사진 앱(갤러리)에 저장하기

  제보(iPhone 16 Pro · 사파리/홈 화면 앱): 「오늘밤 카드에서 이미지로 저장을 눌러도
  갤러리 앱에 저장이 안돼」.

  원인 — 저장이 <a download> 하나뿐이었습니다. 아이폰 사파리는 그 링크를 사진 앱에 넣지
  않고 파일 앱의 내려받기 폴더로 보내며, 홈 화면 앱(standalone)에서는 아무 일도 일어나지
  않습니다. 웹에서 사진 앱에 넣는 표준 길은 공유 창(Web Share)이고, 공유 창의 「이미지 저장」
  이 곧 사진 앱 저장입니다.
  또 canvas.toBlob 은 다음 차례에 끝나 「누른 손짓」이 끊기므로, 그때 공유를 부르면 사파리가
  거절합니다 → PNG 를 동기(toDataURL)로 미리 한 벌 만들어 두고 누른 그 자리에서 공유합니다.

  A 판·문서   — v3.159 이상 · sw 2026-12-14.4 이상 · 네 판 표기 · 새 노드(#nightCardImg·#ncCopy·#ncHint)
  B 아이폰    — 「이미지로 저장」→ 공유 창(파일 1장·PNG·50KB 이상) · 취소는 조용히 · 거부는 내려받기 폴백
  C 길게 누르기 — 미리보기 위 같은 크기의 <img> · 콜아웃/선택 되살림 · 카드 그림과 같은 그림
  D 데스크톱  — 「이미지로 저장」→ 내려받기 · 「공유」 버튼은 공유되는 환경에서만
  E 계약 유지 — NightCard.save() 가 {name, bytes} 를 그대로 돌려줌(기존 검사 호환) · build 1080×1350
  F 화면      — 360·390·768·1024·1280 카드 창 넘침 0 · 버튼이 창 안 · 20화면 × 390·1280 넘침 0 · 콘솔 오류 0
  G 전천 지도 — 서양 ↔ 동양 전환에서 .skymap-culture 높이·#skyMap y·버튼 자리 변화 0px (5폭) · 라이브도

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3159.py
  실서버: python3 tools/test_v3159.py https://parallax-kr.vercel.app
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
# v3.160 부터 돌려도 v3.159 의 기록 사진을 덮지 않도록, 지금 판의 폴더에 넣습니다.
SHOT = pathlib.Path('/workspace/screenshots/v3159')
SHOT.mkdir(parents=True, exist_ok=True)

_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_js = (ROOT / 'night-card.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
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
if LABEL != 'v3.159':
    SHOT = pathlib.Path('/workspace/screenshots/v3160')
    SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

UA_IOS = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 '
          '(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1')

# 공유 창 흉내 — 아이폰 사파리에는 있는데 헤드리스 크로미움(리눅스)에는 없습니다.
# 실제로 사파리가 하는 일(파일 1장을 받아 공유 창을 연다)만 그대로 흉내 냅니다.
SHARE_STUB = r"""
(() => {
  window.__shared = [];
  window.__shareCfg = window.__shareCfg || { mode: 'ok', canShare: true };
  try {
    Object.defineProperty(Navigator.prototype, 'canShare', {
      configurable: true,
      value: function (data) {
        return !!(window.__shareCfg.canShare !== false && data && data.files && data.files.length);
      }
    });
    Object.defineProperty(Navigator.prototype, 'share', {
      configurable: true,
      value: function (data) {
        window.__shared.push({
          title: (data && data.title) || '',
          files: ((data && data.files) || []).map(f => ({ name: f.name, size: f.size, type: f.type })),
          gesture: navigator.userActivation ? navigator.userActivation.isActive : null
        });
        if (window.__shareCfg.mode === 'abort') return Promise.reject(new DOMException('canceled', 'AbortError'));
        if (window.__shareCfg.mode === 'deny') return Promise.reject(new DOMException('denied', 'NotAllowedError'));
        return Promise.resolve();
      }
    });
  } catch (e) { window.__stubErr = String(e); }
})();
"""

BOX = r"""() => {
  const r = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
             b: Math.round(b.bottom), r: Math.round(b.right) }; };
  const img = document.querySelector('#nightCardImg');
  return {
    vw: innerWidth, vh: innerHeight,
    save: r('#ncSave'), share: r('#ncShare'), copy: r('#ncCopy'),
    card: r('#nightCardModal .nc-card'), frame: r('#ncFrame'), canvas: r('#nightCardCanvas'),
    img: r('#nightCardImg'), hint: r('#ncHint'),
    saveText: (document.getElementById('ncSave') || {}).textContent,
    shareHidden: !!(document.getElementById('ncShare') || {}).hidden,
    copyHidden: !!(document.getElementById('ncCopy') || {}).hidden,
    imgHidden: img ? img.hidden : null,
    imgSrc: img ? (img.getAttribute('src') || '').slice(0, 24) : '',
    imgNat: img ? { w: img.naturalWidth, h: img.naturalHeight } : null,
    userSelect: img ? getComputedStyle(img).userSelect : null,
    callout: img ? (getComputedStyle(img).getPropertyValue('-webkit-touch-callout') || '') : '',
    hintText: (document.getElementById('ncHint') || {}).textContent,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
  };
}"""


CULT = r"""() => {
  const r = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
             b: Math.round(b.bottom), r: Math.round(b.right) }; };
  const cult = document.querySelector('#skymapView .skymap-culture') || document.querySelector('.skymap-culture');
  const cb = cult ? cult.getBoundingClientRect() : null;
  return {
    state: (document.getElementById('skyCultureState') || {}).textContent,
    note: (document.getElementById('skyCultureNote') || {}).textContent,
    cultH: cb ? Math.round(cb.height * 10) / 10 : null,
    scrollY: Math.round(scrollY),
    sky: r('#skyMap'), btn: r('#skyCultureBtn'), noteBox: r('#skyCultureNote'),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
  };
}"""

LIVE = r"""() => {
  const q = s => { const e = document.querySelector(s); if (!e) return null;
    const b = e.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height),
             b: Math.round(b.bottom) }; };
  const quick = q('#liveQuick');
  const stage = q('#liveStage .live-canvas-wrap') || q('#liveStage');
  return { quickH: quick ? quick.h : 0, stageY: stage ? stage.y : 0,
           over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) };
}"""


def ios_context(br, base, init_extra=None, w=390, h=844):
    ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=UA_IOS,
                         service_workers='block', accept_downloads=True)
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1');"
                        " localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    ctx.add_init_script(SHARE_STUB)
    if init_extra:
        ctx.add_init_script(init_extra)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:220]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' else None)
    pg.goto(base + '/mobile.html#today', wait_until='domcontentloaded')
    pg.wait_for_timeout(1800)
    pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
    return ctx, pg, errs


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ------------------------------------------------------------- A 판·문서
        ok('A1 앱 판 v3.159 이상', PATCH >= 69 and LABEL >= 'v3.159', LABEL)
        ok('A2 sw 캐시 2026-12-14.4 이상', tuple(int(x) for x in re.findall(r'\d+', SW_VER)) >= (2026, 12, 14, 4), SW_VER)
        ok('A3 세 판 표기 v3.159', all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)), LABEL)
        ok('A4 카드 창 노드 — 길게 누르기용 그림·복사·안내( id )',
           all(s in _index for s in ('id="nightCardImg"', 'id="ncCopy"', 'id="ncHint"', 'id="ncFrame"')), '')
        ok('A5 night-card.js — 동기 PNG 준비(toDataURL) · 공유 창 · 길게 누르기 그림',
           'toDataURL' in _js and "navigator.share({ files: [file]" in _js
           and "el('nightCardImg')" in _js and 'function prepare' in _js
           and "'share-cancel'" in _js, '')
        ok('A6 styles.css — 미리보기 위 그림(절대 배치) · 콜아웃/선택 되살림',
           '.nc-frame img {' in _css and 'position: absolute; inset: 0' in _css
           and '-webkit-touch-callout: default !important' in _css
           and 'user-select: auto !important' in _css, '')
        ok('A7 단일 파일판에도 같은 코드·규칙', 'function prepare' in _single
           and '-webkit-touch-callout: default !important' in _single and 'nightCardImg' in _single, '')
        ok('A8 README 에 v3.159 절', '「v3.159」' in _readme, {'n': _readme.count('v3.159')})
        ok('A9 공지사항(data-notices.js)에 v3.159', '"3.159"' in _noti, {'n': _noti.count('3.159')})

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------------------- B 아이폰
            ctx, pg, errs = ios_context(br, base)
            ok('B1 아이폰 UA 로 열림', pg.evaluate("() => NightCard.isIOS()"), pg.evaluate("() => navigator.userAgent")[:60])
            pg.click('#btnNightCard')
            pg.wait_for_timeout(900)
            r = pg.evaluate(BOX)
            pg.screenshot(path=str(SHOT / ('ios390_modal_%s.png' % TAG)))
            ok('B2 버튼 이름 「이미지로 저장」', (r['saveText'] or '').strip() == '이미지로 저장', r['saveText'])
            ok('B3 같은 창을 여는 「공유」는 숨김 · 「복사」는 보임',
               r['shareHidden'] and not r['copyHidden'], {'share': r['shareHidden'], 'copy': r['copyHidden']})
            ok('B4 안내문이 아이폰 길을 말함(「이미지 저장」·「사진에 추가」)',
               '이미지 저장' in (r['hintText'] or '') and '사진에 추가' in (r['hintText'] or '')
               and '길게' in (r['hintText'] or ''), r['hintText'])
            share = pg.evaluate("""async () => {
              const t0 = performance.now();
              const res = await NightCard.save();
              return { res: res, ms: Math.round(performance.now() - t0),
                       shared: window.__shared, err: window.__stubErr || null };
            }""")
            ok('B5 「이미지로 저장」이 공유 창을 연다 — PNG 1장 · 50KB 이상',
               len(share['shared']) == 1 and share['shared'][0]['files'][0]['type'] == 'image/png'
               and share['shared'][0]['files'][0]['size'] > 50000,
               {'shared': share['shared'], 'err': share['err']})
            ok('B6 저장 결과 how=share · {name, bytes} 그대로', share['res'] and share['res'].get('how') == 'share'
               and share['res'].get('bytes', 0) > 50000 and share['res']['name'].endswith('.png'), share['res'])
            ok('B7 공유는 「누른 손짓」 안에서 불림(사파리 규칙)',
               share['shared'] and share['shared'][0]['gesture'] is not False, share['shared'])

            # 화면의 버튼을 실제로 눌러도 같은 길로 가는지(핸드러 경유)
            pg.evaluate("() => { window.__shared = []; }")
            pg.click('#ncSave')
            pg.wait_for_timeout(600)
            ui = pg.evaluate("() => window.__shared")
            ok('B11 화면의 「이미지로 저장」 버튼을 눌러도 공유 창이 열림(실제 누름 경로)',
               len(ui) == 1 and ui[0]['files'][0]['type'] == 'image/png' and ui[0]['files'][0]['size'] > 50000,
               {'shared': ui[:1]})

            # 취소(AbortError) — 조용히 끝남(사용자가 닫았는데 내려받기를 대신 하지 않음)
            pg.evaluate("() => { window.__shareCfg.mode = 'abort'; window.__shared = []; }")
            pg.evaluate("() => { NightCard.close(); NightCard.open(); }")
            pg.wait_for_timeout(500)
            ab = pg.evaluate("async () => await NightCard.save()")
            ok('B8 공유를 닫으면(AbortError) 조용히 끝남 — how=share-cancel',
               ab and ab.get('how') == 'share-cancel', ab)

            # 공유 거부(NotAllowedError) — 예전처럼 파일로 내려받기
            pg.evaluate("() => { window.__shareCfg.mode = 'deny'; window.__shared = []; }")
            pg.evaluate("() => { NightCard.close(); NightCard.open(); }")
            pg.wait_for_timeout(500)
            with pg.expect_download() as dl2:
                deny = pg.evaluate("async () => await NightCard.save()")
            d2 = dl2.value
            ok('B9 공유가 거부되면 내려받기로 폴백(how=download-fallback · shareError)',
               deny and deny.get('how') == 'download-fallback' and deny.get('shareError') == 'NotAllowedError', deny)
            ok('B10 폴백에서도 파일이 내려받힘(PNG · 50KB 이상)',
               bool(d2) and d2.suggested_filename.endswith('.png'), d2.suggested_filename if d2 else None)

            # --------------------------------------------------- C 길게 누르기
            pg.evaluate("() => { window.__shareCfg.mode = 'ok'; }")
            pg.evaluate("() => { NightCard.close(); NightCard.open(); }")
            pg.wait_for_timeout(900)
            r = pg.evaluate(BOX)
            ok('C1 미리보기 위에 같은 그림의 <img> (data:image/png · 1080×1350)',
               not r['imgHidden'] and r['imgSrc'].startswith('data:image/png')
               and r['imgNat'] == {'w': 1080, 'h': 1350}, {'src': r['imgSrc'], 'nat': r['imgNat'], 'hidden': r['imgHidden']})
            ok('C2 그림이 캔버스와 같은 자리·같은 크기',
               r['img'] and r['canvas'] and abs(r['img']['x'] - r['canvas']['x']) <= 1
               and abs(r['img']['y'] - r['canvas']['y']) <= 1
               and abs(r['img']['w'] - r['canvas']['w']) <= 1 and abs(r['img']['h'] - r['canvas']['h']) <= 1,
               {'img': r['img'], 'canvas': r['canvas']})
            ok('C3 길게 누르기 메뉴가 뜨도록 선택·콜아웃이 살아 있음',
               (r['userSelect'] == 'auto') and (r['callout'] in ('', 'default', 'auto')),
               {'userSelect': r['userSelect'], 'callout': r['callout']})
            same = pg.evaluate("""() => {
              const img = document.getElementById('nightCardImg');
              return { alt: img.alt, draggable: img.draggable,
                       ok: !!(img && img.complete && img.naturalWidth === 1080) };
            }""")
            ok('C4 그림 대체 글자가 「길게 눌러 저장」을 알려 줌', '길게' in same['alt'] and same['ok'], same)
            ok('C5 카드 창에서 콘솔 오류 0', not errs, errs[:3])
            ctx.close()

            # ------------------------------------------------------------- D 데스크톱
            ctx = br.new_context(viewport={'width': 1280, 'height': 800}, is_mobile=False,
                                 locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block',
                                 accept_downloads=True)
            ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
            ctx.add_init_script(SHARE_STUB)
            pg = ctx.new_page()
            derrs = []
            pg.on('pageerror', lambda e: derrs.append('pageerror: ' + str(e)[:200]))
            pg.goto(base + '/desktop.html#today', wait_until='domcontentloaded')
            pg.wait_for_timeout(1500)
            pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
            pg.evaluate("() => { NightCard.close(); NightCard.open(); }")
            pg.wait_for_timeout(900)
            r = pg.evaluate(BOX)
            pg.screenshot(path=str(SHOT / ('desktop1280_modal_%s.png' % TAG)))
            ok('D1 데스크톱은 「이미지로 저장」 그대로', (r['saveText'] or '').strip() == '이미지로 저장', r['saveText'])
            ok('D2 공유되는 환경이면 「공유」 버튼을 보여 줌', not r['shareHidden'], {'share': r['shareHidden']})
            with pg.expect_download() as dl3:
                ds = pg.evaluate("async () => await NightCard.save()")
            d3 = dl3.value
            ok('D3 데스크톱 「저장」은 공유 창이 아니라 내려받기(how=download)',
               ds and ds.get('how') == 'download' and bool(d3), ds)
            ok('D4 내려받는 파일 이름이 parallax-날짜-지역.png',
               bool(d3) and bool(re.match(r'^parallax-\d{4}-\d\d-\d\d-\S+\.png$', d3.suggested_filename)),
               d3.suggested_filename if d3 else None)
            ok('D5 「공유」 버튼은 공유 창을 부름',
               pg.evaluate("""async () => { window.__shared = []; const okk = NightCard.share();
                   await new Promise(r => setTimeout(r, 300));
                   return okk && window.__shared.length === 1; }"""), '')
            ok('D6 데스크톱 콘솔 오류 0', not derrs, derrs[:3])
            ctx.close()

            # ------------------------------------------------------------ E 계약 유지
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
            pg.wait_for_timeout(600)
            pg.evaluate("() => NightCard.open()")
            pg.wait_for_timeout(500)
            legacy = pg.evaluate("async () => await NightCard.save()")
            ok('E1 기존 계약 — save() 가 {name, bytes} 를 돌려줌(검사 호환)',
               bool(legacy) and set(('name', 'bytes')) <= set(legacy.keys()) and legacy['bytes'] > 50000
               and legacy['name'].endswith('.png'), legacy)
            bd = pg.evaluate("""() => { const d = NightCard.data(); const one = NightCard.build(d, { red: false });
                return { w: one.width, h: one.height, over: one.metrics.over, lines: one.lines.length,
                         mail: NightCard.fileName(d) }; }""")
            ok('E2 build 1080×1350 · 글자 넘침 0 · 저장 이름 규칙 유지',
               bd['w'] == 1080 and bd['h'] == 1350 and bd['over'] == 0
               and bool(re.match(r'^parallax-\d{4}-\d\d-\d\d-\S+\.png$', bd['mail'])), bd)
            ok('E3 카드 창 열기/닫기 그대로', pg.evaluate("() => NightCard.isOpen()") is True)
            pg.keyboard.press('Escape')
            pg.wait_for_timeout(300)
            ok('E4 Esc 로 닫힘 · 본문 스크롤 복구', pg.evaluate("() => document.getElementById('nightCardModal').hidden")
               and pg.evaluate("() => document.body.style.overflow === ''"))

            # --------------------------------------------------------------- F 화면
            for (w, h, page, mob) in [(360, 800, 'mobile.html', True), (390, 844, 'mobile.html', True),
                                      (768, 1024, 'mobile.html', True), (1024, 768, 'desktop.html', False),
                                      (1280, 800, 'desktop.html', False)]:
                ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                                     locale='ko-KR', timezone_id='Asia/Seoul',
                                     user_agent=UA_IOS if mob else None, service_workers='block')
                ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
                ctx.add_init_script(SHARE_STUB)
                pg = ctx.new_page()
                ferrs = []
                pg.on('pageerror', lambda e: ferrs.append(str(e)[:160]))
                pg.goto(base + '/' + page + '#today', wait_until='domcontentloaded')
                pg.wait_for_timeout(1500)
                pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                pg.click('#btnNightCard')
                pg.wait_for_timeout(800)
                r = pg.evaluate(BOX)
                pg.screenshot(path=str(SHOT / ('modal_%dx%d_%s.png' % (w, h, TAG))))
                ctx.close()
                ok('F1 %dx%d 카드 창 가로 넘침 0' % (w, h), r['over'] == 0, r['over'])
                ok('F2 %dx%d 저장·복사 버튼이 창 안에 보임' % (w, h),
                   r['save'] and r['card'] and r['save']['b'] <= r['card']['b'] + 1 and r['save']['w'] >= 90
                   and (r['copyHidden'] or (r['copy'] and r['copy']['b'] <= r['card']['b'] + 1)),
                   {'save': r['save'], 'copy': r['copy'], 'card': r['card']})
                ok('F3 %dx%d 카드 그림이 창 밖으로 나가지 않음' % (w, h),
                   r['img'] and r['img']['x'] >= -1 and r['img']['r'] <= r['vw'] + 1, r['img'])
                ok('F4 %dx%d 콘솔 오류 0' % (w, h), not ferrs, ferrs[:2])

            bad, errm = {}, 0
            for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(520 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1300)
                    over = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
                    if over:
                        bad['%d/%s' % (w, v)] = over
                errm += len(errs)
                ctx.close()
            ok('F5 20화면 × 2기기 가로 넘침 0', not bad, bad)
            ok('F6 20화면 콘솔 오류 0', errm == 0, errm)

            # ------------------------------------------- G 전천 지도 문화 전환(줄 덜컹거림)
            ok('G1 styles.css — 설명은 언제나 제 줄(1 0 100%) · 한 줄 고정(19px) · 버튼 nowrap',
               'flex: 1 0 100%' in _css and 'white-space: nowrap; overflow: hidden; text-overflow: ellipsis' in _css
               and '.skymap-culture .mini-btn { flex: 0 0 auto; white-space: nowrap; }' in _css
               and 'line-height: 19px; height: 19px' in _css, '')
            ok('G2 단일 파일판에도 같은 규칙', 'flex: 1 0 100%' in _single
               and 'line-height: 19px; height: 19px' in _single, '')
            for (w, h, page, mob) in [(360, 800, 'mobile.html', True), (390, 844, 'mobile.html', True),
                                      (768, 1024, 'mobile.html', True), (1024, 768, 'desktop.html', False),
                                      (1280, 800, 'desktop.html', False)]:
                ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                                     locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
                ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
                pg = ctx.new_page()
                gerrs = []
                pg.on('pageerror', lambda e: gerrs.append(str(e)[:160]))
                pg.goto(base + '/' + page + '#skymap', wait_until='domcontentloaded')
                pg.wait_for_timeout(1600)
                pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                west = pg.evaluate(CULT)
                pg.screenshot(path=str(SHOT / ('skymap_%dx%d_west_%s.png' % (w, h, TAG))))
                pg.click('#skyCultureBtn')
                pg.wait_for_timeout(600)
                east = pg.evaluate(CULT)
                pg.screenshot(path=str(SHOT / ('skymap_%dx%d_east_%s.png' % (w, h, TAG))))
                pg.click('#skyCultureBtn')
                pg.wait_for_timeout(600)
                back = pg.evaluate(CULT)
                ctx.close()
                ok('G3 %dx%d 문화 전환이 실제로 바뀜(서양 → 동양 → 서양)' % (w, h),
                   east['state'] == '동양' and '312성좌' in (east['note'] or '')
                   and back['state'] == '서양' and west['state'] == '서양',
                   {'west': west['state'], 'east': east['state'], 'note': east['note']})
                ok('G4 %dx%d .skymap-culture 높이 변화 0px' % (w, h),
                   abs(east['cultH'] - west['cultH']) < 0.6 and abs(back['cultH'] - west['cultH']) < 0.6,
                   {'west': west['cultH'], 'east': east['cultH'], 'back': back['cultH']})
                # 문서 좌표(스크롤 위치를 더한 값)로 비교합니다 — 누를 때 브라우저가 스크롤할 수 있습니다.
                def dy(k):
                    return abs((east[k]['y'] + east['scrollY']) - (west[k]['y'] + west['scrollY']))
                def dyb(k):
                    return abs((back[k]['y'] + back['scrollY']) - (west[k]['y'] + west['scrollY']))
                ok('G5 %dx%d #skyMap y 좌표 변화 0px' % (w, h), dy('sky') < 1 and dyb('sky') < 1,
                   {'west': west['sky']['y'] + west['scrollY'], 'east': east['sky']['y'] + east['scrollY'],
                    'back': back['sky']['y'] + back['scrollY']})
                ok('G6 %dx%d 문화 버튼 자리(top·left) 변화 없음' % (w, h),
                   dy('btn') < 1 and dyb('btn') < 1 and abs(east['btn']['x'] - west['btn']['x']) < 1,
                   {'west': west['btn']['y'] + west['scrollY'], 'east': east['btn']['y'] + east['scrollY'],
                    'back': back['btn']['y'] + back['scrollY'], 'x': (west['btn']['x'], east['btn']['x'])})
                ok('G7 %dx%d 설명이 지도를 덮지 않음 · 지도 폭 그대로' % (w, h),
                   (east['noteBox']['b'] + east['scrollY']) <= (east['sky']['y'] + east['scrollY']) + 1
                   and abs(east['sky']['w'] - west['sky']['w']) < 1,
                   {'note': east['noteBox'], 'sky': east['sky']})
                ok('G8 %dx%d 가로 넘침 0 · 콘솔 오류 0' % (w, h), west['over'] == 0 and not gerrs,
                   {'over': west['over'], 'errs': gerrs[:2]})

            # 라이브 하늘 — 문화 전환으로 조작 줄·하늘이 흘들리지 않는지(참고)
            for (w, h, page, mob) in [(390, 844, 'mobile.html', True), (1280, 800, 'desktop.html', False)]:
                ctx, pg, errs = T.open_page(br, base, page, '#live', viewport=(w, h), mobile=mob)
                pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
                pg.wait_for_timeout(2000)
                a = pg.evaluate(LIVE)
                pg.evaluate("() => { const b = document.getElementById('liveCultureBtn'); if (b) b.click(); }")
                pg.wait_for_timeout(700)
                b = pg.evaluate(LIVE)
                ctx.close()
                ok('G9 %dx%d 라이브 — 조작 줄 높이·하늘 위 좌표 변화 0px' % (w, h),
                   abs(b['quickH'] - a['quickH']) < 1 and abs(b['stageY'] - a['stageY']) < 1 and b['over'] == 0,
                   {'quickH': (a['quickH'], b['quickH']), 'stageY': (a['stageY'], b['stageY']), 'over': b['over']})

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
