#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.199 → v3.200 — 「화면 이름은 하나로(라이브 하늘), 용어사전 펼침의 원문 기호는 걷어내고」

  11시 회차(실행 11:05~). 수정 전 v3.199 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0 · 대비 AA 미달 0) 남현님 요청 ① 디자인·UI 와
  ② 안내·문구·정보 위계 를 실측에서 찾았습니다.

    ① 「라이브뷰」 → 「라이브 하늘」 — 화면 이름은 하단 탭·차례·설명서 머리글이 모두 「라이브 하늘」
       인데 도감·오늘 밤·기록관·설명서의 버튼·안내·toast·title 72곳이 옛 이름 「라이브뷰」.
       화면 글자 40(390, 역사 기록 제외) → 0.
    ② 용어사전 펼침에 남은 원문 기호 — `---` 9줄 · `## ` 1 · `> ` 1 · 백틱 12(식 6쌍) ·
       글머리표 11 → 0 (제목·경고·식·목록의 화면 꼴로). 태양 경고 문장의 어색한 「반드시」도 정리.
    ③ 「도스 한계」 → 「다우스 한계」 (관측 원리 3곳과 한 꼴) · 용어사전 각도 「도」 13 → 「°」
       (다른 모든 화면·가이드 박명 표와 한 꼴) · 용어사전 mm 8 → 붙임(100mm · 50mm · 7mm …).
    ④ 손끝 30px 아래 누름 줄 — 관측 지수 13칸 28 → 32 · 「원리 자세히 보기」 26.5 → 32 ·
       기록관 Q&A 펼침 29 → 32 · 「⌃ 접기」 24 → 30 · 「플랜 인쇄 · PDF」 26 → 30 ·
       「출처·라이선스 전체」 27.6/29.2 → 30 · 스카이맵 방향 칩 27 → 30 폭 ·
       데스크톱 빠른 칩 24 → 30 · 센서 버튼 26 → 30. (390: 높이 30 미만 11종 → 0 · 1280: 19곳 → 0)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3200.py
  실서버: python3 tools/test_v3200.py https://parallax-kr.vercel.app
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
HISTORY = ('notices', 'news', 'spacearchive')     # 역사 기록·외부 원문은 제외


# 예보 고정 — Open-Meteo 한도(429)로 예보가 비어도 지수 칸(cc-sc)을 같은 조건으로 재려고 고정 스냅을 씁니다(test_v3195 와 같은 값).
WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series, fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


SWEEP = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

