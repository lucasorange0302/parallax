#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.188 → v3.189 — 「종이에 인쇄해도 그대로 읽히는 화면」

  10시 회차. 수정 전 v3.188 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30) 남현님 요청 ①(디자인·UI 마감)을 **앱이 이미 가진 「플랜 인쇄 · PDF」**
  에서 찾았습니다.

    ① 인쇄 — 흰 바탕·검은 글자. v3.188 인쇄 쪽에서 밝은 글자 901곳·고정 탭바 10/10
    ② 레드라이트에 남은 민트 두 곳(보이는 시간 띠 24 · 라이브 조준 십자선 2) → 붉은 계열
    ③ 글자 크기 최대(21px)에서 명소 카드 「추천 시기」 잘림 34 → 0, 360px 카드 밖으로 34px → 0
    ④ 「오늘 밤」 카드 눈금이 그날 카드에 없는 값(「남서 59°」)을 예로 들던 것 → 실제 값
    · 값·계산·배치·문구 나머지는 그대로

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3189.py
  실서버: python3 tools/test_v3189.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
PRINT_STATES = ['today', 'calendar', 'sites', 'plan', 'records', 'news', 'learn', 'catalog', 'manual', 'mysky']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.194', "const APP_PATCH = '104'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-18.11', "var VERSION = '2026-12-18.11'" in sw)
    # 인쇄 — 색 뒤집기·쪽 바탕(색 구성표)·쪽 나눔·화면 전용 숨김
    ok('A3 인쇄에서 색 구성표를 밝게', 'color-scheme: light !important' in css)
    ok('A4 인쇄에서 글자 검정(그라디언트 글자 포함)',
       '-webkit-text-fill-color: #111 !important' in css and 'color: #111 !important' in css)
    ok('A5 인쇄에서 고정 탭바·머리글을 뺌', '.tabbar, .cookie-float' in css and '.site-header, .tabbar' in css)
    ok('A6 인쇄에서 쪽 경계 지킴', 'break-after: avoid' in css and 'orphans: 3' in css)
    ok('A7 인쇄에서 달력 칸을 연한 색으로', '.skc-day.t4 { --skc-bg: #dff3ea !important' in css)
    ok('A8 인쇄에서 밤 타임라인을 연한 회색으로', '.seg-dark { background: #c0c8d6 !important; }' in css)
    ok('A9 단일 파일판에도 같은 인쇄 규칙', 'color-scheme: light !important' in single and 'break-after: avoid' in single)
    # 레드라이트 잔여 민트 두 곳
    ok('A10 레드라이트 — 보이는 시간 띠 끝을 따뜻하게',
       'body.red .vb-fill { background: linear-gradient(90deg, #ffd479 0%, #ff9f6a 100%); }' in css)
    ok('A11 레드라이트 — 라이브 조준 십자선을 따뜻하게',
       'body.red .live-cross-h, body.red .live-cross-v { background: rgba(255, 170, 120, .6); }' in css)
    # 글자 크기 — 명소 카드
    ok('A12 명소 이름 칸이 글자 크기를 따라감', 'grid-template-columns: 3.9rem 1fr' in css)
    ok('A13 명소 칸이 화면 폭보다 커지지 않음',
       'minmax(min(300px, 100%), 1fr)' in css and '.site-grid > .site-card { min-width: 0; }' in css)
    # 눈금이 그날 값을 인용
    ok('A14 「오늘 밤」 눈금이 카드의 실제 값을 인용',
       'const dirSample = recs.map' in app and "'」는 방위·고도'" in app)
    ok('A15 시간대별 발치 — 예시임을 밝힘', '「북동 84°」처럼 적힌 값은 방위·고도' in idx)


