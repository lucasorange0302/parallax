#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.197 → v3.198 — 「낯선 낱말·빠진 단위는 한 꼴로, 카드 제목 줄은 고르게」

  06시 회차(실행 06:05~). 수정 전 v3.197 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를
  실측에서 찾았습니다.

    ① 🗓 달력 최고점 안내의 「맑은 삭밤」 → 「달 없는 맑은 밤」 (삭밤 1 → 0).
    ② 🏕 관측 명소 지수 칩 「관측 12 · 어려움」 → 「관측 12점 · 어려움」 (34장 · 점 0 → 34).
    ③ ☁️ 관측 명소 구름 요약 — 「맑음(25%↓)」 → 「맑음(25% 이하)」 · 「관측 좋은 곳」 → 「관측 좋음」
       (오늘 밤 범례·지도 발치와 한 꼴) · 툴팁 「0~100 점」 → 「0~100점」.
    ④ 🧮 촬영 · 광학 계산기 단위 붙임 — 「4.2 px」→「4.2px」 · 「2.40 µm」→「2.40µm」
       (화면의 다른 단위 15px · 0.73px · 20.6″ · 7.1초 와 한 꼴).
    ⑤ 🔭 학습관 JWST 문장 「−237 °C」 → 「−237°C」 (마지막으로 남은 띄운 °C · 그림은 이미 −237°C).
    ⑥ 📐 카드 제목 외톨이 줄 — 게시판 글 제목(.bd-ttl) · 관측 원리 펼침 줄(.principle summary) ·
       초보자 가이드 「원리 자세히 보기」(.explain summary) 에 text-wrap: balance.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3198.py
  실서버: python3 tools/test_v3198.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys
from datetime import datetime, timedelta
from urllib.parse import parse_qs, urlparse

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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def weather_stub(route):
    """Open-Meteo 가 429(시간당 한도)일 때도 명소 점수·구름 줄을 같은 조건으로 검사하도록
    고정 예보를 돌려줍니다 — 한 번에 여러 지점(쉼표)을 물으면 같은 순서의 배열로,
    강릉 안반데기(5번째 지점)만 30%(가장 맑음), 나머지는 40~45% · 강수 0."""
    q = parse_qs(urlparse(route.request.url).query)
    sd = q.get('start_date', [None])[0]
    ed = q.get('end_date', [sd])[0] or sd
    if not sd:
        route.continue_()
        return
    lats = (q.get('latitude', [''])[0] or '').split(',')
    d0 = datetime.strptime(sd, '%Y-%m-%d').date()
    d1 = datetime.strptime(ed, '%Y-%m-%d').date()

    def one(cloud):
        times, cc, pp, pm = [], [], [], []
        d = d0
        while d <= d1:
            for h in range(24):
                times.append('%sT%02d:00' % (d.isoformat(), h))
                cc.append(cloud); pp.append(0); pm.append(0)
            d += timedelta(days=1)
        return {'hourly': {'time': times, 'cloud_cover': cc, 'precipitation_probability': pp,
                           'precipitation': pm}, 'timezone': 'Asia/Seoul'}

    rows = []
    for i in range(max(1, len(lats))):
        rows.append(one(30 if i == 4 else (45 if i == 0 else 40)))
    body = json.dumps(rows if len(rows) > 1 else rows[0])
    route.fulfill(status=200, content_type='application/json', body=body)


