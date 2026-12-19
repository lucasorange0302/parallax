#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.184 → v3.185 — 「같은 말은 한 번만, 숫자에는 이름을」

  03시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는
  **목록에서 읽는 숫자와 이름**을 손봤습니다.

    ① 명소 34줄·카드 34장의 거리 — 「219km」처럼 이름 없이 놓여 있던 숫자 68곳에
       「거리」 꼬리표 (같은 줄의 「해발 500m」와 같은 문법)
    ② 두 목록 머리글에 숫자의 이름 — 「… 높은 순」 → 「… 관측 지수 높은 순」
       (줄마다 보이는 44·17 이 무엇인지 머리글에서 바로 읽힙니다)
    ③ 시·도 17줄 중 8줄이 같은 말을 두 번 — 「세종 세종」 → 「세종」
    ④ 관측 준비 체크리스트의 묶음 제목 h4 → h3 (h2 다음에 h4 로 건너뛰던 머리글 단계)
    · 높이·폭·색·정렬은 그대로 (명소 줄 55px · 시·도 줄 38px · 넘침 0)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3185.py
  실서버: python3 tools/test_v3185.py https://parallax-kr.vercel.app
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
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

JS_ROWS = r"""() => {
  const site = [...document.querySelectorAll('#krMapList .krl-item.is-site')];
  const reg = [...document.querySelectorAll('#krMapList .krl-item:not(.is-site)')];
  const facts = site.map(r => (r.querySelector('.krl-facts') || {}).innerText || '');
  const dup = reg.filter(r => { const n = r.querySelector('.krl-name'); if (!n) return false;
    const p = (n.innerText || '').trim().split(/\s+/); return p.length > 1 && p[0] === p[1]; }).length;
  const hs = s => { const o = {}; s.forEach(r => { const k = Math.round(r.getBoundingClientRect().height); o[k] = (o[k] || 0) + 1; }); return o; };
  const heads = [...document.querySelectorAll('#krMapList .krl-head')].map(e => e.innerText.replace(/\s+/g, ' ').trim());
  return JSON.stringify({nSite: site.length, nReg: reg.length,
    labeled: facts.filter(f => /거리 \d+km/.test(f)).length,
    bare: facts.filter(f => /\d+km\s*$/.test(f) && !/거리 \d+km/.test(f)).length,
    dupReg: dup, hSite: hs(site), hReg: hs(reg), heads,
    de: document.documentElement.scrollWidth - document.documentElement.clientWidth});
}"""

JS_CARDS = r"""() => {
  const cards = [...document.querySelectorAll('#siteGrid .site-card')];
  const d = cards.map(c => (c.querySelector('.site-dist') || {}).innerText || '');
  return JSON.stringify({n: cards.length,
    labeled: d.filter(x => /^거리 \d+km$/.test(x.trim())).length,
    bare: d.filter(x => /^\d+km$/.test(x.trim())).length});
}"""