# ---------------------------------------------------------------- B. 인쇄 실측(390)
PRINT_JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const shown = e => { const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  let lightText = 0, darkBox = 0, samples = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (!shown(e)) return;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    const bg = parse(cs.backgroundColor);
    if (bg && bg[3] > 0.5 && lum(bg) < 0.25 && r.width * r.height > 1500) darkBox++;
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t || !/[0-9A-Za-z가-힣]/.test(t)) return;
    const c = parse(cs.color);
    if (c && lum(c) > 0.45 && !(bg && bg[3] > 0.5 && lum(bg) > 0.6)) {
      lightText++; if (samples.length < 4) samples.push({c: (e.className || e.tagName).toString().slice(0, 22), t: t.slice(0, 18)});
    }
  }));
  const tb = document.querySelector('.tabbar');
  return JSON.stringify({lightText, darkBox, samples, tabbar: !!(tb && shown(tb)),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def part_print(br, base):
    tpl, dpl = 0, 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(400)
    bad = []
    for st in PRINT_STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900)
        d = json.loads(pg.evaluate(PRINT_JS))
        tpl += d['lightText']
        dpl += d['darkBox']
        if d['lightText'] or d['tabbar'] or d['over']:
            bad.append({'st': st, 'd': d})
    ok('B1 인쇄 10화면 흰 바탕에 밝은 글자 0', tpl == 0, tpl)
    ok('B2 인쇄에 고정 탭바가 찍히지 않음', not bad, bad[:2])
    ok('B3 인쇄에서 어두운 덩어리 0', dpl == 0, dpl)

    pg.evaluate("(s) => { location.hash = '#' + s; }", 'today')
    pg.wait_for_timeout(900)
    out = ROOT / 'tools' / 'out'
    out.mkdir(parents=True, exist_ok=True)
    pdf = out / 'test_v3189_print.pdf'
    pg.pdf(path=str(pdf), format='A4', print_background=True)
    pages = len(re.findall(rb'/Type\s*/Page[^s]', pdf.read_bytes()))
    ok('B4 「오늘 밤」 인쇄 쪽 수 7 이하(v3.188 6쪽)', pages <= 7, pages)

    # 인쇄에서 빠지면 안 되는 것 — 요약 카드 값·달력 칸·D-Day 카드
    txt = pg.evaluate("() => (document.querySelector('section[data-view=\\'today\\']').innerText || '').replace(/\\s+/g,' ')")
    ok('B5 인쇄에 「오늘 밤」 값이 남아 있음',
       ('어두운 시간' in txt) and re.search(r'\d{2}:\d{2}[–-]\d{2}:\d{2}', txt) is not None, txt[:70])
    ok('B6 인쇄 콘솔 오류 0', errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트 잔여 빛
RED_JS = r"""() => {
  const cols = s => (s || '').match(/rgba?\([\d.]+,\s*[\d.]+,\s*[\d.]+(?:,\s*[\d.]+)?\)/g) || [];
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const bad = c => { if (!c) return null;
    const mx = Math.max(c.r, c.g, c.b), mn = Math.min(c.r, c.g, c.b);
    if (mx < 40) return null;
    if ((mx - mn) / mx < 0.32) return null;
    if (c.b > c.r + 14) return 'blue';
    if (c.g > c.r + 14 && c.g >= c.b) return 'green';
    return null; };
  /* filter(hue-rotate·sepia)로 칠하는 칸은 계산값이 아니라 그림이 붉습니다 — 셈에서 뺍니다 */
  const FILTERED = ['tw-bar', 'bortle-swatch'];
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (!e.getClientRects().length) return;
    const tag = e.tagName.toUpperCase();
    if (tag === 'IMG' || tag === 'CANVAS' || tag === 'VIDEO') return;
    const cls = (e.className || tag).toString();
    if (FILTERED.some(k => cls.indexOf(k) >= 0)) return;
    const cs = getComputedStyle(e);
    const push = (k, v) => { const kind = bad(parse(v)); if (kind) out.push({k, kind, v, c: cls.slice(0, 30)}); };
    push('color', cs.color);
    if (parse(cs.backgroundColor) && parse(cs.backgroundColor).a >= 0.12) push('bg', cs.backgroundColor);
    push('bd', cs.borderTopColor);
    push('bdL', cs.borderLeftColor);
    cols(cs.backgroundImage).forEach(v => push('bgimg', v));
  }));
  return JSON.stringify(out.slice(0, 60));
}"""


def part_red(br, base):
    left = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob,
                                    init_extra="try{localStorage.setItem('ob.red','true');}catch(e){}")
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650)
            for r in json.loads(pg.evaluate(RED_JS)):
                left.append({'w': w, 'st': st, **r})
        errs.clear()
        ctx.close()
    ok('C1 레드라이트에 남은 푸른·초록 빛 0(20화면 × 2기기)', not left, left[:3])


# ---------------------------------------------------------------- D. 글자 크기 최대(21px)
FS_JS = r"""() => {
  const b = [...document.querySelectorAll('.site-facts b')].find(x => x.innerText.indexOf('추천 시기') >= 0);
  const card = document.querySelector('.site-card');
  return JSON.stringify({
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    fs: getComputedStyle(document.documentElement).fontSize,
    card: card ? Math.round(card.getBoundingClientRect().width) : 0,
    vw: document.documentElement.clientWidth,
    clip: b ? Math.max(0, b.scrollWidth - b.clientWidth) : -1,
    label: b ? b.innerText.trim() : ''});
}"""


def part_fs(br, base):
    rows = []
    for w, h in [(360, 800), (390, 844)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, h), mobile=True,
                                    init_extra="try{localStorage.setItem('ob.fs','21');}catch(e){}")
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.evaluate("location.hash='#sites'")
        pg.wait_for_timeout(2400)
        d = json.loads(pg.evaluate(FS_JS))
        rows.append({'w': w, **d})
        ok('D %d 글자 21px — 「추천 시기」 잘림 0' % w, d['clip'] == 0 and d['label'] == '추천 시기', d)
        ok('D %d 글자 21px — 명소 카드가 화면 안' % w, d['card'] <= d['vw'] and d['over'] == 0, d)
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- E. 눈금이 그날 값을 인용
def part_legend(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate("""() => {
      const note = (document.querySelector('.top3-note') || {}).innerText || '';
      const whys = [...document.querySelectorAll('.top3-why')].map(e => e.innerText.trim());
      return JSON.stringify({note, whys});
    }"""))
    m = re.match(r'「([^」]+)」는 방위·고도', d['note'])
    ok('E1 「오늘 밤」 눈금이 카드의 첫 값을 인용', m is not None and m.group(1) in d['whys'],
       {'note': d['note'][:60], 'quoted': m.group(1) if m else None, 'whys': d['whys']})
    ok('E2 눈금 나머지 조각 그대로',
       '막대는 그 천체가 고도 20° 이상으로 보이는 시간' in d['note'] and '흰 줄은 지금' in d['note'], d['note'][-60:])
    ok('E3 오늘 밤 넘침 0', json.loads(pg.evaluate("JSON.stringify(Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth))")) == 0)
    ok('E4 콘솔 오류 0', errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- F. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, **d})
        ok('F %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- G. 요약
def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_print(br, base)
            part_red(br, base)
            part_fs(br, base)
            part_legend(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