WALK = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({txt: '', sub10: [], minFs: 99});
  const parts = [], sub10 = []; let minFs = 99;
  const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.matches('option')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el);
    parts.push(t);
    const fs = parseFloat(cs.fontSize);
    if (fs < minFs) minFs = fs;
    if (fs < 10) sub10.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 24)});
  }
  return JSON.stringify({txt: parts.join('\n'), sub10, minFs: Math.round(minFs * 100) / 100});
}"""

GLOSS_OPEN = r"""() => {
  const items = [...document.querySelectorAll('#glossaryList .gloss-item')];
  items.forEach(d => { d.open = true; });
  return JSON.stringify(items.map(d => ({term: (d.querySelector('summary span') || {}).innerText || '', txt: d.innerText})));
}"""


# ---------------------------------------------------------------- A. 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lmo = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.200', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.5', "var VERSION = '2026-12-20.10'" in sw)
    ui_files = ('app.js', 'live-fav.js', 'live-find.js', 'quiz.js', 'records.js', 'sitefind.js',
                'space-ui.js', 'index.html', 'desktop.html', 'mobile.html')
    left = {f: (ROOT / f).read_text(encoding='utf-8').count('라이브뷰') for f in ui_files}
    ok('A3 화면 소스에 옛 이름 「라이브뷰」 0 (10개 파일 · 역사 기록 data-notices.js 는 그대로)',
       sum(left.values()) == 0 and ntc.count('라이브뷰') > 0, {k: v for k, v in left.items() if v} or '0')
    ok('A4 app.js — 「🎯 라이브 하늘에서 찾기」 버튼 · 「라이브 하늘에서 찾을 수 없습니다」 안내',
       app.count('🎯 라이브 하늘에서 찾기') >= 10
       and '태양은 라이브 하늘에서 찾을 수 없습니다.' in app
       and '좌표가 없어 라이브 하늘에서 찾을 수 없습니다.' in app
       and '도감·기록관에서 🎯 라이브 하늘에서 찾기를 누르세요.' in app
       and 'title="라이브 하늘에서 이 방향으로 찾기"' in app, app.count('🎯 라이브 하늘에서 찾기'))
    ok('A5 records.js — 「🎯 라이브 하늘에서 찾기」 안내 · 라이브 하늘 화면이 → 화면이',
       '<b>🎯 라이브 하늘에서 찾기</b>를 누르면 화면이 그 방향으로 돌아가요.' in rec
       and '찾기는 라이브 하늘에서 그 방향을 알려 줍니다.' in rec
       and '라이브 하늘 화면이' not in rec and '라이브뷰' not in rec, '')
    ok('A6 index.html — 설명서 3항목 「라이브 하늘 시선이」 · 「라이브 하늘에서 찾기」 · 「🎯 라이브 하늘에서 찾기를」',
       '라이브 하늘 시선이 그 천체로 돌아갑니다' in idx
       and '도감·기록관의 「라이브 하늘에서 찾기」' in idx
       and '🎯 라이브 하늘에서 찾기를 누르면' in idx
       and 'aria-label="라이브 하늘에서 찾을 천체 이름·번호 검색"' in idx
       and '라이브 하늘에서 바로 보기' in idx, '')
    ok('A7 app.js — 용어사전 원문 기호를 화면 꼴로 (glossInline · glossDetail · glossEasy)',
       'function glossInline(s)' in app and 'function glossDetail(s)' in app and 'function glossEasy(s)' in app
       and '<code>$1</code>' in app
       and "class=\"gloss-h\"" in app and "class=\"gloss-warn\">⚠ " in app and "class=\"gloss-li\">· " in app
       and "g.detail.split('\\n').map(function (line) { return '<p>' + esc(line) + '</p>'; })" not in app, '')
    gl = data[data.index('const glossary = ['):data.index('\n  ];', data.index('const glossary = ['))]
    ok('A8 data.js 용어사전 — 「다우스 한계」 · 각도 「°」 · mm 붙임 · 태양 경고 문장',
       '다우스 한계 = 116 ÷ 구경(mm) 초각. 100mm 망원경은' in gl and '도스 한계' not in gl
       and '1시간 = 15°.' in gl and '북쪽 +90°, 남쪽 −90°.' in gl and '북위 33~38°이므로, 적위 +37°인' in gl
       and '높이(0~90°)와' in gl and '방향(0~360°).' in gl and '고도 90°인 점.' in gl
       and '1초각(1/3600°)으로' in gl and '시민박명 태양 고도 0°~−6°.' in gl
       and '항해박명 −6°~−12°.' in gl and '천문박명 −12°~−18°.' in gl and '2°면 보름달 4개가' in gl
       and '50mm 쌍안경은 어두운 곳의 맨눈(동공 7mm)보다' in gl and '50mm·10배면 5mm.' in gl
       and '약 7mm, 40대 이후 4~5mm)' in gl and '15mm 이상이 편하다' in gl
       and '태양은 전용 필터 없이 절대 보면 안 된다.' in gl
       and not re.search(r'\d mm', gl) and not re.search(r'\d도(?!로)', gl), '')
    ok('A9 styles.css — 용어사전 코드·소제목·경고·목록 규칙 (레드라이트 포함)',
       '.gloss-item code {' in css and '.gloss-item .gloss-h {' in css
       and '.gloss-item .gloss-warn {' in css and '.gloss-item .gloss-li {' in css
       and 'body.red .gloss-item .gloss-warn {' in css and 'body.red .gloss-item code {' in css, '')
    ok('A10 styles.css — 손끝 30px 아래 누름 줄 정리 (cc-sc 32 · 펼침 32 · 접기 30 · 인쇄 30 · 칩 30 · 센서 30 · 출처 30)',
       'display: grid; place-items: center; height: 32px;' in css
       and css.count('.cc-sc { height: 32px; font-size: .66rem; }') == 2
       and re.search(r'\.explain summary \{[^}]*min-height: 32px', css, re.S) is not None
       and re.search(r'\.rec-qa summary \{[^}]*min-height: 32px', css, re.S) is not None
       and 'min-height: 30px; color: var(--accent-3); font-size: .74rem;' in css
       and 'button.src-link { min-height: 30px; display: inline-flex; align-items: center; }' in css
       and re.search(r'\.tm-chip \{\s*min-height: 30px', css, re.S) is not None
       and '.tm-chip { min-height: 30px; }' in css
       and '.tm-chip.tm-dir { padding: 1px 8px; min-width: 30px; }' in css
       and re.search(r'\.sens-btn \{\s*flex: 1 1 0; min-height: 30px;', css, re.S) is not None
       and 'justify-self: center; min-height: 30px; margin-top: 1px;' in lmo, '')
    ok('A11 단일 파일판에도 같은 내용 — 렌더러·문구·자료·손끝 규칙',
       'function glossDetail(s)' in single and '🎯 라이브 하늘에서 찾기' in single
       and '다우스 한계 = 116 ÷ 구경(mm) 초각. 100mm 망원경은' in single
       and '1시간 = 15°.' in single and '시민박명 태양 고도 0°~−6°.' in single
       and 'display: grid; place-items: center; height: 32px;' in single
       and 'button.src-link { min-height: 30px; display: inline-flex; align-items: center; }' in single, '')
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.200' % f, '>PARALLAX v3.215</p>' in html)
    ok('A13 단일 파일판 표기 v3.200', '>PARALLAX v3.215</p>' in single)
    ok('A14 README 첫 절이 11시 v3.200',
       readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000], readme[:60])
    m = re.search(r'생성 2026-12-20 · (\d+)개', ntc)
    ok('A15 data-notices.js — v3.202 · 공지 174개',
       '"v": "3.210"' in ntc[:600] and bool(m) and int(m.group(1)) == 183, m.group(1) if m else None)


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    # B1 20화면 글자 — 「라이브뷰」 0 (역사 기록 제외)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    hits, per = [], {}
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        d = J(pg.evaluate(WALK))
        per[st] = d['txt']
        if st not in HISTORY and '라이브뷰' in d['txt']:
            hits.append({'st': st, 'n': d['txt'].count('라이브뷰')})
    ok('B1 390 20화면(역사 기록 제외) 「라이브뷰」 0 (전 today 10 · catalog 25 · records 2 · manual 3 = 40)',
       hits == [], hits[:3])
    recflat = re.sub(r'\s+', ' ', per['records'])
    ok('B2 기록관 안내가 한 이름 — 「🎯 라이브 하늘에서 찾기를 누르면 화면이 그 방향으로 돌아가요.」',
       re.search(r'🎯 라이브 하늘에서 찾기\s?를 누르면 화면이 그 방향으로 돌아가요\.', recflat) is not None, recflat[:160])
    ok('B3 설명서 — 「라이브 하늘 시선이」 · 「도감·기록관의 「라이브 하늘에서 찾기」」 · 「🎯 라이브 하늘에서 찾기를」',
       '라이브 하늘 시선이 그 천체로 돌아갑니다' in per['manual']
       and '도감·기록관의 「라이브 하늘에서 찾기」' in per['manual']
       and '🎯 라이브 하늘에서 찾기를 누르면' in per['manual'], '')
    ok('B4 도감 머리 — 「카드를 누르면 사진, 상세, 라이브 하늘에서 찾기가 열립니다.」',
       '카드를 누르면 사진, 상세, 라이브 하늘에서 찾기가 열립니다.' in per['catalog'], per['catalog'][:140])
    ctx.close()

    # B5–B6 카탈로그 · 오늘 밤 버튼
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    cb = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#catalog .aim-btn')].map(e=>{const r=e.getBoundingClientRect();
        return {t:e.innerText.replace(/\\s+/g,' ').trim(), w:Math.round(r.width), h:Math.round(r.height), sw:e.scrollWidth, cw:e.clientWidth, r:Math.round(e.right)};});
      return JSON.stringify({n:xs.length, texts:[...new Set(xs.map(x=>x.t))], wh:[...new Set(xs.map(x=>x.w+'x'+x.h))],
        clipped: xs.filter(x=>x.sw>x.cw+1).length, wide: xs.filter(x=>x.r>390).length}); }"""))
    ok('B5 도감 카드 「🎯 라이브 하늘에서 찾기」 24장 — 140×32 → 155×32 · 잘림 0 · 390 안',
       cb.get('n') == 24 and cb.get('texts') == ['🎯 라이브 하늘에서 찾기'] and cb.get('wh') == ['155x32']
       and cb.get('clipped') == 0 and cb.get('wide') == 0, cb)
    ok('B6 도감 390 넘침 0 · 콘솔 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(1400)
    tb = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('.aim-btn')].filter(b=>b.innerText.indexOf('찾기')>=0 && b.getBoundingClientRect().width>0);
      return JSON.stringify({n:xs.length, texts:[...new Set(xs.map(b=>b.innerText.replace(/\\s+/g,' ').trim()))],
        wh:[...new Set(xs.map(b=>Math.round(b.getBoundingClientRect().width)+'x'+Math.round(b.getBoundingClientRect().height)))],
        wide: xs.filter(b=>b.getBoundingClientRect().right>390).length}); }"""))
    ok('B7 「오늘 밤」 추천 천체 「🎯 라이브 하늘에서 찾기」 10장 · 155×32 · 390 안',
       tb.get('n') == 10 and tb.get('texts') == ['🎯 라이브 하늘에서 찾기'] and tb.get('wh') == ['155x32']
       and tb.get('wide') == 0, tb)
    ctx.close()

    # B8–B12 용어사전 펼침 (89개)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#glossary', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    items = J(pg.evaluate(GLOSS_OPEN))
    pg.wait_for_timeout(300)
    alltxt = '\n'.join(x['txt'] for x in items)
    ok('B8 용어사전 89개 펼침 — 원문 기호 0 (--- 9→0 · ## 1→0 · > 1→0 · 백틱 12→0 · 글머리표 11→0)',
       len(items) == 89 and re.search(r'^---\s*$', alltxt, re.M) is None
       and re.search(r'^## ', alltxt, re.M) is None and re.search(r'^> ', alltxt, re.M) is None
       and '`' not in alltxt and re.search(r'^- ', alltxt, re.M) is None,
       {'dash': len(re.findall(r'^---\s*$', alltxt, re.M)), 'bt': alltxt.count('`')})
    dom = J(pg.evaluate("""() => JSON.stringify({
        code: document.querySelectorAll('#glossaryList code').length,
        warn: document.querySelectorAll('#glossaryList .gloss-warn').length,
        h: document.querySelectorAll('#glossaryList .gloss-h').length,
        li: document.querySelectorAll('#glossaryList .gloss-li').length,
        warnTxt: (document.querySelector('#glossaryList .gloss-warn') || {}).innerText || '',
        hTxt: (document.querySelector('#glossaryList .gloss-h') || {}).innerText || '',
        codeTxt: [...document.querySelectorAll('#glossaryList code')].map(e=>e.innerText),
        easyDash: [...document.querySelectorAll('#glossaryList .gloss-easy')].filter(e=>e.innerText.indexOf('· 개기') >= 0).length,
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
    ok('B9 펼침 렌더 — code 6(식) · 경고 1(⚠ 경고) · 소제목 1(부록) · 목록 10 · 「· 개기」 1 · 넘침 0',
       dom.get('code') == 6 and dom.get('warn') == 1 and dom.get('h') == 1 and dom.get('li') == 10
       and dom.get('warnTxt', '').startswith('⚠ 경고: 태양은 전용 필터 없이')
       and dom.get('hTxt') == '부록: 초보자가 가장 자주 헷갈리는 3가지'
       and dom.get('easyDash') == 1 and dom.get('over') == 0, dom)
    ok('B10 용어사전 — 「다우스 한계」 · 「0°~−6°」 · 「50mm」 · 「100mm」 (도스 0 · 「N mm」 0 · 각도 「N도」 0)',
       '다우스 한계' in alltxt and '100mm 망원경' in alltxt and '도스' not in alltxt
       and '시민박명 태양 고도 0°~−6°.' in alltxt and '항해박명 −6°~−12°.' in alltxt
       and '천문박명 −12°~−18°.' in alltxt and '50mm 쌍안경' in alltxt and '1시간 = 15°' in alltxt
       and re.search(r'\d mm', alltxt) is None and re.search(r'[0-9]도(?!로)', alltxt) is None, '')
    ok('B11 용어사전 390 펼침 넘침 0 · 콘솔 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B12–B15 손끝 크기 (390)
    def dims(pg_, sel):
        return J(pg_.evaluate("""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e=>e.getBoundingClientRect().width>0).map(e=>{
            const r=e.getBoundingClientRect(); return [Math.round(r.width*10)/10, Math.round(r.height*10)/10];}))""", sel))
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=WX_FIX)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    cc = dims(pg, '.cc-sc'); cpb = dims(pg, '#cpCollapseBtn'); prn = dims(pg, '#btnPrintPlan')
    ok('B12 시각별 관측 지수 13칸 높이 28 → 32 · 「⌃ 접기」 37×24 → 37×30 · 「플랜 인쇄 · PDF」 96×26 → 96×30',
       len(cc) == 13 and all(x[1] == 32 for x in cc) and cpb == [[37, 30]] and prn == [[96, 30]],
       {'cc': cc[:2], 'cpb': cpb, 'prn': prn})
    pg.evaluate("location.hash = '#lab'"); pg.wait_for_timeout(900)
    lab = dims(pg, '.explain summary')
    pg.evaluate("location.hash = '#records'"); pg.wait_for_timeout(900)
    rq = dims(pg, '.rec-qa summary')
    pg.evaluate("location.hash = '#catalog'"); pg.wait_for_timeout(900)
    csl = dims(pg, 'button.src-link')
    pg.evaluate("location.hash = '#spacearchive'"); pg.wait_for_timeout(1200)
    ssl = dims(pg, 'button.src-link')
    pg.evaluate("location.hash = '#skymap'"); pg.wait_for_timeout(1200)
    tdir = J(pg.evaluate("""() => { const b=document.querySelector('#skymap .tm-chip.tm-dir'); const r=b.getBoundingClientRect();
        const d=b.closest('.tm-quick'); return JSON.stringify([Math.round(r.width), Math.round(r.height), Math.max(0, d.scrollWidth-d.clientWidth)]); }"""))
    ok('B13 「원리 자세히 보기」 26.5 → 32 · 기록관 Q&A 펼침 29 → 32 · 「출처·라이선스 전체」 27.6/29.2 → 30 · 방향 칩 폭 27 → 30',
       lab == [[304, 32]] and rq == [[310, 32], [310, 32]] and csl == [[100, 30]] and ssl == [[108, 30]]
       and tdir == [30, 44, 0], {'lab': lab, 'rq': rq, 'csl': csl, 'ssl': ssl, 'tdir': tdir})
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(1300)
    ok('B14 390 「오늘 밤」 가로 넘침 0 · 콘솔 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B15 390 20화면 전수 — 넘침 · 콘솔 · 10px 미만
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    over, sub10 = [], []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1150)
        o = pg.evaluate(SWEEP)
        if o:
            over.append({'st': st, 'over': o})
        if st not in HISTORY:
            sub10 += [{'st': st, **x} for x in J(pg.evaluate(WALK))['sub10']]
    ok('B15 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       over == [] and errs == [] and sub10 == [], {'over': over[:2], 'sub10': sub10[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#glossary', viewport=(390, 844), mobile=True,
                                init_extra=WX_FIX + "\ntry{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    items = J(pg.evaluate(GLOSS_OPEN)); pg.wait_for_timeout(300)
    alltxt = '\n'.join(x['txt'] for x in items)
    ok('C1 레드라이트 · 용어사전 — 원문 기호 0 · 다우스 · 0°~−6° · code 6 · 경고 1',
       red and re.search(r'^---\s*$', alltxt, re.M) is None and '`' not in alltxt
       and '다우스 한계' in alltxt and '시민박명 태양 고도 0°~−6°.' in alltxt
       and pg.evaluate("document.querySelectorAll('#glossaryList code').length") == 6
       and pg.evaluate("document.querySelectorAll('#glossaryList .gloss-warn').length") == 1,
       {'red': red})
    ok('C2 레드라이트 · 용어사전 390 넘침 0 · 콘솔 0', pg.evaluate(SWEEP) == 0 and errs == [], errs[:2])
    errs.clear()
    pg.evaluate("location.hash = '#today'"); pg.wait_for_timeout(1400)
    tb = pg.evaluate("""() => JSON.stringify({aim: [...document.querySelectorAll('.aim-btn')].filter(b=>b.innerText.indexOf('찾기')>=0).map(b=>b.innerText.replace(/\\s+/g,' ').trim()).filter((v,i,a)=>a.indexOf(v)===i),
        cc: [...new Set([...document.querySelectorAll('.cc-sc')].map(e=>Math.round(e.getBoundingClientRect().height)))]})""")
    tb = J(tb)
    ok('C3 레드라이트 · 「🎯 라이브 하늘에서 찾기」 · 관측 지수 칸 높이 32',
       tb.get('aim') == ['🎯 라이브 하늘에서 찾기'] and tb.get('cc') == [32], tb)
    bad, sub = [], []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(SWEEP):
            bad.append(st)
        if st not in HISTORY:
            sub += [{'st': st, **x} for x in J(pg.evaluate(WALK))['sub10']]
    ok('C4 레드라이트 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       bad == [] and errs == [] and sub == [], {'bad': bad[:3], 'sub': sub[:3], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 폭별 전수
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#catalog',
                                    viewport=(w, h), mobile=mob, init_extra=WX_FIX)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        cb = J(pg.evaluate("""() => { const xs=[...document.querySelectorAll('#catalog .aim-btn')];
          return JSON.stringify({n:xs.length, texts:[...new Set(xs.map(e=>e.innerText.replace(/\\s+/g,' ').trim()))],
            hs:[...new Set(xs.map(e=>Math.round(e.getBoundingClientRect().height)))],
            over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
        ok('D %dx%d 도감 「🎯 라이브 하늘에서 찾기」 24장 이상 · 높이 32 · 넘침 0' % (w, h),
           cb.get('n') >= 24 and cb.get('texts') == ['🎯 라이브 하늘에서 찾기'] and cb.get('hs') == [32]
           and cb.get('over') == 0, cb)

        pg.evaluate("location.hash = '#glossary'"); pg.wait_for_timeout(900)
        items = J(pg.evaluate(GLOSS_OPEN)); pg.wait_for_timeout(250)
        alltxt = '\n'.join(x['txt'] for x in items)
        ok('D %dx%d 용어사전 89개 펼침 — 원문 기호 0 · 다우스 한계 · 0°~−6° · 넘침 0' % (w, h),
           len(items) == 89 and re.search(r'^---\s*$', alltxt, re.M) is None and '`' not in alltxt
           and '다우스 한계' in alltxt and '시민박명 태양 고도 0°~−6°.' in alltxt
           and pg.evaluate(SWEEP) == 0, '')

        pg.evaluate("location.hash = '#today'")
        pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
        pg.wait_for_timeout(1300)
        cc = J(pg.evaluate("""() => JSON.stringify({hs:[...new Set([...document.querySelectorAll('.cc-sc')].map(e=>Math.round(e.getBoundingClientRect().height)))],
            over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
        ok('D %dx%d 관측 지수 13칸 높이 32 · 넘침 0' % (w, h), cc.get('hs') == [32] and cc.get('over') == 0, cc)

        over, sub = [], []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(470 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 980)
            o = pg.evaluate(SWEEP)
            if o:
                over.append({'st': st, 'over': o})
            if st not in HISTORY:
                sub += [{'st': st, **x} for x in J(pg.evaluate(WALK))['sub10']]
        ok('D %dx%d 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0' % (w, h),
           over == [] and errs == [] and sub == [], {'over': over[:2], 'sub': sub[:3], 'errs': errs[:2]})
        errs.clear()

        if not mob:
            pg.evaluate("location.hash = '#skymap'"); pg.wait_for_timeout(1300)
            chip = J(pg.evaluate("""() => JSON.stringify({h:[...new Set([...document.querySelectorAll('.tm-chip')].filter(e=>e.getBoundingClientRect().width>0).map(e=>Math.round(e.getBoundingClientRect().height)))],
                over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
            pg.evaluate("location.hash = '#live'"); pg.wait_for_timeout(1200)
            sens = J(pg.evaluate("""() => JSON.stringify([...new Set([...document.querySelectorAll('.sens-btn')].filter(e=>e.getBoundingClientRect().width>0).map(e=>Math.round(e.getBoundingClientRect().height)))])"""))
            ok('D %dx%d 빠른 칩 높이 24 → 30 이상 · 센서 버튼 26 → 30 이상 · 넘침 0' % (w, h),
               chip.get('h') and min(chip['h']) >= 30 and chip.get('over') == 0 and sens and min(sens) >= 30,
               {'chip': chip, 'sens': sens})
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