# ------------------------------------------------------------------ A 판·소스
def part_a():
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.185 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 185), label)
    T.ok('A2 sw.js 캐시 2026-12-18.2 이상',
         bool(re.search(r"var VERSION = '(2026-12-18\.\d+|2026-12-(1[89]|[2-9]\d)\.\d|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 명소·시·도 머리글에 「관측 지수」', km.count('관측 지수 높은 순') == 2, km.count('관측 지수 높은 순'))
    T.ok('A4 명소 줄 거리에 「거리」 꼬리표', "facts.push('거리 ' + Math.round(distKm(here, r.s)) + 'km')" in km, '')
    T.ok('A5 명소 카드 거리에 「거리」 꼬리표', '>거리 \' + nf(dk, 0) + \'km</span>' in app, '')
    T.ok('A6 시·도 이름이 같으면 한 번만', "x.r.city !== x.r.name ? ' <em>'" in km, '')
    T.ok('A7 체크리스트 묶음 제목 h3', "'<div class=\"check-group\"><h3>'" in app and '.check-group h4, .check-group h3' in css, '')
    T.ok('A8 단일 파일판에도 같은 세 곳',
         '거리 ' in single and '관측 지수 높은 순' in single and 'check-group\"><h3>' in single, '')
    # v3.186 — 맨 위 회차가 새 판으로 바뀌어, 「그 판의 기록이 문서·공지에 남아 있는지」로 고정 해제
    T.ok('A9 README 에 v3.185 회차 기록이 남아 있음',
         '## 2026-12-18 03시 야간 대규모 업데이트 (44.37)' in readme and '「v3.185」' in readme[readme.find('## 2026-12-18 03시'):][:2000],
         readme[:60])
    T.ok('A10 공지에 3.185 회차가 남아 있음', '"v": "3.185"' in notices, '')
    n = re.search(r'생성 2026-12-20 · (\d+)개', notices)
    T.ok('A11 공지 개수 157개 이상', bool(n) and int(n.group(1)) >= 157, n.group(1) if n else None)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A12 %s 표기 v3.185' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.185|3\.18[6-9]|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 실측
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1600)
    d = json.loads(pg.evaluate(JS_ROWS))
    T.ok('B1 시·도 17줄 머리글에 「관측 지수 높은 순」',
         any('시·도 17' in h and '관측 지수 높은 순' in h for h in d['heads']), d['heads'][:2])
    T.ok('B2 시·도 줄 이름 중복 없음', d['dupReg'] == 0, d['dupReg'])
    T.ok('B3 시·도 17줄 높이 그대로 38px', d['hReg'] == {'38': 17}, d['hReg'])
    # 명소 layer
    pg.evaluate("() => { const b = document.querySelector('#krMapLayers [data-kr-layer=\"site\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(1400)
    d = json.loads(pg.evaluate(JS_ROWS))
    T.ok('B4 명소 34줄 머리글에 「관측 지수 높은 순」',
         any('관측 명소 34곳' in h and '관측 지수 높은 순' in h for h in d['heads']), d['heads'][:2])
    T.ok('B5 명소 34줄 모두 「거리 nnkm」', d['nSite'] == 34 and d['labeled'] == 34 and d['bare'] == 0, d)
    T.ok('B6 명소 줄 높이 그대로 55px', d['hSite'] == {'55': 34}, d['hSite'])
    c = json.loads(pg.evaluate(JS_CARDS))
    T.ok('B7 명소 카드 34장 모두 「거리 nnkm」', c['n'] == 34 and c['labeled'] == 34 and c['bare'] == 0, c)
    T.ok('B8 390 콘솔 오류 0', not errs, errs[:2])
    # 체크리스트 머리글 단계
    pg.evaluate("() => { location.hash = '#plan'; }")
    pg.wait_for_timeout(1500)
    tags = pg.evaluate("() => [...document.querySelectorAll('#plan .check-group')].map(g => g.firstElementChild ? g.firstElementChild.tagName : '?')")
    T.ok('B9 체크리스트 묶음 제목이 H3', bool(tags) and all(t == 'H3' for t in tags), tags[:5])
    jump = pg.evaluate("""() => {
      const hs = [...document.querySelectorAll('#plan h1,#plan h2,#plan h3,#plan h4,#plan h5')]
        .filter(h => h.getBoundingClientRect().height > 4).map(h => +h.tagName[1]);
      const bad = []; let prev = 0;
      hs.forEach(l => { if (prev && l > prev + 1) bad.push(prev + '->' + l); prev = l; });
      return bad;
    }""")
    T.ok('B10 머리글 단계 건너뛰기 없음', not jump, jump[:3])
    ctx.close()


# ------------------------------------------------------------------ C 폭별
def part_c(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        r1 = json.loads(pg.evaluate(JS_ROWS))
        pg.evaluate("() => { const b = document.querySelector('#krMapLayers [data-kr-layer=\"site\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(1300)
        r2 = json.loads(pg.evaluate(JS_ROWS))
        c = json.loads(pg.evaluate(JS_CARDS))
        T.ok('C%d 가로 넘침 0 (명소 지도·목록·카드)' % w, r1['de'] == 0 and r2['de'] == 0, (r1['de'], r2['de']))
        T.ok('C%d 명소 34줄 꼬리표 · 시·도 중복 0' % w,
             r2['nSite'] == 34 and r2['labeled'] == 34 and r2['dupReg'] == 0, (r2['nSite'], r2['labeled'], r2['dupReg']))
        T.ok('C%d 카드 34장 꼬리표' % w, c['n'] == 34 and c['labeled'] == 34, c)
        T.ok('C%d 콘솔 오류 0' % w, not errs, errs[:2])
        ctx.close()


# ------------------------------------------------------------------ D 전수
def part_d(br):
    problems = []
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400)
            d = json.loads(pg.evaluate("""() => {
              const de = document.documentElement;
              const broken = [];
              document.querySelectorAll('img').forEach(im => {
                const r = im.getBoundingClientRect();
                if (r.width < 2 || r.height < 2) return;
                if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 60));
              });
              return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), broken});
            }"""))
            if d['over'] > 0 or d['broken']:
                problems.append((w, st, d['over'], d['broken'][:1]))
        if errs:
            problems.append((w, 'console', 0, errs[:1]))
        ctx.close()
    T.ok('D1 20화면 × 5기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not problems, problems[:4])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    globals()['BASE'] = base
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br)
            part_c(br)
            part_d(br)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n=== %d/%d 통과%s' % (good, len(T.RES), ' (실서버 %s)' % BASE if REMOTE else ''))
    for r in T.RES:
        if not r['ok']:
            print(' FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:400])
    return 0 if good == len(T.RES) else 1


if __name__ == '__main__':
    sys.exit(main())
