#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔭 PARALLAX v3.155 — 한글 낱말이 음절 중간에서 끊기던 것 (사이트 전체 줄바꿈)

  이번 판에서 고친 것 (2026-12-13 실브라우저 실측)
    · 브라우저 기본 줄바꿈은 한글을 **어느 음절에서나** 끊을 수 있어, 좁은 폭에서 낱말이
      갈렸습니다 — 「바로 찾아 줍니 / 다」·「상세 정보와 난이 / 도」·「커뮤 / 니티」.
      읽는 사람은 두 줄을 붙여 다시 읽어야 했습니다.
    · 실측(고치기 전, 20화면): 낱말 중간 끊김 **360폭 255곳 · 390폭 245곳 · 768폭 202곳 ·
      1024폭 190곳 · 1280폭 145곳**.
    → body 에 `word-break: keep-all` + `overflow-wrap: break-word`.
      낱말 단위로만 줄을 바꾸고, 낱말 하나가 줄보다 길 때(긴 주소·영문 이름)만 글자 단위로 넘깁니다.
      고친 뒤 같은 20화면 × 기기 5종에서 **끊김 0곳**, 가로 넘침 0 · 잘림 0 · 콘솔 오류 0.

  A 판·문서   — v3.155 · sw 2026-12-13.7 · README·공지·단일 파일판·레드라이트 팔레트
  B 낱말 끊김 — 기기 5종 × 20화면 낱말 중간 끊김 0 (고치기 전 수치를 함께 적어 둡니다)
  C 안전성   — 같은 20화면에서 가로 넘침 0 · 글자 잘림 0 · 긴 주소는 글자 단위로 넘어감
  D 레드라이트 — 끊김 0 · 붉은 팔레트 그대로 · 스크린샷
  E 회귀     — 기기 3종 × 20화면 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0 · 빈 링크 0 · 전후 스크린샷

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3155.py
  실서버: python3 tools/test_v3155.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots/v3155')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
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
# 고치기 전(v3.154) 실측 — 20화면에서 낱말 중간에서 줄이 바뀐 자리
BEFORE = {360: 255, 390: 245, 768: 202, 1024: 190, 1280: 145}

# 한 화면을 한 번에 재는 탐침 — 낱말 중간 끊김 · 가로 넘침 · 잘림 · 깨진 그림 · 빈 링크
PAGE = r"""() => {
  const HANGUL = /[가-힣]/;
  const de = document.documentElement, brk = [], clipped = [], broken = [], dead = [];
  document.querySelectorAll('section[data-view]:not([hidden])').forEach(sec => {
    sec.querySelectorAll('p, li, h1, h2, h3, h4, span, div, blockquote, td, dt, dd, summary, label, figcaption, a, button').forEach(el => {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) return;
      /* 낱말 중간 끊김 — 직접 텍스트를 글자 단위로 재어 줄이 바뀌는 자리를 봅니다. */
      if (cs.whiteSpace !== 'pre' && cs.whiteSpace !== 'nowrap' && cs.writingMode === 'horizontal-tb') {
        const direct = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim().length > 3);
        if (direct.length && r.width >= 40 && r.height >= 8) {
          const chars = [];
          direct.forEach(tn => {
            const txt = tn.textContent;
            for (let i = 0; i < txt.length; i++) {
              const rg = document.createRange();
              rg.setStart(tn, i); rg.setEnd(tn, i + 1);
              const rc = rg.getBoundingClientRect();
              if (rc.width === 0 && rc.height === 0) continue;
              chars.push({ ch: txt[i], line: Math.round(rc.top / 4) + ':' + Math.round(rc.height) });
            }
          });
          if (chars.length >= 6) {
            const hit = [];
            for (let i = 1; i < chars.length; i++) {
              if (chars[i].line !== chars[i - 1].line && HANGUL.test(chars[i - 1].ch) && HANGUL.test(chars[i].ch))
                hit.push(chars[i - 1].ch + '|' + chars[i].ch);
            }
            if (hit.length) brk.push({ cls: (el.className.toString() || el.tagName).slice(0, 40),
                                       t: (el.textContent || '').trim().slice(0, 46), b: hit.slice(0, 4) });
          }
        }
      }
      /* 잘림 — 일부러 줄 수를 자르는 카드(line-clamp)는 빼고 셉니다. */
      if (!(cs.webkitLineClamp && cs.webkitLineClamp !== 'none') &&
          el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === 'hidden' || cs.overflowY === 'clip') &&
          !el.closest('.modal, .sheet, .drawer'))
        clipped.push((el.className.toString() || el.tagName).slice(0, 40));
    });
  });
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 80));
  });
  document.querySelectorAll('a[href]').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const h = (a.getAttribute('href') || '').trim();
    if (!h || h === '#') dead.push((a.textContent || '').trim().slice(0, 24));
  });
  return JSON.stringify({ over: Math.max(0, de.scrollWidth - de.clientWidth), brk, nbrk: brk.length,
                          clipped: clipped.slice(0, 5), nclip: clipped.length,
                          broken: broken.slice(0, 5), dead: dead.slice(0, 5) });
}"""

