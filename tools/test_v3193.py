#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.192 → v3.193 — 「화면 이름은 피드백 창·가이드·체크리스트·조작 사전까지」

  18시 회차. 수정 전 v3.192 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 **② 안내·문구·정보 위계**를
  **화면 이름이 아직 옛 이름·「첫 화면」으로 남은 자리**에서 찾았습니다.

    ① 피드백 창 「참고할 상황」 자동 채움 — SCREEN_KO 가 허브 서브탭 이름을 적어 두고
       화면(view) board·manual·mypage 가 없어 「첫 화면 화면」 4화면 · 체크리스트·계산기·
       우주·천문 뉴스 옛 이름 7화면 → 화면(view) 11가지 이름 그대로
    ② 초보자 가이드 1·3단계와 관측 체크리스트에 남은 「대시보드」 → 「오늘 밤」 (링크도)
    ③ 마이페이지 관측지 안내 「☰ 더보기 · 오늘 밤에서 바꿀 수 있습니다」 →
       「「오늘 밤」에서 바꿀 수 있습니다」
    ④ 사용 설명서 조작 사전 머리글 「라이브 뷰」 → 「라이브 하늘」 · 「천문 캘린더」 → 「관측 일정」
       부제 「라이브 19 · 지도 7 · 달력 2 · 공통 9」 → 「라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9」
    · 값·계산·배치·자료는 그대로

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3193.py
  실서버: python3 tools/test_v3193.py https://parallax-kr.vercel.app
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

