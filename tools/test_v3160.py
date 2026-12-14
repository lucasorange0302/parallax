#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🏷️ PARALLAX v3.160 — 「오늘 밤 카드」 버튼 이름을 「이미지로 저장」으로 되돌리기

  요청(남현님 · iPhone 16 Pro 실기기 확인 뒤): v3.159 에서 아이폰 저장을 고치며 버튼 이름을
  「사진 앱에 저장」으로 바꿨는데, 사진 앱 저장은 잘 되니 **이름만** 원래대로 돌려 달라
  (「이름 돌려」).

  지켜야 할 것 — 이름만 바뀌고 저장 경로는 그대로:
    · 손에 든 기기에서 「이미지로 저장」을 누르면 공유 창(Web Share)이 열리고,
      공유 창의 「이미지 저장」이 사진 앱(갤러리) 저장입니다.
    · 미리보기 위 <img> 길게 누르기(「사진에 추가」) · 「복사」 · 아이폰에서 같은 창을 여는
      「공유」 숨김 · 데스크톱 내려받기는 v3.159 그대로.

  A 판·문서 — v3.160 · sw 2026-12-14.5 이상 · 네 판 표기 · README/공지 · 옛 이름이 남지 않음
  B 아이폰  — 「이미지로 저장」·「공유」 숨김·「복사」 보임·안내문·실제 누름 → 공유 창(PNG 50KB+)
  C 5폭    — 360·390·768(모바일)·1024·1280(데스크톱) 모두 「이미지로 저장」 · 넘침 0 · 오류 0
  D 데스크톱 — 「이미지로 저장」→ 내려받기 · 「공유」 보임
  E 계약    — save() 가 {name, bytes} 그대로 · build 1080×1350

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3160.py
  실서버: python3 tools/test_v3160.py https://parallax-kr.vercel.app
"""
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
SHOT = pathlib.Path('/workspace/screenshots/v3160')
SHOT.mkdir(parents=True, exist_ok=True)

_js = (ROOT / 'night-card.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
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

UA_IOS = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 '
          '(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1')

# 공유 창 흉내 — 아이폰 사파리에는 있고 헤드리스 크로미움에는 없습니다(v3.159 검사와 같은 흉내).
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
  return {
    vw: innerWidth, vh: innerHeight,
    save: r('#ncSave'), copy: r('#ncCopy'), card: r('#nightCardModal .nc-card'),
    saveText: (document.getElementById('ncSave') || {}).textContent,
    shareHidden: !!(document.getElementById('ncShare') || {}).hidden,
    copyHidden: !!(document.getElementById('ncCopy') || {}).hidden,
    hintText: (document.getElementById('ncHint') || {}).textContent,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
  };
}"""