def lines_of(pg, sel, scope=None):
    """보이는 요소의 줄 정보 — [{t, lines, ws:[줄 폭], h}]"""
    js = r"""([sel, scope]) => {
      const root = scope ? document.querySelector(scope) : document.querySelector('section[data-view]:not([hidden])');
      if (!root) return '[]';
      const es = [...root.querySelectorAll(sel)].filter(e => e.getBoundingClientRect().width > 10 && !e.closest('[hidden]') && !e.closest('svg'));
      return JSON.stringify(es.slice(0, 8).map(e => {
        const r = document.createRange(); r.selectNodeContents(e);
        const rects = [...r.getClientRects()].filter(b => b.width > 1);
        const tops = [];
        rects.forEach(b => { let L = tops.find(x => Math.abs(x.y - b.top) < 4);
          if (!L) { L = { y: b.top, l: b.left, r: b.right }; tops.push(L); }
          L.l = Math.min(L.l, b.left); L.r = Math.max(L.r, b.right); });
        tops.sort((a, b) => a.y - b.y);
        return { t: (e.innerText || '').trim().slice(0, 44), lines: tops.length,
                 ws: tops.map(L => Math.round(L.r - L.l)), h: Math.round(e.getBoundingClientRect().height) };
      }));
    }"""
    return J(pg.evaluate(js, [sel, scope]))


# ---------------------------------------------------------------- A. 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 달력 최고점 안내 — 「달 없는 맑은 밤이」 (삭밤 0)',
       "')에서 달 없는 맑은 밤이 ' + skcSiteCeil() + '점이 최고입니다.'" in app and '삭밤' not in app, '')
    ok('A4 명소 관측 지수 칩 — 「관측 NN점 · 등급」',
       "관측 ' + sc.score + '점 · ' + sc.tierName + '</span>'" in app, '')
    ok('A5 명소 구름 요약 — 「맑음(25% 이하)」·「관측 좋음」 · 툴팁 「0~100점」 (25%↓ · 0~100 점 0)',
       '곳이 맑음</b>(25% 이하) · 관측 좋음 <b>' in app and '25%↓' not in app
       and '관측 좋은 곳' not in app and '함께 세는 0~100 점' not in app
       and '함께 세는 0~100점입니다(60점 이상을 「관측 좋음」으로 셉니다)' in app, '')
    ok('A6 계산기 단위 붙임 — 「µm」·「px」 (띄운 2.40 µm · 4.2 px 0)',
       "nf(pitch, 2) + 'µm'" in app and "nf(trailPx, 1) + 'px'" in app
       and "nf(pitch, 2) + ' µm'" not in app and "nf(trailPx, 1) + ' px'" not in app, '')
    ok('A7 학습관 JWST — 「−237°C」 (띄운 −237 °C 0)',
       '36 K(약 −237°C)까지' in learn and '−237 °C' not in learn, '')
    ok('A8 styles.css — 게시판 제목·관측 원리·가이드 펼침 줄 text-wrap: balance',
       '.bd-ttl, .principle summary, .explain summary { text-wrap: balance; }' in css, '')
    ok('A9 단일 파일판에도 같은 내용 — 잡·스타일·문구·자료',
       '.bd-ttl, .principle summary, .explain summary { text-wrap: balance; }' in single
       and "')에서 달 없는 맑은 밤이 '" in single and "'점 · ' + sc.tierName" in single
       and '곳이 맑음</b>(25% 이하) · 관측 좋음 <b>' in single and '0~100점입니다' in single
       and "nf(pitch, 2) + 'µm'" in single
       and "nf(trailPx, 1) + 'px'" in single and '36 K(약 −237°C)' in single, '')
    ok('A10 README 첫 절이 v3.198', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)
    ok('A12 단일 파일판 표기 v3.198', '>PARALLAX v3.215</p>' in single)
    m = re.search(r'생성 2026-12-20 · (\d+)개', notices)
    ok('A13 data-notices.js — v3.199 · 공지 171개 이상', '"v": "3.199"' in notices and bool(m) and int(m.group(1)) >= 171,
       m.group(1) if m else None)


# ---------------------------------------------------------------- B. 390 실측
SWEEP = r"""() => {
  const de = document.documentElement;
  return Math.max(0, de.scrollWidth - de.clientWidth);
}"""


