#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.127 — 2026-12-10 20시 야간 대규모 업데이트

  ① 떠다니는 우주 쿠키가 화면 제목(히어로 h1·h2)을 가리던 것 — 제목을 벽으로 세워 미끄러져 비켜 갑니다
  ② 실험실 「별 점상 노출」에 **노출 미리보기** — 같은 식으로 구한 별 번짐을 그림으로 보여 줍니다
  ③ 우주 뉴스 상세 창: 바로 번역/원문 전환 + 「같은 곳의 다른 소식」

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3127.py
  실서버: python3 tools/test_v3127.py https://parallax-kr.vercel.app
"""
import json
import math
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
SHOT = pathlib.Path('/workspace/screenshots/v3127')
SHOT.mkdir(parents=True, exist_ok=True)

TITLE_SAMPLE = """() => {
  const el = document.getElementById('cookieFloat');
  const c = SpaceUI.cookieFloat();
  if (!c.rect) return null;
  const heads = [];
  document.querySelectorAll('h1, .section-head h2').forEach(h => {
    const r = h.getBoundingClientRect();
    const cs = getComputedStyle(h);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.width < 20 || r.height < 8) return;
    if (r.bottom <= 0 || r.top >= innerHeight) return;
    heads.push([r.left, r.top, r.right, r.bottom, (h.textContent || '').trim().slice(0, 16)]);
  });
  const b = c.rect;
  let hit = null, maxArea = 0;
  for (const h of heads) {
    const ix = Math.min(b.right, h[2]) - Math.max(b.left, h[0]);
    const iy = Math.min(b.bottom, h[3]) - Math.max(b.top, h[1]);
    if (ix > 0 && iy > 0) {
      const a = ix * iy;
      if (a > maxArea) { maxArea = a; hit = h[4] + ' ' + Math.round(ix) + 'x' + Math.round(iy); }
    }
  }
  const full = (b.right - b.left) * (b.bottom - b.top) || 1;
  const cover = maxArea / full;
  return { hit: hit, cover: cover, x: c.x, y: c.y, rect: b, heads: heads.length, isText: c.textOver,
           op: el ? +getComputedStyle(el).opacity : 1 };
}"""

LAB_VALUES = """() => {
  const g = id => { const e = document.getElementById(id); return e ? e.value : ''; };
  const t = id => { const e = document.getElementById(id); return e ? e.textContent.trim() : ''; };
  return {
    focal: +g('exFocal'), ap: +g('exAperture'), sensor: g('exSensor'), mp: +g('exMp'), dec: +g('exDec') || 0,
    npfTxt: t('exNpf'), r500Txt: t('exRule500'), pitchTxt: t('exPitch'), scaleTxt: t('exScale'),
    trailTxt: t('exTrail'), secsTxt: t('exSecsOut'), note: t('exPreviewNote'),
    slider: +g('exSecs'), auto: (window.__exAuto == null ? null : window.__exAuto)
  };
}"""


def num(txt):
    m = re.search(r'-?\d+(?:\.\d+)?', txt or '')
    return float(m.group(0)) if m else None


def expected(focal, ap, sensor, mp, dec, secs):
    w, h = [float(x) for x in sensor.split(',')]
    hpix = math.sqrt(mp * 1e6 * (w / h))
    pitch = (w / hpix) * 1000
    crop = 43.27 / math.sqrt(w * w + h * h)
    cosd = max(0.08, math.cos(math.radians(dec)))
    npf = (35 * ap + 30 * pitch) / (focal * cosd)
    rule = 500 / (focal * crop)
    scale = 206265 * (pitch / 1000) / focal
    px_per_sec = (15 * cosd) / scale
    return npf, rule, pitch, scale, px_per_sec


def run(base):
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])

        # ---------------------------------------------------------------- B 쿠키
        for (w, h, path, mob, tag) in [(390, 844, 'mobile.html', True, 'p390'),
                                       (1280, 800, 'desktop.html', False, 'd1280')]:
            for view in ['today', 'news', 'lab']:
                ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("v => { location.hash = '#' + v; }", view)
                pg.wait_for_timeout(1800)
                frames = covered = 0
                path_px = 0
                hidden = 0
                streak = maxstreak = 0
                prev = None
                worst = ''
                for i in range(100):                    # 약 20초
                    pg.wait_for_timeout(200)
                    m = pg.evaluate(TITLE_SAMPLE)
                    frames += 1
                    if not m:
                        continue
                    if m['hit'] and m['cover'] >= 0.25:
                        if m['op'] > 0.35:
                            covered += 1
                            worst = m['hit'] + ' op=' + str(m['op'])
                        hidden += 1
                        streak += 1
                        maxstreak = max(maxstreak, streak)
                    else:
                        streak = 0
                    if prev:
                        path_px += abs(m['x'] - prev[0]) + abs(m['y'] - prev[1])
                    prev = (m['x'], m['y'])
                ok('[%s] %s — 제목 위에서 글자를 가리지 않음(겹친 프레임 %d개 · 0.1초 페이드 중간값 제외)' % (tag, view, hidden),
                   covered == 0, {'covered': covered, 'worst': worst})
                ok('[%s] %s — 제목 띠에 오래 머물지 않음 (가장 긴 6초 이하)' % (tag, view),
                   maxstreak * 0.2 <= 6.0, {'maxStreak': round(maxstreak * 0.2, 1), 'hiddenFrames': hidden})
                ok('[%s] %s — 쿠키는 그대로 떠다님' % (tag, view), path_px >= 150, {'path': path_px})
                if view == 'today':
                    pg.screenshot(path=str(SHOT / ('%s-cookie-%s.png' % (tag, view))))
                ctx.close()

        # 모션 최소화 — 제자리에 있고, 제목 위에 있으면 그때도 거의 투명해야 합니다.
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                             locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA,
                             service_workers='block', reduced_motion='reduce')
        ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
        pg = ctx.new_page()
        pg.goto(base + '/mobile.html#today', wait_until='load')
        pg.wait_for_timeout(2200)
        pg.evaluate("() => { const s = document.getElementById('bwSplash'); if (s) s.remove(); }")
        a = pg.evaluate(TITLE_SAMPLE)
        pg.wait_for_timeout(1600)
        b2 = pg.evaluate(TITLE_SAMPLE)
        ok('B4 모션 최소화 — 쿠키가 제자리에 머물고 제목을 가리지 않음',
           bool(a and b2) and abs(a['x'] - b2['x']) + abs(a['y'] - b2['y']) <= 3
           and (a['hit'] is None or a['cover'] < 0.25 or a['op'] <= 0.35)
           and (b2['hit'] is None or b2['cover'] < 0.25 or b2['op'] <= 0.35),
           {'a': a['hit'] if a else None, 'b': b2['hit'] if b2 else None,
            'op': [a['op'] if a else None, b2['op'] if b2 else None]})

        # 예전 동작 유지 — 버튼 위로 옮기면 흐려지고 클릭은 아래 버튼이 받습니다.
        pos = pg.evaluate("""() => { const btn = document.getElementById('btnNow'); if (!btn) return null;
            const r = btn.getBoundingClientRect(); return { x: Math.round(r.left + r.width / 2 - 20), y: Math.round(r.top + r.height / 2 - 20) }; }""")
        if pos:
            pg.evaluate("(p) => SpaceUI.moveCookieFloat(p.x, p.y)", pos)
            pg.wait_for_timeout(450)
            f = pg.evaluate("() => ({ over: document.getElementById('cookieFloat').classList.contains('is-over'), op: +getComputedStyle(document.getElementById('cookieFloat')).opacity, pe: getComputedStyle(document.querySelector('.cookie-float-btn')).pointerEvents })")
            ok('B5 버튼 위에서는 예전처럼 흐려지고 누르기는 아래 버튼이 받음',
               f['over'] and f['op'] < 0.6 and f['pe'] == 'none', f)
        else:
            ok('B5 버튼 위 흐림 (버튼 없음 — 건너뜀)', True, '')
        ctx.close()

        # ------------------------------------------------------- C 노출 미리보기
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
        pg.wait_for_timeout(1800)
        ok('C0 실험실 화면 콘솔 오류 0', len(errs) == 0, errs[:2])
        v = pg.evaluate(LAB_VALUES)
        npf, rule, pitch, scale, pps = expected(v['focal'], v['ap'], v['sensor'], v['mp'], v['dec'], v['slider'])
        ok('C1 NPF 권장값이 공식과 일치', abs(num(v['npfTxt']) - npf) <= 0.15,
           {'app': v['npfTxt'], 'calc': round(npf, 2)})
        ok('C1b 500 법칙이 공식과 일치', abs(num(v['r500Txt']) - rule) <= 0.15,
           {'app': v['r500Txt'], 'calc': round(rule, 2)})
        ok('C1c 픽셀 피치·화소각 표시 일치',
           abs(num(v['pitchTxt']) - pitch) <= 0.02 and abs(num(v['scaleTxt']) - scale) <= 0.3,
           {'pitch': v['pitchTxt'], 'scale': v['scaleTxt']})

        # 슬라이더로 노출을 바꾸면 미리보기 숫자가 따라옵니다.
        cases = []
        for secs in (2, 7, 30):
            pg.evaluate("(s) => { const el = document.getElementById('exSecs'); el.value = String(s); el.dispatchEvent(new Event('input', {bubbles: true})); }", secs)
            pg.wait_for_timeout(250)
            v2 = pg.evaluate(LAB_VALUES)
            got = num(v2['note'])
            want = secs * pps
            cases.append({'secs': secs, 'note': got, 'want': round(want, 1), 'txt': v2['note'][:56]})
        ok('C2 노출을 바꾸면 「늘어난 화소」가 식과 함께 움직임',
           all(abs(c['note'] - c['want']) <= 0.25 for c in cases), cases)
        pg.evaluate("() => { const el = document.getElementById('exSecs'); el.value = '2'; el.dispatchEvent(new Event('input', {bubbles: true})); }")
        pg.wait_for_timeout(200)
        dot = pg.evaluate("() => document.getElementById('exPreviewNote').textContent")
        pg.evaluate("() => { const el = document.getElementById('exSecs'); el.value = '30'; el.dispatchEvent(new Event('input', {bubbles: true})); }")
        pg.wait_for_timeout(200)
        streak = pg.evaluate("() => document.getElementById('exPreviewNote').textContent")
        ok('C3 2초는 「점」, 30초는 「줄기」로 판정', '점으로 찍혀요' in dot and '줄기가 보여요' in streak,
           {'dot': dot[:40], 'streak': streak[:40]})

        # 캔버스가 실제로 그려졌는지 — 밝은 점(별) 수를 셉니다.
        painted = pg.evaluate("""() => {
          const cv = document.getElementById('exPreview');
          if (!cv) return null;
          const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
          let bright = 0, redish = 0, blueish = 0;
          for (let i = 0; i < d.length; i += 4) {
            const r = d[i], g = d[i+1], b = d[i+2];
            if (r + g + b > 210) { bright++; if (r > g + 25 && r > b + 10) redish++; if (b > r + 25) blueish++; }
          }
          return { bright: bright, redish: redish, blueish: blueish, w: cv.width, h: cv.height };
        }""")
        ok('C4 미리보기 캔버스에 별이 그려짐', bool(painted) and painted['bright'] > 400, painted)

        # 빠른 선택 칩
        pg.evaluate("() => document.querySelector('[data-exsec=\"x2\"]').click()")
        pg.wait_for_timeout(250)
        x2 = pg.evaluate(LAB_VALUES)
        pg.evaluate("() => document.querySelector('[data-exsec=\"npf\"]').click()")
        pg.wait_for_timeout(250)
        npfv = pg.evaluate(LAB_VALUES)
        ok('C5 「2배」는 NPF의 두 배, 「NPF」는 권장값으로 (0.5초 단위)',
           abs(x2['slider'] - round(min(60, npf) * 2 * 2) / 2) <= 0.51
           and abs(npfv['slider'] - round(min(60, npf) * 2) / 2) <= 0.51,
           {'x2': x2['slider'], 'npf': npfv['slider'], 'wantX2': round(min(60, npf) * 2, 2), 'wantNpf': round(npf, 2)})

        # 카메라 값을 바꾸면 (자동 상태에서) 권장 노출을 따라갑니다.
        pg.reload(wait_until='load')
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const el = document.getElementById('exFocal'); el.value = '200'; el.dispatchEvent(new Event('input', {bubbles: true})); }")
        pg.wait_for_timeout(350)
        v200 = pg.evaluate(LAB_VALUES)
        npf200 = expected(200, v200['ap'], v200['sensor'], v200['mp'], v200['dec'], 1)[0]
        ok('C6 렌즈를 200mm로 바꾸면 미리보기 노출도 권장값(0.8초대)으로 따라감',
           abs(v200['slider'] - round(min(60, npf200) * 2) / 2) <= 0.51 and v200['slider'] < 3,
           {'slider': v200['slider'], 'npf': round(npf200, 2)})

        # 레드라이트 모드 — 캔버스가 붉게 그려집니다.
        pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b && !document.body.classList.contains('red')) b.click(); }")
        pg.wait_for_timeout(400)
        red = pg.evaluate("""() => {
          const cv = document.getElementById('exPreview');
          const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
          let r = 0, g = 0, b = 0, n = 0;
          for (let i = 0; i < d.length; i += 4) { if (d[i] + d[i+1] + d[i+2] > 150) { r += d[i]; g += d[i+1]; b += d[i+2]; n++; } }
          return n ? { r: Math.round(r/n), g: Math.round(g/n), b: Math.round(b/n), n: n } : null;
        }""")
        ok('C7 레드라이트 모드에서는 붉은 빛으로 그려짐', bool(red) and red['r'] > red['g'] + 20, red)
        pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b && document.body.classList.contains('red')) b.click(); }")
        ctx.close()

        # 360·768·1280 폭에서 넘침·오류 없이 그려지는지
        for (w, h, path, mob, tag) in [(360, 800, 'mobile.html', True, 'p360'),
                                       (768, 1024, 'mobile.html', True, 't768'),
                                       (1280, 800, 'desktop.html', False, 'd1280')]:
            ctx, pg, errs = T.open_page(br, base, path, '#lab', viewport=(w, h), mobile=mob)
            pg.wait_for_timeout(1800)
            m = pg.evaluate("""() => {
              const de = document.documentElement;
              const cv = document.getElementById('exPreview');
              const box = cv ? cv.getBoundingClientRect() : null;
              const card = cv ? cv.closest('.ex-preview').getBoundingClientRect() : null;
              return { ov: de.scrollWidth - de.clientWidth, cw: cv ? Math.round(box.width) : 0,
                       inside: box && card ? (box.left >= card.left - 1 && box.right <= card.right + 1) : null,
                       bright: (() => { const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
                         let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] + d[i+1] + d[i+2] > 210) n++; return n; })() };
            }""")
            ok('[%s] 실험실 노출 미리보기 — 가로 넘침 0 · 카드 안에 들어감 · 그려짐' % tag,
               m['ov'] == 0 and m['inside'] and m['bright'] > 400 and not errs,
               {'ov': m['ov'], 'w': m['cw'], 'bright': m['bright'], 'errs': errs[:2]})
            pg.screenshot(path=str(SHOT / ('%s-lab-preview.png' % tag)))
            ctx.close()

        # ------------------------------------------------------------- D 뉴스
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
        try:
            pg.wait_for_selector('.news-card', timeout=20000)
            loaded = True
        except Exception:
            loaded = False
        pg.wait_for_timeout(600)
        status = pg.evaluate("() => { const s = document.getElementById('newsStatus'); return s ? s.innerText : ''; }")
        if loaded:
            pg.evaluate("() => document.querySelector('.news-card').click()")
            pg.wait_for_timeout(900)
            d = pg.evaluate("""() => {
              const m = document.getElementById('newsModal');
              const tr = m.querySelector('[data-news-dtr]');
              const rel = [...m.querySelectorAll('[data-news-rel]')];
             return { open: !m.hidden, tr: tr ? tr.textContent.trim() : null,
                       rel: rel.length, relFirst: rel.length ? rel[0].innerText.split('\\n')[0].slice(0, 40) : '',
                       ov: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                       bodyOv: (() => { const b = m.querySelector('.modal-body'); return b ? b.scrollWidth - b.clientWidth : 0; })() };
            }""")
            english = pg.evaluate("() => { const t = document.querySelector('.nc-title'); return t ? !/[가-힣]/.test(t.textContent) : false; }")
            ok('D1 뉴스 상세 창이 열림 (390px · 넘침 0)', d['open'] and d['ov'] == 0 and d['bodyOv'] == 0, d)
            ok('D2 상세 창에서 바로 번역/원문 버튼', bool(d['tr']) if english else d['tr'] is None,
               {'btn': d['tr'], 'english': english})
            ok('D3 「같은 곳의 다른 소식」이 함께 뜸', (d['rel'] >= 1) if english else True,
               {'n': d['rel'], 'first': d['relFirst'], 'status': status[:60]})
            if d['rel'] >= 1:
                before = pg.evaluate("() => document.getElementById('newsModalTitle').textContent")
                pg.evaluate("() => document.querySelector('[data-news-rel]').click()")
                pg.wait_for_timeout(700)
                after = pg.evaluate("() => document.getElementById('newsModalTitle').textContent")
                ok('D4 다른 소식을 누르면 그 기사로 바뀜', before != after, {'before': before[:34], 'after': after[:34]})
            # 번역 버튼은 번역 API 를 가로채 기계 번역을 흉내 내 확인합니다(외부 호출 없음).
            if d['tr'] and '번역' in d['tr']:
                pg.route('**/translate.googleapis.com/**', lambda route: route.fulfill(
                    status=200, content_type='application/json',
                    body=json.dumps([[["테스트 번역된 제목입니다", "en", None, None, 10]], None, "en"])))
                pg.evaluate("() => document.querySelector('[data-news-dtr]').click()")
                pg.wait_for_timeout(1500)
                trd = pg.evaluate("() => ({ title: document.getElementById('newsModalTitle').textContent, btn: (document.querySelector('[data-news-dtr]') || {}).textContent })")
                ok('D5 상세 창에서 번역하면 제목이 한국어로 바뀌고 원문 보기 버튼이 생김',
                   '테스트 번역' in trd['title'] and trd['btn'] and '원문' in trd['btn'], trd)
                pg.evaluate("() => { const b = document.querySelector('[data-news-close]'); if (b) b.click(); }")
                pg.unroute('**/translate.googleapis.com/**')
            pg.screenshot(path=str(SHOT / 'p390-news-detail.png'))
        else:
            ok('D 뉴스 목록을 받지 못해 상세 검사 건너뜀(대체 소식 표시)', '대체' in status or '확인된' in status,
               {'status': status[:80]})
        ok('D6 뉴스 화면 콘솔 오류 0', len(errs) == 0, errs[:2])
        ctx.close()

        br.close()


def files():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    mob = (ROOT / 'mobile.html').read_text(encoding='utf-8')
    sgl = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    rd = (ROOT / 'README.md').read_text(encoding='utf-8')
    ui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    ok('A1 app.js 판 상수 (39 · 37 이상 → v3.127 이상)',
       "const APP_RELEASE = '39'" in app and int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0) >= 37,
       re.search(r"const APP_PATCH = '(\d*)'", app).group(1))
    ok('A2 sw.js 캐시 2026-12-10.7 이상',
       (lambda m: m is not None and ((int(m.group(1)) == 12 and int(m.group(2)) >= 10 and int(m.group(3)) >= 7)
                                     or (int(m.group(1)) == 12 and int(m.group(2)) > 10)))(
           re.search(r"var VERSION = '\d{4}-(\d{2})-(\d{2})\.(\d+)'", sw)),
       re.findall(r"var VERSION = '[^']+'", sw))
    ok('A3 index.html 정적 표기 v3.127 이상',
       re.search(r'PARALLAX v3\.(?:12[7-9]|[3-9]\d+)', html) is not None, '')
    ok('A4 단일 파일판에도 미리보기·새 코드', 'id="exPreview"' in sgl and 'paintExPreview' in sgl, '')
    ok('A5 mobile/desktop 판 재생성', 'id="exPreview"' in mob and 'data-exsec="npf"' in mob, '')
    ok('A6 README 에 v3.127 절', 'v3.127' in rd, '')
    ok('A7 쿠키 — 화면 머리 제목(h1 · .section-head h2) 위에서는 거의 투명',
       "CF_TEXT_SEL = 'h1, .section-head h2'" in ui and 'is-title' in ui and 'cfCheckText' in ui, '')
    ok('A8 뉴스 상세 — 번역 버튼·같은 곳의 다른 소식', 'detailTransBtn' in news and 'relatedHtml' in news, '')


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        if not base.startswith('http'):
            base = 'file://' + str(ROOT)
        files()
        run(base)
    finally:
        if srv:
            srv.shutdown()
    bad = [r for r in T.RES if not r['ok']]
    print('\n==== %d 검사 중 실패 %d ====' % (len(T.RES), len(bad)))
    for r in bad:
        print('  ✗', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:200])


if __name__ == '__main__':
    main()
