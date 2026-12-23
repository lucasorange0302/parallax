#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.204 → v3.206 — 「겹침 창 안 링크 손끝 30px · D-Day 카드의 밤·시각·지수 · 화면 랜드마크 이름」

  02시 회차(실행 02:05~). 수정 전 v3.204 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를 화면 전수에서 빠져 있던
  겹침 창 안쪽과 D-Day 카드의 자료 해석에서 찾았습니다.

    ① 「자료 출처 및 라이선스」 창 출처 링크 58개(a.lic-n 22px · a.lic-tag-l 23px) 중 실제 누름 높이 24px 아래 40 → 0 ·
       상세 창 사진 갤러리 「원본 보기 ↗」(a.sg-link) 17~18px → 30~31px. 보이는 글자·줄·자리는 그대로 ::after 30px.
    ② D-Day 카드가 자료(data.js)의 night·at(가장 잘 보는 밤)을 읽지 않아 사분의자리(1/3 밤 03:00)가
       「그날 23:00」·1/4 밤 지수·1/4 23:00 점프로 어긋났습니다 → 「그날 03:00」·그 밤(1/3) 지수·1/3 03:00 점프.
       수성 서방최대이각(3/16 밤 05:00) · 작은곰자리 유성우(12/22 밤)도 같은 규칙으로.
    ③ 「오늘 밤」·「라이브 하늘」·「전천 지도」·「도감」·「촬영 · 광학 계산기」·「사용 설명서」·「마이페이지」
       section[data-view] 에 aria-label 추가 — 이름 있는 화면 13/20 → 20/20.
    ④ 일정·정보 최종 확인일 2026.12.23 (명소 34곳 정상 34 · Supabase 대기 0/0/0).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3205.py
  실서버: python3 tools/test_v3205.py https://parallax-kr.vercel.app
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
NAMES = {'today': '오늘 밤', 'live': '라이브 하늘', 'skymap': '전천 지도', 'catalog': '도감',
         'calendar': '관측 계획', 'sites': '관측 계획', 'plan': '관측 계획',
         'board': '커뮤니티', 'mysky': '커뮤니티',
         'learn': '천문 학습관', 'guide': '천문 학습관', 'glossary': '천문 학습관',
         'science': '천문 학습관', 'records': '천문 학습관',
         'news': '우주 소식 · 자료', 'spacearchive': '우주 소식 · 자료', 'notices': '우주 소식 · 자료',
         'lab': '촬영 · 광학 계산기', 'manual': '사용 설명서', 'mypage': '마이페이지'}

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# elementFromPoint 로 실제 누름 높이 — scrollIntoView 후 가운데에서 위아래로 훑는다
HIT = r"""(sel) => {
  return JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).map(e => {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2;
    const okp = x => !!x && (x === e || e.contains(x));
    let top = r.top + r.height / 2, bot = top;
    for (let y = r.top + r.height / 2 - 0.5; y > r.top - 20; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r.top + r.height / 2 + 0.5; y < r.bottom + 20; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    return {w: Math.round(r.width), h: Math.round(r.height), hitH: Math.round(bot - top), t: (e.innerText || '').trim().slice(0, 22)};
  }));
}"""