def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    # B1 달력 최고점 안내
    d = pg.evaluate("""() => { const e=document.querySelector('#skcCeil'); if (!e) return null;
      const r=document.createRange(); r.selectNodeContents(e); const rs=[...r.getClientRects()].filter(b=>b.width>1);
      return JSON.stringify({t:e.innerText.trim(), lines:new Set(rs.map(b=>Math.round(b.top))).size, h:Math.round(e.getBoundingClientRect().height),
        sak:(document.querySelector('#hubPlan').innerText.match(/삭밤/g)||[]).length}); }""")
    d = J(d) if d else {}
    ok('B1 달력 최고점 안내 — 「지금 관측지 서울(Bortle 8)에서 달 없는 맑은 밤이 75점이 최고입니다.」 · 삭밤 0',
       d.get('t') == '지금 관측지 서울(Bortle 8)에서 달 없는 맑은 밤이 75점이 최고입니다.' and d.get('sak') == 0
       and d.get('lines') == 2, d)
    ok('B2 달력 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B3–B5 관측 명소 — 관측 지수 칩 · 구름 요약
    pg.route('**/api.open-meteo.com/**', weather_stub)
    pg.evaluate("location.hash = '#sites'")
    pg.wait_for_timeout(1600)
    bs = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#siteGrid .site-score')];
      return JSON.stringify({n:xs.length, texts:xs.map(e=>e.textContent.trim()), hs:[...new Set(xs.map(e=>Math.round(e.getBoundingClientRect().height)))],
        ws:[...new Set(xs.map(e=>Math.round(e.getBoundingClientRect().width)))].slice(0,4),
        sh: xs.map(e=>e.scrollHeight - e.clientHeight).filter(v=>v>0).length}); }"""))
    good = re.compile(r'^관측 \d+점 · (최상|양호|보통|어려움)$')
    ok('B3 명소 관측 지수 칩 34장 — 「관측 NN점 · 등급」 (전 「관측 NN · 등급」)',
       bs.get('n') == 34 and all(good.match(t) for t in bs.get('texts', []))
       and bs.get('hs') == [22] and bs.get('sh') == 0, {'n': bs.get('n'), 'sample': (bs.get('texts') or [''])[0], 'hs': bs.get('hs'), 'ws': bs.get('ws')})
    cl = J(pg.evaluate("""() => { const e=document.querySelector('.site-wx-note'); if(!e) return '{}';
      const r=document.createRange(); r.selectNodeContents(e); const rects=[...r.getClientRects()].filter(b=>b.width>1); const tops=[];
      rects.forEach(b=>{let L=tops.find(x=>Math.abs(x.y-b.top)<4); if(!L){L={y:b.top,l:b.left,r:b.right}; tops.push(L);} L.l=Math.min(L.l,b.left); L.r=Math.max(L.r,b.right);});
      tops.sort((a,b)=>a.y-b.y);
      const v=document.querySelector('#hubPlan');
      return JSON.stringify({t:e.innerText.replace(/\\s+/g,' ').trim(), lines:tops.length, ws:tops.map(L=>Math.round(L.r-L.l)), h:Math.round(e.getBoundingClientRect().height),
        tip:e.title, down:(v.innerText.match(/25%↓/g)||[]).length, under:(v.innerText.match(/25% 이하/g)||[]).length,
        goodOld:(v.innerText.match(/관측 좋은 곳/g)||[]).length, goodNew:(v.innerText.match(/관측 좋음/g)||[]).length}); }"""))
    ok('B4 명소 구름 요약 — 「0곳이 맑음(25% 이하)」·「관측 좋음 N곳」 · 390 두 줄(높이 61) 그대로 · 툴팁 「0~100점」',
       '(25% 이하)' in cl.get('t', '') and '0곳이 맑음(25% 이하)' in cl.get('t', '')
       and re.search(r'관측 좋음 \d+곳', cl.get('t', '')) is not None and '가장 맑은 곳' in cl.get('t', '')
       and cl.get('down', 9) == 0 and cl.get('goodOld', 9) == 0 and cl.get('goodNew', 0) >= 1
       and cl.get('lines') == 2 and cl.get('h') == 61 and min(cl.get('ws', [0])) >= 200
       and '0~100점입니다' in cl.get('tip', '') and '0~100 점' not in cl.get('tip', ''), cl)
    ok('B5 관측 명소 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B6–B7 계산기 단위
    pg.evaluate("location.hash = '#lab'")
    pg.wait_for_timeout(1000)
    lab = J(pg.evaluate("""() => { const v=document.querySelector('#lab'); const txt=v.innerText;
      return JSON.stringify({trail:(document.querySelector('#exTrail')||{}).textContent, pitch:(document.querySelector('#exPitch')||{}).textContent,
        scale:(document.querySelector('#exScale')||{}).textContent, npf:(document.querySelector('#exNpf')||{}).textContent,
        spaced:(txt.match(/[0-9] (px|µm|μm|mm|″|′)/g)||[]), note:(document.querySelector('#exPreviewNote')||{}).innerText}); }"""))
    ok('B6 계산기 — 「4.2px」 · 「2.40µm」 · 「20.6″」 (전 「4.2 px」 · 「2.40 µm」)',
       lab.get('trail') == '4.2px' and lab.get('pitch') == '2.40µm' and lab.get('scale') == '20.6″'
       and lab.get('npf') == '7.1초', {'trail': lab.get('trail'), 'pitch': lab.get('pitch'), 'scale': lab.get('scale'), 'npf': lab.get('npf')})
    ok('B7 계산기 화면 글자에 띄운 단위(숫자 + 공백 + px/µm/mm/″/′) 0 · 미리보기 「5.1픽셀(15px) 늘어남」 그대로',
       lab.get('spaced') == [] and '5.1픽셀(15px) 늘어남' in lab.get('note', ''), {'spaced': lab.get('spaced'), 'note': lab.get('note', '')[:50]})
    ok('B8 계산기 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B9–B10 학습관 JWST 「−237°C」
    pg.evaluate("location.hash = '#learn'")
    pg.wait_for_timeout(1000)
    try:
        pg.fill('#luSearch', 'JWST')
        pg.wait_for_timeout(700)
        pg.click('.lu-result')
        pg.wait_for_timeout(900)
        t = pg.evaluate("() => document.querySelector('#learn').innerText")
    except Exception as e:
        t = ''
        errs.append('jwst: ' + str(e)[:80])
    i = t.find('−237')
    ok('B9 학습관 JWST 문장 — 「−237°C」 (띄운 「−237 °C」 0 · 그림 −237°C 와 한 꼴)',
       t.count('−237°C') == 2 and t.count('−237 °C') == 0 and '110°C' in t,
       {'attached': t.count('−237°C'), 'spaced': t.count('−237 °C'), 'snip': t[max(0, i - 24):i + 12] if i >= 0 else ''})
    ok('B10 학습관 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B11–B12 게시판 제목 — 외톨이 줄
    pg.evaluate("location.hash = '#board'")
    pg.wait_for_timeout(1000)
    bd = lines_of(pg, '.bd-ttl')
    b = bd[0] if bd else {}
    ok('B11 게시판 글 제목 — 2줄 고르게 [179, 151] (전 [283, 47] · 높이 43 그대로)',
       b.get('lines') == 2 and b.get('ws') == [179, 151] and b.get('h') == 43
       and b.get('t', '').startswith('공유 게시판을 열었습니다 —'), b)
    ok('B12 게시판 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B13–B14 관측 원리 펼침 줄
    pg.evaluate("location.hash = '#science'")
    pg.wait_for_timeout(1000)
    sc = lines_of(pg, '.principle summary')
    two = {x['t'][:12]: x for x in sc if x['lines'] == 2}
    ok('B13 관측 원리 펼침 줄 두 줄 3곳 — 줄 고르게 [158, 202] · [150, 186] · [158, 202] (전 끝줄 115 · 48 · 99)',
       len(two) == 3 and all(x['h'] == 78 for x in two.values())
       and any(x['ws'] == [158, 202] for x in two.values())
       and any(x['ws'] == [150, 186] for x in two.values())
       and all(min(x['ws']) >= 140 for x in two.values()), list(two.values()))
    ok('B14 관측 원리 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B15–B16 가이드 「원리 자세히 보기」
    pg.evaluate("location.hash = '#guide'")
    pg.wait_for_timeout(1000)
    ex = lines_of(pg, '.explain summary')
    e0 = ex[0] if ex else {}
    ok('B15 가이드 「원리 자세히 보기」 — 2줄 고르게 [127, 163] (전 [225, 64] · 높이 47 그대로)',
       e0.get('lines') == 2 and e0.get('ws') == [127, 163] and e0.get('h') == 47
       and e0.get('t', '').startswith('원리 자세히 보기 — 왜 여러 장을'), e0)
    ok('B16 가이드 390 가로 넘침 0 · 콘솔 오류 0',
       pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()

    # B17 20화면 전수 — 넘침·콘솔 오류
    bad = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(560 if st not in ('live', 'skymap', 'sites', 'spacearchive') else 1200)
        over = pg.evaluate(SWEEP)
        if over:
            bad.append({'st': st, 'over': over})
    ok('B17 390 20화면 가로 넘침 0 · 콘솔 오류 0', bad == [] and errs == [],
       {'bad': bad[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    t1 = pg.evaluate("() => { const e=document.querySelector('#skcCeil'); return e ? e.innerText.trim() : ''; }")
    ok('C1 레드라이트 · 달력 안내 「달 없는 맑은 밤」', red and '달 없는 맑은 밤이' in t1 and '삭밤' not in t1, {'red': red, 't': t1[:40]})
    errs.clear()
    pg.route('**/api.open-meteo.com/**', weather_stub)
    pg.evaluate("location.hash = '#sites'")
    pg.wait_for_timeout(1600)
    s1 = pg.evaluate("() => { const x=document.querySelector('#siteGrid .site-score'); return x ? x.textContent.trim() : ''; }")
    ok('C2 레드라이트 · 명소 관측 지수 칩 「관측 NN점 · 등급」', re.match(r'^관측 \d+점 · ', s1 or '') is not None, s1)
    ok('C3 레드라이트 · 명소 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    pg.evaluate("location.hash = '#lab'")
    pg.wait_for_timeout(900)
    l1 = pg.evaluate("() => [(document.querySelector('#exTrail')||{}).textContent, (document.querySelector('#exPitch')||{}).textContent]")
    ok('C4 레드라이트 · 계산기 「4.2px」 · 「2.40µm」', l1 == ['4.2px', '2.40µm'], l1)
    ok('C5 레드라이트 · 계산기 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    # 20화면
    bad = []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(500 if st not in ('live', 'skymap', 'sites', 'spacearchive') else 1100)
        over = pg.evaluate(SWEEP)
        if over:
            bad.append({'st': st, 'over': over})
    ok('C6 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0', bad == [] and errs == [], {'bad': bad[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 폭별 전수
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#board',
                                    viewport=(w, h), mobile=mob)
        pg.route('**/api.open-meteo.com/**', weather_stub)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        bad = []

        # 게시판 제목
        bd = lines_of(pg, '.bd-ttl')
        b = bd[0] if bd else {}
        if w < 768:
            good_b = b.get('lines') == 2 and min(b.get('ws', [0])) >= 140 and b.get('h') == 43
        else:
            good_b = b.get('lines') == 1 and b.get('h') == 22
        ok('D %dx%d 게시판 제목 줄 고르게 — %s %s' % (w, h, b.get('lines'), b.get('ws')),
           good_b, b)

        # 관측 원리 펼침 줄
        pg.evaluate("location.hash = '#science'")
        pg.wait_for_timeout(760)
        sc = lines_of(pg, '.principle summary')
        if w < 768:
            two = [x for x in sc if x['lines'] == 2]
            good_s = all(min(x['ws']) >= 100 for x in two) and len(two) >= 3 and all(x['h'] == 78 for x in two)
        else:
            good_s = all(x['lines'] == 1 for x in sc)
        ok('D %dx%d 관측 원리 펼침 줄 — 외톨이 0' % (w, h), good_s, [(x['t'][:10], x['lines'], x['ws']) for x in sc[:5]])

        # 가이드 「원리 자세히 보기」
        pg.evaluate("location.hash = '#guide'")
        pg.wait_for_timeout(760)
        ex = lines_of(pg, '.explain summary')
        e0 = ex[0] if ex else {}
        good_g = (e0.get('lines') == 2 and min(e0.get('ws', [0])) >= 120 and e0.get('h') == 47) if w < 768 \
            else (e0.get('lines') == 1 and e0.get('h') == 32)   # v3.200 — 펼침 줄 27 → 32
        ok('D %dx%d 가이드 「원리 자세히 보기」 — %s %s' % (w, h, e0.get('lines'), e0.get('ws')), good_g, e0)

        # 명소 지수 칩
        pg.evaluate("location.hash = '#sites'")
        pg.wait_for_timeout(1500)
        bs = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#siteGrid .site-score')];
          return JSON.stringify({n:xs.length, hs:[...new Set(xs.map(e=>Math.round(e.getBoundingClientRect().height)))],
            ok: xs.every(e=>/^관측 \\d+점 · /.test(e.textContent.trim()) && e.scrollWidth <= e.clientWidth + 1),
            right: Math.max(...xs.map(e=>Math.round(e.getBoundingClientRect().right)))}); }"""))
        ok('D %dx%d 명소 지수 칩 34장 한 줄 · 「관측 NN점」 · 화면 안 (오른쪽 %s ≤ %s)' % (w, h, bs.get('right'), w),
           bs.get('n') == 34 and bs.get('hs') == [22] and bs.get('ok') and bs.get('right', 9999) <= w, bs)
        wx = J(pg.evaluate("""() => { const e=document.querySelector('.site-wx-note'); if(!e) return '{}';
          const r=document.createRange(); r.selectNodeContents(e); const rects=[...r.getClientRects()].filter(b=>b.width>1); const tops=[];
          rects.forEach(b=>{let L=tops.find(x=>Math.abs(x.y-b.top)<4); if(!L){L={y:b.top,l:b.left,r:b.right}; tops.push(L);} L.l=Math.min(L.l,b.left); L.r=Math.max(L.r,b.right);});
          return JSON.stringify({t:e.innerText.replace(/\\s+/g,' ').trim(), lines:tops.length, ws:tops.map(L=>Math.round(L.r-L.l)), h:Math.round(e.getBoundingClientRect().height)}); }"""))
        if w < 768:
            good_wx = wx.get('lines') == 2 and wx.get('h') == 61 and min(wx.get('ws', [0])) >= 200
        else:
            good_wx = wx.get('lines') == 1 and wx.get('h') == 41
        ok('D %dx%d 명소 구름 요약 — 「(25%% 이하) · 관측 좋음」 %s줄 %s (높이 %s)' % (w, h, wx.get('lines'), wx.get('ws'), wx.get('h')),
           good_wx and '(25% 이하)' in wx.get('t', '') and '관측 좋음' in wx.get('t', ''), wx)

        # 20화면 넘침 · 콘솔 오류
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(480 if st not in ('live', 'skymap', 'sites', 'spacearchive') else 1000)
            over = pg.evaluate(SWEEP)
            if over:
                bad.append({'st': st, 'over': over})
        ok('D %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0' % (w, h), bad == [] and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_390(br, base)
            part_red(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