def open_nc(br, base, page, viewport, mobile, ua=None):
    ctx = br.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, is_mobile=mobile,
                         has_touch=mobile, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=ua, service_workers='block', accept_downloads=True)
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1');"
                        " localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    ctx.add_init_script(SHARE_STUB)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:180]) if m.type == 'error' else None)
    pg.goto(base + '/' + page + '#today', wait_until='domcontentloaded')
    pg.wait_for_timeout(1600)
    pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
    pg.click('#btnNightCard')
    pg.wait_for_timeout(900)
    return ctx, pg, errs


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        # ------------------------------------------------------------- A 판·문서
        ok('A1 앱 판 v3.160 이상', PATCH >= 70 and LABEL >= 'v3.160', LABEL)
        ok('A2 sw 캐시 2026-12-14.5 이상', tuple(int(x) for x in re.findall(r'\d+', SW_VER)) >= (2026, 12, 14, 5), SW_VER)
        ok('A3 세 판 표기 v3.160', all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)), LABEL)
        ok('A4 README 에 v3.160 절 · 공지사항에 3.160',
           'v3.160' in _readme and '"3.160"' in _noti, {'readme': _readme.count('v3.160'), 'noti': _noti.count('3.160')})
        ok('A5 night-card.js — 버튼 이름은 기기와 무관하게 「이미지로 저장」',
           "if (save) save.textContent = '이미지로 저장';" in _js
           and 'save.textContent = (mobile' not in _js, '')
        ok('A6 옛 버튼 이름이 네 판·코드에 남지 않음(사진 앱은 저장 설명에만)',
           all("save.textContent = (mobile && shareOk) ? '사진 앱에 저장'" not in d for d in (_js, _single))
           and '「사진 앱에 저장」을 눌러 주세요' not in _js
           and '「이미지로 저장」을 눌러 주세요' in _js, '')

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------------------- B 아이폰
            ctx, pg, errs = open_nc(br, base, 'mobile.html', (390, 844), True, ua=UA_IOS)
            r = pg.evaluate(BOX)
            pg.screenshot(path=str(SHOT / ('ios390_modal_%s.png' % TAG)))
            ok('B1 아이폰 버튼 이름 「이미지로 저장」', (r['saveText'] or '').strip() == '이미지로 저장', r['saveText'])
            ok('B2 「공유」는 숨김 · 「복사」는 보임', r['shareHidden'] and not r['copyHidden'],
               {'share': r['shareHidden'], 'copy': r['copyHidden']})
            ok('B3 안내문이 「이미지로 저장」→ 공유 창 「이미지 저장」 · 길게 「사진에 추가」를 말함',
               all(s in (r['hintText'] or '') for s in ('이미지로 저장', '이미지 저장', '사진에 추가', '길게')),
               r['hintText'])
            pg.evaluate("() => { window.__shared = []; }")
            pg.click('#ncSave')
            pg.wait_for_timeout(700)
            ui = pg.evaluate("() => window.__shared")
            ok('B4 화면의 「이미지로 저장」을 누르면 공유 창 — PNG 1장 · 50KB 이상',
               len(ui) == 1 and ui[0]['files'][0]['type'] == 'image/png' and ui[0]['files'][0]['size'] > 50000,
               {'shared': ui[:1]})
            ok('B5 그 공유가 「누른 손짓」 안에서 불림(사파리 규칙)', bool(ui) and ui[0]['gesture'] is not False, '')
            ok('B6 카드 창에서 콘솔 오류 0', not errs, errs[:3])
            ctx.close()

            # ------------------------------------------------------------- C 5폭
            for (w, h, page, mob, ua) in [(360, 800, 'mobile.html', True, UA_IOS),
                                          (390, 844, 'mobile.html', True, UA_IOS),
                                          (768, 1024, 'mobile.html', True, UA_IOS),
                                          (1024, 768, 'desktop.html', False, None),
                                          (1280, 800, 'desktop.html', False, None)]:
                ctx, pg, ferrs = open_nc(br, base, page, (w, h), mob, ua=ua)
                r = pg.evaluate(BOX)
                pg.screenshot(path=str(SHOT / ('modal_%dx%d_%s.png' % (w, h, TAG))))
                ctx.close()
                ok('C1 %dx%d 저장 버튼 이름이 「이미지로 저장」' % (w, h),
                   (r['saveText'] or '').strip() == '이미지로 저장', r['saveText'])
                ok('C2 %dx%d 가로 넘침 0 · 버튼이 창 안 · 콘솔 오류 0' % (w, h),
                   r['over'] == 0 and r['save'] and r['card'] and r['save']['b'] <= r['card']['b'] + 1
                   and r['save']['w'] >= 90 and not ferrs,
                   {'over': r['over'], 'save': r['save'], 'card': r['card'], 'errs': ferrs[:2]})

            # ------------------------------------------------------------- D 데스크톱
            ctx = br.new_context(viewport={'width': 1280, 'height': 800}, is_mobile=False,
                                 locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block',
                                 accept_downloads=True)
            ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
            ctx.add_init_script(SHARE_STUB)
            pg = ctx.new_page()
            derrs = []
            pg.on('pageerror', lambda e: derrs.append(str(e)[:180]))
            pg.goto(base + '/desktop.html#today', wait_until='domcontentloaded')
            pg.wait_for_timeout(1500)
            pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
            pg.evaluate("() => { NightCard.close(); NightCard.open(); }")
            pg.wait_for_timeout(800)
            r = pg.evaluate(BOX)
            pg.screenshot(path=str(SHOT / ('desktop1280_modal_%s.png' % TAG)))
            ok('D1 데스크톱 「이미지로 저장」 그대로 · 「공유」 보임',
               (r['saveText'] or '').strip() == '이미지로 저장' and not r['shareHidden'],
               {'save': r['saveText'], 'share': r['shareHidden']})
            with pg.expect_download() as dl:
                ds = pg.evaluate("async () => await NightCard.save()")
            d = dl.value
            ok('D2 데스크톱 「저장」은 공유 창이 아니라 내려받기(how=download)',
               ds and ds.get('how') == 'download' and bool(d)
               and bool(re.match(r'^parallax-\d{4}-\d\d-\d\d-\S+\.png$', d.suggested_filename)), ds)
            ok('D3 데스크톱 콘솔 오류 0', not derrs, derrs[:2])
            ctx.close()

            # ------------------------------------------------------------- E 계약
            ctx, pg, errs = open_nc(br, base, 'mobile.html', (390, 844), True, ua=UA_IOS)
            legacy = pg.evaluate("async () => await NightCard.save()")
            ok('E1 save() 계약 유지 — {name, bytes} · 50KB 이상 PNG',
               bool(legacy) and set(('name', 'bytes')) <= set(legacy.keys())
               and legacy['bytes'] > 50000 and legacy['name'].endswith('.png'), legacy)
            bd = pg.evaluate("""() => { const d = NightCard.data(); const one = NightCard.build(d, { red: false });
                return { w: one.width, h: one.height, over: one.metrics.over }; }""")
            ok('E2 build 1080×1350 · 글자 넘침 0', bd['w'] == 1080 and bd['h'] == 1350 and bd['over'] == 0, bd)
            ctx.close()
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