# data-screen(view) → 피드백 「참고할 상황」에 채워져야 하는 이름
WANT = {
    'today': '오늘 밤 화면', 'live': '라이브 하늘 화면', 'skymap': '전천 지도 화면', 'catalog': '도감 화면',
    'calendar': '관측 계획 화면', 'sites': '관측 계획 화면', 'plan': '관측 계획 화면',
    'board': '커뮤니티 화면', 'mysky': '커뮤니티 화면',
    'learn': '천문 학습관 화면', 'guide': '천문 학습관 화면', 'glossary': '천문 학습관 화면',
    'science': '천문 학습관 화면', 'records': '천문 학습관 화면',
    'news': '우주 소식 · 자료 화면', 'spacearchive': '우주 소식 · 자료 화면', 'notices': '우주 소식 · 자료 화면',
    'lab': '촬영 · 광학 계산기 화면', 'manual': '사용 설명서 화면', 'mypage': '마이페이지 화면',
}

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    fb = (ROOT / 'feedback.js').read_text(encoding='utf-8')
    myp = (ROOT / 'mypage.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.193', "const APP_PATCH = '103'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-18.10', "var VERSION = '2026-12-18.10'" in sw)
    mko = re.search(r"var SCREEN_KO = \{(.*?)\};", fb, re.S)
    kbody = mko.group(1) if mko else ''
    want_ko = {'today': '오늘 밤', 'live': '라이브 하늘', 'skymap': '전천 지도', 'catalog': '도감',
               'plan': '관측 계획', 'board': '커뮤니티', 'learn': '천문 학습관', 'news': '우주 소식 · 자료',
               'lab': '촬영 · 광학 계산기', 'manual': '사용 설명서', 'mypage': '마이페이지'}
    ok('A3 피드백 SCREEN_KO — 화면(view) 11가지 이름 그대로',
       all(("%s: '%s'" % (k, v)) in kbody for k, v in want_ko.items())
       and len(re.findall(r":\s*'", kbody)) == 11
       and '우주·천문 뉴스' not in kbody and '체크리스트' not in kbody and '계산기' not in kbody.replace('광학 계산기', ''), kbody[:120])
    ok('A4 피드백 SCREEN_KO — 옛/서브탭 키(spacearchive·calendar·sites·guide·science) 없음',
       all(("'%s':" % k) not in fb for k in ['spacearchive', 'calendar', 'sites', 'guide', 'science']), '')
    ok('A5 초보자 가이드 — 「대시보드」 0 · 「오늘 밤」 링크 2곳',
       '대시보드' not in idx
       and '시각을 <a href="#today">「오늘 밤」</a>에서 확인하세요' in idx
       and '<a href="#today">「오늘 밤」</a>의 행성 표에서 방위와 고도를 확인하세요' in idx, '')
    ok('A6 관측 체크리스트 — 「(이 사이트 「오늘 밤」)」',
       "'일몰·천문박명 시각 확인 (이 사이트 「오늘 밤」)'," in data
       and '이 사이트 대시보드' not in data, '')
    ok('A7 마이페이지 관측지 안내 — 「「오늘 밤」에서 바꿀 수 있습니다」',
       "'「오늘 밤」에서 바꿀 수 있습니다'" in myp and '☰ 더보기 · 오늘 밤에서' not in myp, '')
    ok('A8 사용 설명서 조작 사전 머리글 — 라이브 하늘 · 관측 일정',
       '<span aria-hidden="true">🔭</span>라이브 하늘 <span class="op-cat-n">19</span>' in idx
       and '<span aria-hidden="true">📅</span>관측 일정 <span class="op-cat-n">2</span>' in idx
       and '<span aria-hidden="true">🔭</span>라이브 뷰' not in idx
       and '<span aria-hidden="true">📅</span>천문 캘린더' not in idx
       and '버튼 &amp; 제스처 조작 사전 <small>라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9</small>' in idx
       and '라이브 19 · 지도 7 · 달력 2 · 공통 9' not in idx, '')
    ok('A9 단일 파일판에도 같은 내용', "mypage: '마이페이지'" in single
       and '「오늘 밤」에서 바꿀 수 있습니다' in single
       and '라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9' in single
       and '이 사이트 「오늘 밤」' in single and "APP_PATCH = '103'" in single, '')
    ok('A10 README 첫 절이 v3.193', readme.lstrip().startswith('## 2026-12-18 18시') and '「v3.193」' in readme[:2500],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.193' % f, '>PARALLAX v3.193</p>' in html)
    ok('A12 가이드 링크 셋 — #today 둘 · #plan 하나 (문구만 바뀜)',
       idx.count('<a href="#today">「오늘 밤」</a>') == 2 and '<a href="#plan">관측 로그</a>' in idx, '')


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)

    # B1 — 피드백 「참고할 상황」 자동 채움 (20화면)
    got = {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650)
        got[st] = pg.evaluate(r"""() => { const c = document.getElementById('fbContext'); if (!c) return '(none)';
            c.value = ''; try { window.Feedback.open(); } catch (e) { return 'ERR ' + e; }
            const t = c.value; try { window.Feedback.close(true); } catch (e) {}
            return t; }""")
    bad = {k: v for k, v in got.items() if v != WANT[k]}
    ok('B1 피드백 「참고할 상황」 20화면 모두 제 이름 (첫 화면 화면 0 · 옛 이름 0)',
       not bad and got['mypage'] == '마이페이지 화면' and got['manual'] == '사용 설명서 화면'
       and got['board'] == '커뮤니티 화면' and got['plan'] == '관측 계획 화면'
       and got['lab'] == '촬영 · 광학 계산기 화면' and got['news'] == '우주 소식 · 자료 화면', bad)
    ok('B2 피드백 — 「첫 화면 화면」·옛 이름 없음', all(v not in ('첫 화면 화면', '체크리스트 화면', '계산기 화면', '우주·천문 뉴스 화면') for v in got.values()),
       sorted(set(got.values())))
    ok('B3 피드백 창을 열어도 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B4–B6 — 초보자 가이드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => { const v = document.getElementById('guide'); const t = v.innerText.replace(/\s+/g, ' ');
      const steps = [...v.querySelectorAll('.step p a')].map(a => ({t: a.innerText, h: a.getAttribute('href')}));
      return JSON.stringify({ dash: (t.match(/대시보드/g) || []).length, steps,
        s1: v.querySelector('.step p').innerText.replace(/\s+/g, ' ').slice(0, 60),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }); }"""))
    ok('B4 초보자 가이드 — 「대시보드」 0 · 「오늘 밤」 링크 2 (→ #today) · 관측 로그 1 (→ #plan)',
       d['dash'] == 0 and [(x['t'], x['h']) for x in d['steps']] ==
       [('「오늘 밤」', '#today'), ('「오늘 밤」', '#today'), ('관측 로그', '#plan')], d['steps'])
    ok('B5 가이드 1단계 문장 — 「「오늘 밤」에서 확인하세요」 · 넘침 0',
       d['s1'].startswith('오늘 일몰과 천문박명이 끝나는 시각을 「오늘 밤」에서 확인하세요') and d['over'] == 0, d['s1'])
    # 링크를 실제로 누르면 「오늘 밤」이 열린다
    pg.evaluate("() => { const a = document.querySelector('#guide .step p a'); if (a) a.click(); }")
    pg.wait_for_timeout(700)
    r = pg.evaluate("""() => { const s = document.querySelector('section[data-view="today"]');
      return {hash: location.hash, vis: s ? !s.hidden : null}; }""")
    ok('B6 가이드 「오늘 밤」 링크를 누르면 「오늘 밤」 화면이 열린다',
       r['hash'] == '#today' and r['vis'] is True, r)
    errs.clear()
    ctx.close()

    # B7 — 관측 체크리스트
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => { const t = document.getElementById('plan').innerText.replace(/\s+/g, ' ');
      const m = t.match(/일몰·천문박명 시각 확인[^ ]*[^·]{0,20}/);
      return JSON.stringify({ m: m ? m[0].trim() : '', dash: /대시보드/.test(t),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }); }"""))
    ok('B7 관측 체크리스트 — 「일몰·천문박명 시각 확인 (이 사이트 「오늘 밤」)」 · 대시보드 0',
       '일몰·천문박명 시각 확인 (이 사이트 「오늘 밤」)' in d['m'] and not d['dash'] and d['over'] == 0, d)
    errs.clear()
    ctx.close()

    # B8–B9 — 마이페이지 관측지 안내
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => { const s = [...document.querySelectorAll('#mpActivity small, #mypage small')]
        .find(e => /바꿀 수 있습니다/.test(e.innerText));
      return JSON.stringify({ t: s ? s.innerText : '', w: s ? Math.round(s.getBoundingClientRect().width) : 0,
        sw: s ? s.scrollWidth : 0, cw: s ? s.clientWidth : 0,
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }); }"""))
    ok('B8 마이페이지 관측지 — 「「오늘 밤」에서 바꿀 수 있습니다」 (더보기 없음 · 잘림 0)',
       d['t'] == '「오늘 밤」에서 바꿀 수 있습니다' and d['sw'] <= d['cw'] and d['over'] == 0, d)
    ok('B9 마이페이지 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # B10–B11 — 사용 설명서 조작 사전 머리글
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    d = json.loads(pg.evaluate(r"""() => { const hs = [...document.querySelectorAll('#manual .mn-h')]; const s = hs[3] ? hs[3].querySelector('small') : null;
      return JSON.stringify({ sub: s ? s.innerText : '', sh: s ? Math.round(s.getBoundingClientRect().height) : 0,
        heads: [...document.querySelectorAll('#manual .op-cat-head')].map(e => e.innerText.replace(/\s+/g, ' ').trim()),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }); }"""))
    ok('B10 조작 사전 머리글 — 「🔭 라이브 하늘 19」 · 「📅 관측 일정 2」 (옛 이름 0)',
       d['heads'] == ['🔭 라이브 하늘 19', '🗺️ 전천 지도 7', '📅 관측 일정 2', '✨ 공통 · 편의 9'], d['heads'])
    ok('B11 조작 사전 부제 — 「라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9」 · 한 줄 15px · 넘침 0',
       d['sub'] == '라이브 하늘 19 · 전천 지도 7 · 관측 일정 2 · 공통 9' and d['sh'] == 15 and d['over'] == 0, d)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 폭별 전수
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
        ok('C %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- F. 요약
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
            part_390(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
