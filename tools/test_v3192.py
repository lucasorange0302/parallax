#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.191 → v3.192 — 「이름은 한 꼴로, 날짜·범위는 끝까지 한 꼴로」

  16시 회차. 수정 전 v3.191 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 타이포그래피·정보 위계, ② 안내·문구를
  **같은 화면의 두 이름과, 끝까지 가지 않은 날짜·범위 한 꼴**에서 찾았습니다.

    ① 한 화면에 이름이 여럿 — 계산기/촬영·광학 계산기/촬영 · 계산 랩 → 「촬영 · 광학 계산기」
       우주 최고 기록관/천체 기록관 → 「우주 기록관」 · NASA 자료관/우주 자료관 → 「우주 자료관」
       우주 뉴스/우주 · 천문 뉴스 → 「천문 뉴스」 · 준비와 기록 → 「준비 · 기록」
       (사이드 레일 · 더보기 · 사용 설명서 · 기능 찾기 · 화면 머리글이 같은 이름·같은 한 줄 설명)
    ② 날짜 한 꼴이 못 미친 곳 — 도감·라이브 사진 출처 「(2017-12-08)」 → 「(2017.12.08)」
       관측 로그·기록 사진 캡션 · D-Day 이동 안내 · 달력 월식 안내 상자 「2/21」 → 「2027.02.21」
    ③ 마이페이지 「위 「내 사진」」 → 아래 「📸 내 사진」 (그 탭은 요약 아래에 있음)
    ④ 관측 명소 운영시간의 시각 범위 「18:10~01:30」 → 「18:10–01:30」 (29곳 → 0, 「화~일」은 그대로)
    ⑤ 달력 요약 — 「— 일정 예시」 뒤에 붙어 한 목록처럼 읽히던 예보 문장을 앞으로
    · 값·계산·배치·자료(data.js·ISO 날짜)는 그대로

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3192.py
  실서버: python3 tools/test_v3192.py https://parallax-kr.vercel.app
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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    ev = (ROOT / 'events.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    find = (ROOT / 'sitefind.js').read_text(encoding='utf-8')
    myp = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    pui = (ROOT / 'photo-ui.js').read_text(encoding='utf-8')
    gal = (ROOT / 'gallery.js').read_text(encoding='utf-8')
    cph = (ROOT / 'catalog-photos.js').read_text(encoding='utf-8')
    psets = (ROOT / 'photo-sets.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 시각 범위 줄표 도우미 dashClock', "window.pxDashClock = dashClock" in app
       and r"(\d{1,2}:\d{2})~(\d{1,2}:\d{2})" in app and "'$1–$2'" in app, '')
    ok('A4 사진 출처 날짜 — photo-ui.js·gallery.js 가 pxDotted 를 씀',
       "window.pxDotted ? window.pxDotted(e.date) : e.date" in pui
       and 'function pdot(s) { return window.pxDotted ? window.pxDotted(s) : s; }' in gal
       and gal.count('pdot(') >= 4, gal.count('pdot('))
    ok('A5 관측 로그·기록 사진 캡션 날짜도 dotted', "esc(dotted(l.date))" in app
       and "const head = [dotted(l.date), l.place, l.target]" in app, '')
    ok('A6 D-Day 이동 안내 날짜도 pxDotted', "window.pxDotted ? window.pxDotted(d) : d" in ev
       and "var d = shownDate(e);" in ev and "var shown = shownDate(e);" in ev
       and "'하늘 시각을 ' + e.date" not in ev, '')
    ok('A7 달력 월식 안내 상자 — 날짜를 2027.02.21 꼴로',
       '2027.02.21 08:13(한국 일출 이후·달 진 뒤), 2027.07.19 01:03' in idx
       and '2027.08.17 16:14(한낮)' in idx and ' 2/21 08:13' not in idx, '')
    ok('A8 마이페이지 — 아래 「📸 내 사진」', "공유한 사진은 아래 「📸 내 사진」에 모입니다" in myp
       and '위 「내 사진」' not in myp, '')
    ok('A9 계산기 화면 이름 — 촬영 · 광학 계산기 하나로 (더보기·설명서·사이드 레일·기능 찾기·머리글)',
       '<b>촬영 · 광학 계산기</b><small>노출 · 화각 · 배율 · 한계등급</small>' in idx
       and '<b>촬영·광학 계산기</b>' not in idx
       and '>촬영 · 계산 랩</p>' not in idx and '<p class="eyebrow">촬영 · 광학 계산기</p>' in idx
       and "lab: ['🧮', '촬영 · 광학 계산기', '노출 · 화각 · 배율 · 한계등급']" in views
       and '노출 미리보기 · 화각' not in idx and '노출 · NPF · 화각' not in find, '')
    ok('A10 기록관 화면 이름 — 우주 기록관 하나로', '<p class="eyebrow">🏆 우주 기록관</p>' in idx
       and '우주 최고 기록관' not in idx.replace('우주 최고 기록관 신설', '')
       and "<b>우주 기록관</b><small>제일 큰 블랙홀" in idx
       and "{ i: '🏆', t: '우주 기록관'" in find and '천체 기록관' not in find, '')
    ok('A11 우주 자료관 이름 하나로 — NASA 자료관 → 우주 자료관',
       '뉴스 · 우주 자료관 · 공지사항' in idx and 'NASA 자료관' not in idx
       and '천문 뉴스 · 우주 자료관 · 공지사항' in idx
       and "'뉴스 · 우주 자료관 · 공지'" in views
       and "{ i: '🛰️', t: '우주 자료관'" in find and 'NASA 자료관' not in find, '')
    ok('A12 천문 뉴스 이름 하나로 — 우주 · 천문 뉴스 / 우주 뉴스 → 천문 뉴스',
       '<p class="eyebrow">천문 뉴스</p>' in idx and '우주 · 천문 뉴스' not in idx
       and "{ i: '📰', t: '천문 뉴스'" in find, '')
    ok('A13 준비 · 기록 — 준비와 기록 → 준비 · 기록', '<p class="eyebrow">준비 · 기록</p>' in idx
       and '준비와 기록' not in idx, '')
    ok('A14 달력 요약 — 예보 문장이 일정 예시 앞으로', app.find("parts.push('<span class=\"skc-wxn\">'")
       < app.find("parts.push('천문 일정 <b>'") and app.find("parts.push('천문 일정 <b>'") > 0
       and 'parts.join(\' · \') + \' · <span class="skc-wxn">\'' not in app, '')
    ok('A15 명소 카드·지도 카드가 dashClock 을 씀', 'esc(dashClock(s.hours))' in app
       and 'esc(dashClock(s.warn))' in app and 'dck(s.hours)' in km and 'window.pxDashClock' in km, '')
    ok('A16 단일 파일판에도 같은 내용', 'window.pxDashClock = dashClock' in single
       and '2027.02.21 08:13' in single and '<b>촬영 · 광학 계산기</b>' in single
       and '공유한 사진은 아래 「📸 내 사진」에 모입니다' in single
       and "APP_PATCH = '125'" in single, '')
    ok('A17 자료는 그대로 — 「18:10~01:30」·ISO 날짜 「2017-12-08」', "18:10~01:30" in data
       and "date: '2017-12-08'" in cph and '"date": "2017-12-08"' in psets, '')
    ok('A18 README 첫 절이 v3.198', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A19 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)


# ---------------------------------------------------------------- B. 390 실측
SITES_JS = r"""() => {
  const t = document.getElementById('siteGrid').innerText;
  return JSON.stringify({
    cards: document.querySelectorAll('#siteGrid .site-card').length,
    tildeClock: (t.match(/\d{1,2}:\d{2}\s*~\s*\d{1,2}:\d{2}/g) || []),
    dashClock: (t.match(/\d{1,2}:\d{2}[–-]\d{1,2}:\d{2}/g) || []).slice(0, 6),
    proseTilde: (t.match(/화~일|10~3월|4~9월/g) || []).length,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""

LUNAR_JS = r"""() => {
  const n = document.querySelector('.lunar-note'); const t = n.innerText.replace(/\s+/g, ' ');
  return JSON.stringify({ md: (t.match(/\b\d{1,2}\/\d{1,2}\b/g) || []),
    dotted: (t.match(/\d{4}\.\d{2}\.\d{2}/g) || []), snip: t.slice(0, 170),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""

NOTE_JS = r"""() => {
  const n = document.getElementById('skcNote'); const t = n.innerText.replace(/\s+/g, ' ');
  return JSON.stringify({ t, order: [t.indexOf('구름·강수 예보 반영'), t.indexOf('천문 일정'), t.indexOf(' — ')] });
}"""

MP_JS = r"""() => {
  const s = [...document.querySelectorAll('#mpActivity small')].find(e => /내 사진/.test(e.innerText));
  return JSON.stringify({ t: s ? s.innerText : '', boxW: s ? Math.round(s.getBoundingClientRect().width) : 0,
    sw: s ? s.scrollWidth : 0, cw: s ? s.clientWidth : 0,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""


def part_390(br, base):
    # 사이트
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    d = json.loads(pg.evaluate(SITES_JS))
    ok('B1 명소 34장 — 시각 범위 「~」 0 · 줄표(–) 29', d['cards'] == 34 and len(d['tildeClock']) == 0
       and len(d['dashClock']) >= 4 and d['over'] == 0,
       [d['cards'], d['tildeClock'][:3], d['dashClock'][:3]])
    ok('B2 시각이 아닌 범위의 「~」(화~일·10~3월)는 그대로', d['proseTilde'] >= 3, d['proseTilde'])
    ok('B3 명소 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # 달력
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    d = json.loads(pg.evaluate(LUNAR_JS))
    ok('B4 월식 안내 상자 — M/D 0 · 2027.02.21·07.19·08.17 포함', len(d['md']) == 0
       and '2027.02.21 08:13' in d['snip'] and len(d['dotted']) == 7 and d['over'] == 0,
       [d['md'], d['dotted']])
    n = json.loads(pg.evaluate(NOTE_JS))
    ok('B5 달력 요약 — 예보 문장이 일정 예시 앞 · 「—」가 줄 끝',
       n['t'].endswith('천문 일정 7개 — 쌍둥이자리 유성우 극대') and 0 <= n['order'][0] < n['order'][1]
       and n['order'][2] > n['order'][1] and '관측 좋은 날(60점 이상) 18일' in n['t']
       and '구름·강수 예보 반영 14일' in n['t'], n['t'])
    ok('B6 달력 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    # 마이페이지
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    d = json.loads(pg.evaluate(MP_JS))
    ok('B7 마이페이지 — 「아래 「📸 내 사진」에 모입니다」 (잘림·넘침 0)',
       d['t'] == '공유한 사진은 아래 「📸 내 사진」에 모입니다' and d['sw'] <= d['cw'] and d['over'] == 0, d)
    errs.clear()
    ctx.close()

    # 도감 모달 사진 출처
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    d = json.loads(pg.evaluate(r"""() => { const m=[...document.querySelectorAll('.modal')].find(x=>!x.hidden);
      const t = m ? m.innerText.replace(/\s+/g, ' ') : '';
      const cr = (t.match(/사진:[^원]{0,60}/) || [''])[0].trim();
      return JSON.stringify({ open: !!m, cr, iso: /\d{4}-\d{2}-\d{2}/.test(t) }); }"""))
    ok('B8 도감 상세 사진 출처 — (2017.12.08) · ISO 꼴 0', d['open'] and '2017.12.08' in d['cr']
       and not d['iso'], d['cr'])
    errs.clear()
    ctx.close()

    # D-Day 이동 안내
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { const c=document.querySelector('#calendar .dd-card, #ddayRailCal .dd-card'); if (c) c.click(); }")
    pg.wait_for_timeout(800)
    t = pg.evaluate("() => { const t=document.querySelector('#toast, .toast'); return t ? t.innerText : ''; }")
    ok('B9 D-Day 카드 이동 안내 — 2026.12.22 · ISO 꼴 0', '2026.12.22 05:50(KST)' in t and '2026-12-22' not in t, t)
    errs.clear()
    ctx.close()

    # 관측 로그
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.logs', JSON.stringify([{date:'2026-12-18',place:'서울',equip:'맨눈',target:'오리온',seeing:3,trans:2,result:'성공',memo:'test'}]));}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    t = pg.evaluate("() => { const e=document.querySelector('#logList .log-entry-top span'); return e ? e.innerText : ''; }")
    ok('B10 관측 로그 — 「2026.12.18 · 서울」', t.startswith('2026.12.18 · 서울') and '2026-12-18' not in t, t)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 화면 이름 · 더보기 · 기능 찾기
NAME_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  const panel = (vis && vis.querySelector('.hub-panel')) ? ([...vis.querySelectorAll('.hub-panel')].find(p => !p.hidden) || vis) : vis;
  const eb = panel ? (panel.querySelector('.eyebrow') || {innerText: ''}).innerText.trim() : '';
  const tabs = vis ? [...vis.querySelectorAll('.hub-tab .ht-txt b')].map(b => b.innerText.trim()) : [];
  return JSON.stringify({ eb, tabs });
}"""


def part_names(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(NAME_JS))
    ok('C1 계산기 머리글 「촬영 · 광학 계산기」', d['eb'] == '촬영 · 광학 계산기', d['eb'])
    pg.evaluate("() => { location.hash = '#manual'; }")
    pg.wait_for_timeout(1200)
    r = pg.evaluate(r"""() => { const rows=[...document.querySelectorAll('#manual .mn-row')].map(e=>e.innerText.replace(/\s+/g,' ').trim());
      return JSON.stringify({ lab: rows.find(x=>/광학 계산기/.test(x))||'', news: rows.find(x=>/우주 소식/.test(x))||'' }); }""")
    j = json.loads(r)
    ok('C2 사용 설명서 — 계산기 줄·소식 줄 이름과 한 줄 설명', '촬영 · 광학 계산기 노출 · 화각 · 배율 · 한계등급' in j['lab']
       and '세 탭 — 천문 뉴스 · 우주 자료관 · 공지사항' in j['news'], j)
    errs.clear()
    ctx.close()

    for h, want, tabwant in [('records', '🏆 우주 기록관', '우주 기록관'),
                             ('news', '천문 뉴스', '천문 뉴스'),
                             ('plan', '준비 · 기록', None)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#' + h, viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        if h == 'records':
            tabs = pg.evaluate("() => [...document.querySelectorAll('#hubLearn .hub-tab .ht-txt b')].map(b => b.innerText.trim())")
            ok('C3 학습관 탭 「우주 기록관」', '우주 기록관' in tabs and not any('최고' in t for t in tabs), tabs)
        if h == 'news':
            tabs = pg.evaluate("() => [...document.querySelectorAll('#hubNews .hub-tab .ht-txt b')].map(b => b.innerText.trim())")
            ok('C4 소식 허브 탭 — 천문 뉴스 · 우주 자료관', tabs == ['천문 뉴스', '우주 자료관', '공지사항'], tabs)
        d = json.loads(pg.evaluate(NAME_JS))
        if tabwant is None:
            ok('C5 준비·기록 머리글 「준비 · 기록」', d['eb'] == '준비 · 기록', d['eb'])
        elif h == 'records':
            ok('C6 기록관 머리글 「🏆 우주 기록관」', d['eb'] == '🏆 우주 기록관', d['eb'])
        elif h == 'news':
            ok('C7 뉴스 머리글 「천문 뉴스」', d['eb'] == '천문 뉴스', d['eb'])
        errs.clear()
        ctx.close()

    # 더보기 메뉴 + 기능 찾기 (390)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.click('#tabMore')
    pg.wait_for_timeout(500)
    d = json.loads(pg.evaluate(r"""() => { const items=[...document.querySelectorAll('#moreMenu .more-item')];
      const lab=items.find(e=>/광학 계산기/.test(e.innerText)); const news=items.find(e=>/우주 소식/.test(e.innerText));
      return JSON.stringify({ lab: lab?lab.innerText.replace(/\s+/g,' ').trim():'', labH: lab?Math.round(lab.getBoundingClientRect().height):0,
        news: news?news.innerText.replace(/\s+/g,' ').trim():'', newsSub: news?(news.querySelector('small')||{textContent:''}).textContent:'' }); }"""))
    ok('C8 더보기 — 「촬영 · 광학 계산기」 한 줄(44px) · 소식 줄 설명 「뉴스 · 우주 자료관 · 공지사항」',
       '촬영 · 광학 계산기' in d['lab'] and d['labH'] == 44
       and '우주 소식 · 자료' in d['news'] and '뉴스 · 우주 자료관 · 공지사항' in d['newsSub'], d)

    def find(q):
        pg.fill('#siteFind', q)
        pg.wait_for_timeout(300)
        return pg.evaluate(r"""() => ({ rows: [...document.querySelectorAll('#siteFindList .mf-item')].map(a => ({
            t: a.querySelector('b').textContent.trim(), s: a.querySelector('small').textContent.trim() })) })""")

    a = find('기록관')
    ok('C9 기능 찾기 「기록관」 → 우주 기록관', any(r['t'] == '우주 기록관' for r in a['rows']), a['rows'][:3])
    a = find('자료관')
    ok('C10 기능 찾기 「자료관」 → 우주 자료관', any(r['t'] == '우주 자료관' for r in a['rows']), a['rows'][:3])
    a = find('천문 뉴스')
    ok('C11 기능 찾기 「천문 뉴스」 → 천문 뉴스', any(r['t'] == '천문 뉴스' for r in a['rows']), a['rows'][:3])
    a = find('계산기')
    row = [r for r in a['rows'] if r['t'] == '촬영 · 광학 계산기']
    ok('C12 기능 찾기 「계산기」 → 촬영 · 광학 계산기 · 노출 · 화각 · 배율 · 한계등급',
       bool(row) and row[0]['s'] == '노출 · 화각 · 배율 · 한계등급', row[:1])
    errs.clear()
    ctx.close()

    # 1280 사이드 레일
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#lab', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(r"""() => { const q=v=>{ const e=document.querySelector('.app-side [data-view="'+v+'"]'); return e?{t:e.innerText.replace(/\s+/g,' ').trim(), h:Math.round(e.querySelector('.as-txt b').getBoundingClientRect().height)}:null; };
      return JSON.stringify({ lab:q('lab'), news:q('news'), over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) }); }"""))
    ok('C13 1280 사이드 레일 — 촬영 · 광학 계산기 (한 줄 21px) · 뉴스 · 우주 자료관',
       d['lab'] and '촬영 · 광학 계산기 노출 · 화각 · 배율 · 한계등급' in d['lab']['t'] and d['lab']['h'] == 21
       and '뉴스 · 우주 자료관 · 공지' in d['news']['t'] and d['over'] == 0, d)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 라이브 정보 시트 사진 출처 (목성)
def part_live(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.evaluate("() => window.OneulBam.setViewDate('2026-12-18', '22:00')")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => window.OneulBam.aimAt('planet', 'jupiter')")
    pg.wait_for_timeout(3000)
    box = pg.locator('#liveStage').bounding_box()
    if box:
        pg.mouse.click(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
        pg.wait_for_timeout(2600)
    d = json.loads(pg.evaluate(r"""() => { const b=document.getElementById('liveInfo'); if(!b||b.hidden) return JSON.stringify({open:false});
      const t=b.innerText.replace(/\s+/g,' '); const m=t.match(/사진:[^원]{0,70}/);
      return JSON.stringify({open:true, credit: m?m[0].trim():'', iso:/\d{4}-\d{2}-\d{2}/.test(t)}); }"""))
    ok('D1 라이브 정보 시트 사진 출처 — (1998.12.05) 꼴 · ISO 꺼 0', d.get('open') and re.search(r'\(\d{4}\.\d{2}\.\d{2}\)', d['credit'] or '')
       and not d.get('iso'), d)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- E. 폭별 전수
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
        ok('E %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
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
            part_names(br, base)
            part_live(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