PHRASE = r"""(ph) => {
  let best = null, bestA = 1e9;
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width < 40 || r.height < 8) return;
    const t = (e.textContent || '');
    if (t.indexOf(ph) < 0) return;
    const a = r.width * r.height;
    if (a < bestA) { bestA = a; best = e; }
  });
  if (!best) return null;
  best.scrollIntoView({ block: 'center' });
  const b = best.getBoundingClientRect();
  return JSON.stringify({ x: b.x, y: b.y, w: b.width, h: b.height, t: (best.textContent || '').slice(0, 40) });
}"""

LEGACY = "() => { const s = document.createElement('style'); s.id = 'legacyBreak';" \
         " s.textContent = 'body{word-break:normal !important;}'; document.head.appendChild(s); return true; }"
UNLEGACY = "() => { const s = document.getElementById('legacyBreak'); if (s) s.remove(); return true; }"
RED_INIT = "try { localStorage.setItem('ob.red', 'true'); localStorage.setItem('bw.welcome.seen', '1'); } catch (e) {}"


def goto(pg, v, heavy=None):
    pg.evaluate("location.hash = '#%s'" % v)
    if heavy is None:
        heavy = v in ('live', 'skymap', 'sites', 'spacearchive')
    pg.wait_for_timeout(1150 if heavy else 550)


def shot_el(pg, phrase, path, vw, vh):
    """그 낱말이 들어 있는 가장 작은 보이는 상자를 화면 안으로 끌어와 찍습니다."""
    info = pg.evaluate(PHRASE, phrase)
    if not info:
        return False
    pg.wait_for_timeout(320)
    info = pg.evaluate(PHRASE, phrase)
    if not info:
        return False
    r = json.loads(info)
    x, y = max(0.0, r['x']), max(0.0, r['y'])
    w, h = min(r['w'], vw - x), min(r['h'], vh - y)
    if w < 30 or h < 10:
        return False
    pg.screenshot(path=str(path), clip={'x': x, 'y': y, 'width': w, 'height': h})
    return True