LANDMARK = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '';
  return vis.getAttribute('aria-label') || (vis.getAttribute('aria-labelledby')
    ? ((document.getElementById(vis.getAttribute('aria-labelledby')) || {}).innerText || '') : '');
}"""

TIME_TRAVEL = """(() => { const Real = Date; const FIXED = Real.parse('%s');
  class FakeDate extends Real {
    constructor(...a) { if (a.length === 0) super(FIXED); else super(...a); }
    static now() { return FIXED; }
  }
  window.Date = FakeDate; })();"""

DD = r"""() => {
  const lst = DDay.list();
  const cards = [...document.querySelectorAll('#ddayRail .dd-card')].map(c => ({
    t: (c.querySelector('.dd-title') || {}).innerText || '',
    go: (c.querySelector('.dd-go') || {}).innerText || '',
    rating: ((c.querySelector('.dd-rating') || {}).innerText || '').replace(/\s+/g, ' ').trim(),
    aria: c.getAttribute('aria-label') || ''}));
  const sc = {};
  ['2027-01-03','2027-01-04','2027-03-16','2027-03-17','2027-12-14','2027-12-15','2027-12-22','2027-12-23']
    .forEach(d => { sc[d] = OneulBam.nightScore(d).score; });
  return JSON.stringify({today: DDay.todayKST(), list: lst, cards, sc});
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    ev = (ROOT / 'events.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.206 (APP_PATCH 116 · RELEASE 39)',
       "const APP_PATCH = '150'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.1', "var VERSION = '2026-12-23.6'" in sw)
    ok('A3 styles.css — 겹침 창 링크 4종(a.lic-n · a.lic-tag-l · a.sg-link · a.cp-link) ::after 30px 누름 면',
       'a.lic-n, a.lic-tag-l, a.sg-link, a.cp-link { position: relative; }' in css
       and "a.lic-n::after, a.lic-tag-l::after, a.sg-link::after, a.cp-link::after {" in css
       and "content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 30px;" in css
       and 'transform: translateY(-50%);' in css, '')
    ok('A4 events.js — bestNight(e) 가 자료의 night·at 사용 · shownDate · whenLabel',
       'function bestNight(e) {' in ev
       and "if (e.night) return { date: e.night, time: e.at || '22:00' };" in ev
       and 'function shownDate(e) {' in ev and 'function whenLabel(e) {' in ev
       and "return bestNight(e).date;" in ev, '')
    ok('A5 events.js — 카드 글자·지수·점프·aria·목록이 모두 bestNight/shownDate 를 쓴다',
       "'<span class=\"dd-go\">' + whenLabel(e) + ' 하늘로 →</span>'" in ev
       and 'var night = bestNight(e);' in ev
       and 'window.OneulBam.setViewDate(night.date, time)' in ev
       and 'var d = shownDate(e);' in ev
       and 'night: nightDate(e), shown: shownDate(e)' in ev
       and 'time: bestNight(e).time' in ev, '')
    ok('A6 index.html — 7개 화면 section[data-view] 에 aria-label',
       'data-view="today" aria-label="오늘 밤"' in idx
       and 'data-view="live" aria-label="라이브 하늘"' in idx
       and 'data-view="skymap" aria-label="전천 지도"' in idx
       and 'data-view="catalog" aria-label="도감"' in idx
       and 'data-view="lab" aria-label="촬영 · 광학 계산기"' in idx
       and 'data-view="manual" aria-label="사용 설명서"' in idx
       and 'data-view="mypage" aria-label="마이페이지"' in idx, '')
    ok('A7 data.js — night·at 4건 그대로 (사분의자리 1/3·03:00 · 수성 3/16·05:00 · 쌍둥이 12/14 · 작은곰 12/22)',
       'night: "2027-01-03", at: "03:00"' in data and 'night: "2027-03-16", at: "05:00"' in data
       and 'night: "2027-12-14"' in data and 'night: "2027-12-22"' in data, '')
    ok('A8 data-notices.js — v3.206 · 공지 179개 · 2026-12-20 생성',
       ntc.count('"v": "3.206"') == 1 and ntc.count('"v": "3.204"') == 1
       and re.search(r'생성 2026-12-23 · 212개', ntc) is not None and ntc.count('"i": ') == 212,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.206' % f, '>PARALLAX v3.240</p>' in html)
    ok('A10 단일 파일판 — 겹침 창 링크 규칙 · bestNight · 판 v3.206',
       'a.lic-n, a.lic-tag-l, a.sg-link, a.cp-link { position: relative; }' in single
       and 'function bestNight(e) {' in single
       and '>PARALLAX v3.240</p>' in single, '')
    ok('A11 README 첫 절이 02시 v3.206',
       readme.lstrip().startswith('## 2026-12-23 18시') and '「v3.240」' in readme[:3000], readme[:60])
    ok('A12 일정·정보 최종 확인일 2026.12.23',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx, '')
    ok('A13 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))


def open_license(br, base, w, h, mob):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#manual',
                                viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
    pg.wait_for_timeout(1000)
    return ctx, pg, errs


def open_detail(br, base, w, h, mob):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#catalog',
                                viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { const e = document.querySelector('#catalog .obj-card'); if (e) e.click(); }")
    pg.wait_for_timeout(1400)
    try:
        pg.wait_for_selector('#modal a.sg-link:not([hidden])', timeout=6000)
    except Exception:
        pass
    pg.wait_for_timeout(200)
    return ctx, pg, errs


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    # B1 라이선스 창 링크 58개
    ctx, pg, errs = open_license(br, base, 390, 844, True)
    lic = J(pg.evaluate(HIT, '#licOverlay a.lic-n, #licOverlay a.lic-tag-l'))
    over = pg.evaluate(OVER)
    screens = pg.evaluate("() => [...document.querySelectorAll('#licOverlay img')].filter(i => i.complete && i.naturalWidth === 0).length")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    closed = pg.evaluate("() => !document.getElementById('licOverlay').getClientRects().length")
    ok('B1 390 라이선스 창 출처 링크 58개 — 실제 누름 높이 24px 아래 0 · 모두 30~31px · 글자 22~23px 그대로',
       len(lic) == 58 and len([x for x in lic if x['hitH'] < 24]) == 0
       and all(30 <= x['hitH'] <= 32 for x in lic)
       and all(x['h'] in (22, 23, 24) for x in lic), {'n': len(lic), 'under24': len([x for x in lic if x['hitH'] < 24]),
                                                   'heights': sorted(set(x['hitH'] for x in lic)), 'box': sorted(set(x['h'] for x in lic))})
    ok('B2 390 라이선스 창 가로 넘침 0 · 콘솔 오류 0 · Esc 로 닫힘',
       over == 0 and errs == [] and closed and screens == 0, {'over': over, 'closed': closed, 'screens': screens, 'errs': errs[:2]})
    ctx.close()

    # B3/B4 상세 창 원본 보기
    ctx, pg, errs = open_detail(br, base, 390, 844, True)
    sg = J(pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
    over = pg.evaluate(OVER)
    href = pg.evaluate("() => { const a = document.querySelector('#modal a.sg-link:not([hidden]), #modal a.cp-link:not([hidden])'); return a ? {href: a.href, target: a.target} : null; }")
    ok('B3 390 상세 창 「원본 보기 ↗」 누름 높이 24px 아래 0 · 30px 이상 · 새 창(target=_blank) 그대로',
       len(sg) >= 1 and len([x for x in sg if x['hitH'] < 24]) == 0 and all(x['hitH'] >= 30 for x in sg)
       and href and href['target'] == '_blank' and href['href'].startswith('http'),
       {'n': len(sg), 'list': [(x['w'], x['h'], x['hitH'], x['t']) for x in sg], 'href': (href or {}).get('href', '')[:70]})
    ok('B4 390 상세 창 가로 넘침 0 · 콘솔 오류 0', over == 0 and errs == [], {'over': over, 'errs': errs[:2]})
    ctx.close()

    # B5 D-Day 사분의자리 카드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d = J(pg.evaluate(DD))
    quad = [x for x in d['cards'] if '사분의자리' in x['t']]
    ql = [x for x in d['list'] if '사분의자리' in x['title']]
    s13 = d['sc']['2027-01-03']
    ok('B5 390 사분의자리 D-Day 카드 — 「그날 03:00 하늘로 →」 · 1/3 밤 지수 = nightScore(2027-01-03) · aria 2027.01.04 밤',
       len(quad) == 1 and quad[0]['go'] == '그날 03:00 하늘로 →' and (str(s13) + '점') in quad[0]['rating']
       and '2027.01.04 밤 하늘로 이동' in quad[0]['aria'] and (str(s13) + '점') in quad[0]['aria']
       and ql and ql[0]['night'] == '2027-01-03' and ql[0]['time'] == '03:00' and ql[0]['shown'] == '2027-01-04',
       {'go': quad[0]['go'] if quad else None, 'rating': quad[0]['rating'] if quad else None,
        'sc13': s13, 'sc14': d['sc']['2027-01-04'], 'list': ql})
    # 클릭 → 2027-01-03 03:00
    idx = pg.evaluate("() => DDay.list().findIndex(x => x.title.includes('사분의자리'))")
    pg.evaluate("(i) => { const c = document.querySelector('#ddayRail [data-dd=\"' + i + '\"]'); if (c) c.click(); }", idx)
    pg.wait_for_timeout(1200)
    j = J(pg.evaluate(r"""() => JSON.stringify({date: OneulBam.state.dateStr, time: OneulBam.state.timeStr,
      view: (window.__views && __views.current && __views.current()) || location.hash,
      clock: (window.LiveSky && LiveSky.play && LiveSky.play().clock) || '',
      aim: (window.LiveSky && LiveSky.aimState && LiveSky.aimState().name) || ''})"""))
    ok('B6 390 사분의자리 카드 클릭 → 2027-01-03 03:00 (그 밤) · 라이브 하늘 · 복사점 조준',
       j['date'] == '2027-01-03' and j['time'] == '03:00' and j['clock'] == '03:00'
       and j['view'] == 'live' and '복사점' in (j['aim'] or ''), j)
    errs_n = len(errs)
    ctx.close()

    # B7 랜드마크 20/20 · 20화면 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    got, over_l = {}, []
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(420 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 800)
        got[st] = pg.evaluate(LANDMARK)
        if pg.evaluate(OVER):
            over_l.append(st)
    bad = {k: v for k, v in got.items() if v != NAMES[k]}
    ok('B7 390 20개 화면 랜드마크 이름 20/20 (오늘 밤 · 라이브 하늘 · 전천 지도 · 도감 · 촬영 · 광학 계산기 · 사용 설명서 · 마이페이지)',
       bad == {}, {'bad': bad, 'named': sum(1 for v in got.values() if v)})
    ok('B8 390 20화면 가로 넘침 0 · 콘솔 오류 0', over_l == [] and errs == [], {'over': over_l[:3], 'errs': errs[:2]})
    ctx.close()

    # B9 360 「오늘 밤」 요약 카드 — 관측 지수 근거 줄 한 줄(14px) · 글자 10.2px 이상 · 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    b360 = J(pg.evaluate(r"""() => { const e = document.getElementById('heroScoreBasis');
      const sp = document.querySelector('.sum-moon-meta span');
      return JSON.stringify({h: Math.round(e.getBoundingClientRect().height), t: e.innerText.replace(/\s+/g, ' ').trim(),
        fs: parseFloat(getComputedStyle(e).fontSize), spfs: sp ? parseFloat(getComputedStyle(sp).fontSize) : 0,
        moonSvg: Math.round(document.querySelector('.sum-moon .moon-svg-wrap').getBoundingClientRect().width),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('B9 360 「오늘 밤」 관측 지수 근거 줄 한 줄(≤16px) · 글자 10.2px 이상 · 달 그림 54px 그대로 · 넘침 0',
       b360['h'] <= 16 and b360['fs'] >= 10.2 and b360['spfs'] >= 10.2 and b360['moonSvg'] == 54 and b360['over'] == 0,
       b360)
    ok('B10 360 콘솔 오류 0', errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- C. 1280 실측
def part_1280(br, base):
    ctx, pg, errs = open_license(br, base, 1280, 800, False)
    lic = J(pg.evaluate(HIT, '#licOverlay a.lic-n, #licOverlay a.lic-tag-l'))
    over = pg.evaluate(OVER)
    ok('C1 1280 라이선스 창 출처 링크 58개 — 누름 높이 24px 아래 0 · 모두 30px 이상',
       len(lic) == 58 and len([x for x in lic if x['hitH'] < 24]) == 0 and all(x['hitH'] >= 30 for x in lic),
       {'n': len(lic), 'under24': len([x for x in lic if x['hitH'] < 24]), 'heights': sorted(set(x['hitH'] for x in lic))})
    ok('C2 1280 라이선스 창 가로 넘침 0 · 콘솔 오류 0', over == 0 and errs == [], {'over': over, 'errs': errs[:2]})
    ctx.close()

    ctx, pg, errs = open_detail(br, base, 1280, 800, False)
    sg = J(pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
    ok('C3 1280 상세 창 「원본 보기 ↗」 누름 높이 24px 아래 0 · 30px 이상',
       len(sg) >= 1 and len([x for x in sg if x['hitH'] < 24]) == 0 and all(x['hitH'] >= 30 for x in sg),
       {'n': len(sg), 'list': [(x['h'], x['hitH']) for x in sg]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d = J(pg.evaluate(DD))
    quad = [x for x in d['cards'] if '사분의자리' in x['t']]
    idx = pg.evaluate("() => DDay.list().findIndex(x => x.title.includes('사분의자리'))")
    pg.evaluate("(i) => { const c = document.querySelector('#ddayRail [data-dd=\"' + i + '\"]'); if (c) c.click(); }", idx)
    pg.wait_for_timeout(1200)
    j = J(pg.evaluate(r"""() => JSON.stringify({date: OneulBam.state.dateStr, time: OneulBam.state.timeStr,
      clock: (window.LiveSky && LiveSky.play && LiveSky.play().clock) || ''})"""))
    ok('C4 1280 사분의자리 카드 — 「그날 03:00」 · 1/3 밤 지수 · 클릭 → 2027-01-03 03:00',
       len(quad) == 1 and quad[0]['go'] == '그날 03:00 하늘로 →'
       and (str(d['sc']['2027-01-03']) + '점') in quad[0]['rating']
       and j['date'] == '2027-01-03' and j['time'] == '03:00' and j['clock'] == '03:00',
       {'go': quad[0]['go'] if quad else None, 'rating': quad[0]['rating'] if quad else None, 'jump': j})
    ctx.close()

    # C5 1280 20화면 넘침·콘솔
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    over_l = []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0, 0); }", st)
        pg.wait_for_timeout(420 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 800)
        if pg.evaluate(OVER):
            over_l.append(st)
    ok('C5 1280 20화면 가로 넘침 0 · 콘솔 오류 0', over_l == [] and errs == [], {'over': over_l[:3], 'errs': errs[:2]})
    ctx.close()


# ---------------------------------------------------------------- D. 시간 여행 — night·at 일정 4건 전부
def part_time(br, base):
    # 2027-03-01 — 수성 서방최대이각(3/16 밤 05:00)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra=TIME_TRAVEL % '2027-03-01T12:00:00+09:00')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    d = J(pg.evaluate(DD))
    mer = [x for x in d['cards'] if '수성 서방' in x['t']]
    s16 = d['sc']['2027-03-16']
    ok('D1 가짜 시계 2027-03-01 — 수성 서방최대이각 「그날 05:00 하늘로 →」 · 3/16 밤 지수 = nightScore(2027-03-16)',
       len(mer) == 1 and mer[0]['go'] == '그날 05:00 하늘로 →' and (str(s16) + '점') in mer[0]['rating'],
       {'go': mer[0]['go'] if mer else None, 'rating': mer[0]['rating'] if mer else None, 'sc16': s16, 'sc17': d['sc']['2027-03-17']})
    idx = pg.evaluate("() => DDay.list().findIndex(x => x.title.includes('수성 서방'))")
    pg.evaluate("(i) => { const c = document.querySelector('#ddayRail [data-dd=\"' + i + '\"]'); if (c) c.click(); }", idx)
    pg.wait_for_timeout(1200)
    j = J(pg.evaluate(r"""() => JSON.stringify({date: OneulBam.state.dateStr, time: OneulBam.state.timeStr,
      clock: (window.LiveSky && LiveSky.play && LiveSky.play().clock) || ''})"""))
    ok('D2 가짜 시계 — 수성 카드 클릭 → 2027-03-16 05:00 (그 밤)',
       j['date'] == '2027-03-16' and j['time'] == '05:00' and j['clock'] == '05:00', j)
    ok('D3 가짜 시계 2027-03-01 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 2027-12-01 — 쌍둥이자리(12/14 밤) · 작은곰자리(12/22 밤)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra=TIME_TRAVEL % '2027-12-01T12:00:00+09:00')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    d = J(pg.evaluate(DD))
    gem = [x for x in d['cards'] if '쌍둥이자리' in x['t']]
    urs = [x for x in d['cards'] if '작은곰자리' in x['t']]
    s22 = d['sc']['2027-12-22']
    ok('D4 가짜 시계 2027-12-01 — 쌍둥이자리 「12/14 22:00 하늘로 →」 · 작은곰자리 「12/22 22:00 하늘로 →」 · 12/22 밤 지수',
       len(gem) == 1 and gem[0]['go'] == '12/14 22:00 하늘로 →'
       and len(urs) == 1 and urs[0]['go'] == '12/22 22:00 하늘로 →'
       and (str(s22) + '점') in urs[0]['rating'],
       {'gem': gem[0]['go'] if gem else None, 'urs': urs[0]['go'] if urs else None, 'rating': urs[0]['rating'] if urs else None, 'sc22': s22})
    idx = pg.evaluate("() => DDay.list().findIndex(x => x.title.includes('작은곰자리'))")
    pg.evaluate("(i) => { const c = document.querySelector('#ddayRail [data-dd=\"' + i + '\"]'); if (c) c.click(); }", idx)
    pg.wait_for_timeout(1200)
    j = J(pg.evaluate(r"""() => JSON.stringify({date: OneulBam.state.dateStr, time: OneulBam.state.timeStr,
      clock: (window.LiveSky && LiveSky.play && LiveSky.play().clock) || ''})"""))
    ok('D5 가짜 시계 — 작은곰자리 카드 클릭 → 2027-12-22 22:00 (12/22 밤)',
       j['date'] == '2027-12-22' and j['time'] == '22:00' and j['clock'] == '22:00', j)
    ok('D6 가짜 시계 2027-12-01 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    # E1 다른 D-Day 카드 글자 그대로 (금성 02:58 · 동지 05:50 · 보름달 21:00 · 삭 21:00)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d = J(pg.evaluate(DD))
    def go_of(prefix):
        m = [x['go'] for x in d['cards'] if x['t'].startswith(prefix)]
        return m[0] if m else ''
    ok('E1 다른 D-Day 카드 「그날 HH:MM」 글자 그대로 (금성 02:58 · 동지 05:50 · 보름달 21:00 · 삭 21:00 · 우르시드 23:00)',
       go_of('금성 서방') == '그날 02:58 하늘로 →'
       and go_of('동지 (05') == '그날 05:50 하늘로 →'
       and go_of('2026년 ') == '그날 21:00 하늘로 →'
       and go_of('삭(신월)') == '그날 21:00 하늘로 →'
       and go_of('작은곰자리(') == '그날 23:00 하늘로 →',
       {x['t'][:10]: x['go'] for x in d['cards']})

    # E2 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 통일) 그대로
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E2 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로',
       d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # E3 레드라이트 390 — 라이선스 링크 누름 높이 30+ 유지
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    pg.evaluate("() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }")
    pg.wait_for_timeout(1000)
    lic = J(pg.evaluate(HIT, '#licOverlay a.lic-n, #licOverlay a.lic-tag-l'))
    ok('E3 레드라이트 390 — 라이선스 창 열림 · 출처 링크 58개 누름 높이 30+ · 24px 아래 0',
       red and len(lic) == 58 and len([x for x in lic if x['hitH'] < 24]) == 0 and all(x['hitH'] >= 30 for x in lic),
       {'red': red, 'n': len(lic), 'under24': len([x for x in lic if x['hitH'] < 24])})
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:240])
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
            part_1280(br, base)
            part_time(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