def main():
    print('=== PARALLAX %s 검사 (%s) ===' % (LABEL, BASE or '로컬'))

    # ---------------------------------------------------------------- A 판·문서
    head = _readme.split('\n\n')[0]
    # v3.156부터는 이 판의 회귀 검사이므로 「v3.155 이상」으로 넓힙니다(제품 계약은 그대로).
    _lv = (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)
    ok('A1 판 번호 v3.155 이상 (%s)' % LABEL, _lv >= (3, 155),
       {'label': LABEL, 'patch': PATCH})
    ok('A2 sw 캐시 2026-12-13.7 이상', SW_VER >= '2026-12-13.7', SW_VER)
    ok('A3 README 에 v3.155 절', '「v3.155」' in _readme, head[:70])
    ok('A4 공지사항(data-notices)에 v3.155', '"v": "3.155"' in _noti,
       [l.strip()[:60] for l in _noti.splitlines() if '3.155' in l][:2])
    body_rule = re.search(r'\nbody \{[^}]*\}', _css, re.S)
    ok('A5 styles.css 본문 기본값에 keep-all · break-word',
       bool(body_rule) and 'word-break: keep-all;' in body_rule.group(0) and 'overflow-wrap: break-word;' in body_rule.group(0),
       (body_rule.group(0)[:120] if body_rule else ''))
    ok('A6 단일 파일판에도 keep-all 실림', 'word-break: keep-all' in _single and 'overflow-wrap: break-word' in _single,
       _single.count('keep-all'))
    ok('A7 index/mobile 정적 판 표기 v3.155 이상', _lv >= (3, 155) and 'PARALLAX v3.' in _mobile, 'mobile.html')
    ok('A8 README 에 실측 수치(고치기 전/뒤)', ('245' in _readme and '0곳' in _readme), '')
    ok('A9 레드라이트 팔레트 그대로 (body.red --text)', 'body.red' in _css and '--text: #ea8567' in _css, '')
    ok('A10 앱 코드에 v3.155 변경 기록', 'v3.155' in _app and 'keep-all' in _app, '')

    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------- B 낱말 끊김 + C 안전성 (같은 20화면 한 번에)
            for (w, h, mob) in DEVICES:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                tot, brk_bad, over, clip, img, link = 0, [], [], [], [], []
                for v in VIEWS:
                    goto(pg, v)
                    m = json.loads(pg.evaluate(PAGE))
                    tot += m['nbrk']
                    if m['nbrk']:
                        brk_bad.append((v, m['nbrk'], m['brk'][:2]))
                    if m['over']:
                        over.append((v, m['over']))
                    if m['nclip']:
                        clip.append((v, m['clipped']))
                    if m['broken']:
                        img.append((v, m['broken']))
                    if m['dead']:
                        link.append((v, m['dead']))

                ok('B1 [%dx%d] 20화면 낱말 중간 끊김 0곳 (고치기 전 %d곳)' % (w, h, BEFORE[w]), tot == 0, brk_bad[:3])
                ok('B2 [%dx%d] 콘솔 오류 0' % (w, h), not errs, errs[:3])
                ok('C1 [%dx%d] 20화면 가로 넘침 0' % (w, h), not over, over)
                ok('C2 [%dx%d] 글자 잘림 0' % (w, h), not clip, clip[:3])
                ok('C3 [%dx%d] 깨진 이미지 0 · 빈 링크 0' % (w, h), not img and not link,
                   {'img': img[:2], 'link': link[:2]})

                # 전후 비교 — 「줍니다·난이도」가 갈리던 자리 (390 하나만)
                if w == 390:
                    for v, sel, nm in (('manual', '바로 찾아 줍니다', 'manual'),
                                       ('glossary', '하늘을 둘러싼 거대한 구', 'glossary'),
                                       ('science', '가장 잘 흡수합니다', 'science'),
                                       ('records', '가장 무거운 후보', 'records')):
                        goto(pg, v)
                        pg.evaluate(LEGACY)
                        pg.wait_for_timeout(220)
                        got_b = shot_el(pg, sel, SHOT / ('before_%s_390_%s.png' % (nm, TAG)), w, h)
                        pg.evaluate(UNLEGACY)
                        pg.wait_for_timeout(220)
                        got_a = shot_el(pg, sel, SHOT / ('after_%s_390_%s.png' % (nm, TAG)), w, h)
                        ok('E0 %s 전후 스크린샷' % nm, got_a, {'before': got_b, 'after': got_a})
                    goto(pg, 'manual', heavy=False)
                    pg.screenshot(path=str(SHOT / ('after_manual_full_390_%s.png' % TAG)))
                ctx.close()

            # ------------------------------------------------------- C4 긴 주소
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            lo = json.loads(pg.evaluate("""() => {
              const d = document.createElement('div');
              d.style.cssText = 'width:200px;font-size:13px';
              d.textContent = 'https://parallax-kr.vercel.app/some/really/long/path/that/cannot/fit/on/one/line/index.html';
              document.querySelector('#today .wrap').appendChild(d);
              const r = d.getBoundingClientRect();
              const out = { w: Math.round(r.width), sw: d.scrollWidth, h: Math.round(r.height),
                            lh: parseFloat(getComputedStyle(d).lineHeight) };
              d.remove();
              return JSON.stringify(out);
            }"""))
            ok('C4 긴 주소는 글자 단위로 넘어감(가로로 삐져나오지 않음)',
               lo['sw'] <= lo['w'] + 2 and lo['h'] > lo['lh'] * 1.5, lo)
            ok('C5 그동안 콘솔 오류 0', not errs, errs[:2])
            ctx.close()

            # ------------------------------------------------------ D 레드라이트
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                                 locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
            ctx.add_init_script(RED_INIT)
            pg = ctx.new_page()
            pg.goto(base + '/mobile.html#manual', wait_until='load')
            try:
                pg.wait_for_load_state('networkidle', timeout=12000)
            except Exception:
                pass
            pg.wait_for_timeout(1500)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            isred = pg.evaluate("document.body.classList.contains('red')")
            ok('D1 레드라이트 모드 켜짐(저장값)', isred, isred)
            red_total, red_bad = 0, []
            for v in ('today', 'manual', 'glossary', 'records', 'learn'):
                goto(pg, v, heavy=False)
                rows = json.loads(pg.evaluate(PAGE))['brk']
                red_total += len(rows)
                if rows:
                    red_bad.append((v, rows[:2]))
            ok('D2 레드라이트에서도 낱말 중간 끊김 0곳', red_total == 0, red_bad[:3])
            tone = pg.evaluate("getComputedStyle(document.body).getPropertyValue('--text').trim()")
            ok('D3 레드라이트 글자색이 붉은 계열 유지', tone == '#ea8567', tone)
            goto(pg, 'manual', heavy=False)
            pg.screenshot(path=str(SHOT / ('red_manual_390_%s.png' % TAG)))
            ctx.close()

            # ------------------------------------------------------------- E 회귀
            for (w, h, mob) in [(360, 800, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                over, clip = [], []
                for v in VIEWS:
                    goto(pg, v)
                    m = json.loads(pg.evaluate(PAGE))
                    if m['over']:
                        over.append((v, m['over']))
                    if m['nclip']:
                        clip.append((v, m['clipped']))
                ok('E1 [%dx%d] 20화면 가로 넘침 0 · 잘림 0' % (w, h), not over and not clip,
                   {'over': over, 'clip': clip[:2]})
                ok('E2 [%dx%d] 그동안 콘솔 오류 0' % (w, h), not errs, errs[:3])
                goto(pg, 'manual', heavy=False)
                pg.screenshot(path=str(SHOT / ('p%d_manual_%s.png' % (w, TAG))))
                goto(pg, 'today', heavy=False)
                pg.screenshot(path=str(SHOT / ('p%d_today_%s.png' % (w, TAG))))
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
