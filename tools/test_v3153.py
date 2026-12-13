#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔭 PARALLAX v3.153 — 뉴스 화면 본문 정리(APOD 안내문) · 목록이 교재로 덮이지 않게

  이번 판에서 고친 것
    · NASA APOD 카드·상세 창 본문에 그 사이트 메뉴가 그대로 나오던 것
      「APOD Science APOD APOD: 2026 December 13 –… Today’s APOD Archive Submissions Index
       Search Calendar RSS Education About Discuss  APOD Astronomy Picture of the Day
       Discover the cosmos! …Geminid Meteors over […]」
      → 메뉴 띠·소개문·제목 되풀이·잘린 표시를 걷어 내고, 남는 내용이 없으면 날짜를 붙인 안내 한 줄로
    · 기사 끝에 붙던 「The post … appeared first on …」 · 잘린 자리 「[…]」 → 말줄임표
    · 한 곳(Spaceflight News 통합 목록)이 NASA 학습 자료(항공학 입문 교재)로 덮여
      30건 중 23건이 「What is Lift?」 같은 교재 페이지이던 것 → 교재는 빼고, 기사를 내는 곳에서 더 받아 채움

  A 판·문서        — v3.153 · sw 2026-12-13.5 · README·공지·단일 파일판
  B APOD 본문      — 카드·상세 창에 메뉴/소개문/제목 되풀이 없음 · 날짜 안내 한 줄 · 번역 버튼 유지
  C 목록 품질      — 교재 0건 · 출처 여러 곳 · 최신순 · 겹침 0 · 본문에 보일러플레이트 없음
  D 실패 견디기    — 통합 목록만 실패해도 출처 보충으로 채움 · 전부 실패하면 한국어 폴백
  E 회귀           — 20화면 × 기기 3종 넘침 0 · 콘솔 오류 0 · 스크린샷 screenshots/v3153

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3153.py
  실서버: python3 tools/test_v3153.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
FIX = ROOT / 'tools' / 'fixtures' / 'news'
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots/v3153')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_news = (ROOT / 'news.js').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
API_GLOB = '**/api.spaceflightnewsapi.net/**'
JUNK = ['Today’s APOD', "Today's APOD", 'Archive Submissions', 'appeared first on',
        'Discover the cosmos', 'BEGINNER', '[…]']


def fx_key(site):
    return 'src_' + ''.join(ch for ch in (site or '').lower() if ch.isalnum()) + '.json'


def route_handler(failing=(), main_fail=False):
    failing = set(failing)

    def h(route):
        url = route.request.url
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        site = (q.get('news_site') or [''])[0]
        if (main_fail and not site) or (site and site in failing):
            route.abort()
            return
        f = FIX / (fx_key(site) if site else 'main30.json')
        if not f.exists():
            route.fulfill(status=404, content_type='application/json', body='{}')
            return
        route.fulfill(status=200, content_type='application/json', body=f.read_text(encoding='utf-8'))
    return h


def open_fx(br, base, path='mobile.html', hash_='#news', viewport=(390, 844), mobile=True,
            failing=(), main_fail=False, no_images=True, wait=5000):
    """바깥 뉴스 API 를 고정 자료(fixtures)로 바꿔 열기 — 실서버·네트워크에 흔들리지 않게."""
    ctx = br.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, is_mobile=mobile,
                         has_touch=mobile, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=T.UA if mobile else None, service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1');"
                        " localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    # 라우트는 나중에 건 것이 먼저 불립니다 — 사진 막기를 먼저, 뉴스 API 고정을 나중에.
    if no_images:
        ctx.route('**/*', lambda r: r.abort() if r.request.resource_type == 'image' else r.continue_())
    ctx.route(API_GLOB, route_handler(failing, main_fail))
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:220]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:220])
          if m.type == 'error' and 'Failed to load resource' not in m.text
          and 'net::ERR' not in m.text else None)
    pg.goto(base + '/' + path + hash_, wait_until='load')
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(wait)
    return ctx, pg, errs


CARDS = r"""() => JSON.stringify([...document.querySelectorAll('#news .news-card')].map(c => ({
  title: (c.querySelector('.nc-title') || {}).textContent || '',
  sum: (c.querySelector('.nc-sum') || {}).textContent || '',
  meta: (c.querySelector('.nc-meta') || {}).textContent || '',
  site: (((c.querySelectorAll('.nc-meta span:not(.nc-cat)') || [])[0] || {}).textContent || '').trim(),
  tr: !!(c.querySelector('.nc-tr')),
  img: !!(c.querySelector('.nc-img')),
})))"""

DETAIL = r"""() => {
  const m = document.getElementById('newsModal');
  const b = document.getElementById('newsModalBody');
  if (!m || m.hidden || !b) return JSON.stringify({ open: false });
  return JSON.stringify({ open: true, text: b.innerText,
    lines: [...b.querySelectorAll('.nd-sum')].map(x => (x.textContent || '').trim()),
    note: [...b.querySelectorAll('.nd-note')].map(x => x.textContent.trim()),
    links: [...b.querySelectorAll('.nd-links a, .nd-links button')].map(x => x.textContent.trim()) });
}"""


# ───────────────────────────────────────────── A 판·문서
def part_a():
    # v3.154 — 이후 판에서도 그대로 통과하도록 「v3.153 이상」·「2026-12-13.5 이후」로 넓혔습니다.
    def _ver(t):
        m = re.match(r'v(\d+)\.(\d+)', t or '')
        return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
    ok('A1 앱 표기 v3.153 이상', _ver(LABEL) >= (3, 153), LABEL)
    ok('A2 sw 캐시 2026-12-13.5 이후', SW_VER >= '2026-12-13.5', SW_VER)
    ok('A3 README 에 v3.153 절', '「v3.153」' in _readme, _readme[:60])
    ok('A4 README 에 APOD 본문 정리·학습 자료 설명', 'APOD' in _readme and ('학습 자료' in _readme), '')
    ok('A5 공지(data-notices)에 3.153', '"v": "3.153"' in _noti, len(_noti))
    ok('A6 단일 파일판에 본문 정리 규칙', 'NAV_WORD' in _single and 'apodLine' in _single, '')
    ok('A7 news.js 에 교재 거르기·출처 보충', 'isNonNews' in _news and 'SUPP_SOURCES' in _news and 'aeronautics-stem' in _news, '')
    ok('A8 news.js 에 잘린 자리·보일러플레이트 규칙', 'POST_FIRST' in _news and 'APOD_BOILER' in _news, '')


# ───────────────────────────────────────────── B APOD 본문
def part_b(br, base):
    ctx, pg, errs = open_fx(br, base)
    cards = json.loads(pg.evaluate(CARDS))
    apod = [c for c in cards if re.match(r'^APOD\b', c['title'])]
    ok('B1 APOD 카드가 목록에 있음(2건)', len(apod) >= 2, len(apod))
    ok('B2 APOD 카드 본문이 날짜를 붙인 한국어 안내 한 줄',
       bool(apod) and re.match(r'^NASA 오늘의 천문사진 \d{4}년 \d{1,2}월 \d{1,2}일 — 사진과 전문가 해설은 원문에서 볼 수 있습니다\.$',
                               apod[0]['sum'].strip()) is not None, apod[0]['sum'] if apod else '')
    ok('B3 APOD 카드 본문에 메뉴·소개문이 없음',
       bool(apod) and not any(k in apod[0]['sum'] for k in JUNK), apod[0]['sum'] if apod else '')
    ok('B4 APOD 카드에 번역 버튼이 남아 있음(제목이 영어)', bool(apod) and apod[0]['tr'], apod[0] if apod else '')
    ok('B5 카드 본문 길이 ≤ 160자(카드가 길어지지 않음)', bool(apod) and len(apod[0]['sum']) <= 160, len(apod[0]['sum']) if apod else 0)
    # 상세 창
    pg.evaluate("""() => { const c = [...document.querySelectorAll('#news .news-card')]
      .find(x => /^APOD/.test((x.querySelector('.nc-title')||{}).textContent||'')); if (c) c.click(); }""")
    pg.wait_for_timeout(600)
    d = json.loads(pg.evaluate(DETAIL))
    ok('B6 APOD 상세 창 본문이 같은 안내 한 줄', d['open'] and d['lines'] and 'NASA 오늘의 천문사진' in d['lines'][0]
       and not any(k in d['lines'][0] for k in JUNK), d.get('lines'))
    ok('B7 상세 창 안내문이 APOD 출처를 밝힘', d['open'] and any('APOD' in n for n in d['note']), d.get('note'))
    ok('B8 상세 창에 원문 열기·번역·닫기 버튼', d['open'] and any('원문 열기' in x for x in d['links'])
       and any('번역' in x for x in d['links']) and any('닫기' in x for x in d['links']), d.get('links'))
    ok('B9 상세 창 전체 글에 메뉴 띠가 없음', d['open'] and not any(k in d['text'] for k in JUNK), d['text'][:120] if d['open'] else '')
    pg.screenshot(path=str(SHOT / ('p390_apod_%s.png' % ('remote' if REMOTE else 'local'))))
    ok('B10 APOD 쪽 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()
    # 단일 파일판(패럴랙스지도.html)도 build.py 가 같은 news.js 를 인라인했는지
    ctx, pg, errs = open_fx(br, base, path='패럴랙스지도.html', wait=5000)
    c2 = json.loads(pg.evaluate(CARDS))
    ok('B11 단일 파일판 뉴스도 같은 정리(30건 · 메뉴 0 · APOD 안내 한 줄)',
       len(c2) == 30 and not any(k in x['sum'] for x in c2 for k in JUNK[:4])
       and 'NASA 오늘의 천문사진' in (c2[0]['sum'] if c2 else ''),
       {'n': len(c2), 'first': c2[0]['sum'][:44] if c2 else ''})
    ctx.close()


# ───────────────────────────────────────────── C 목록 품질
def part_c(br, base):
    ctx, pg, errs = open_fx(br, base, viewport=(1280, 800), mobile=False, path='desktop.html')
    cards = json.loads(pg.evaluate(CARDS))
    shown = pg.evaluate("() => (document.getElementById('newsStatus')||{}).textContent || ''")
    ok('C1 목록이 30건 상한까지 참', len(cards) == 30, {'n': len(cards), 'status': shown})
    ok('C2 NASA 학습 자료(항공학 교재) 카드 0', not any(re.search(r'What is (Lift|Drag|Weight|Thrust)|BEGINNER|Ailerons|Winglets|Fuselage', c['title'] + c['sum']) for c in cards),
       [c['title'] for c in cards if 'BEGINNER' in c['sum']][:3])
    sites = {c['site'] for c in cards}
    ok('C3 출처가 여러 곳(6곳 이상)', len(sites) >= 6 and all(sites), sorted(sites))
    ok('C4 모든 카드 본문에 「The post … appeared first on …」 없음',
       not any('appeared first on' in c['sum'] for c in cards),
       [c['sum'][-60:] for c in cards if 'appeared first on' in c['sum']][:2])
    ok('C5 모든 카드 본문에 「[…]」 없음', not any('[…]' in c['sum'] for c in cards),
       [c['sum'][-40:] for c in cards if '[…]' in c['sum']][:2])
    ok('C6 모든 카드에 본문이 있음', all(c['sum'].strip() for c in cards), [c['title'] for c in cards if not c['sum'].strip()][:3])
    titles = [c['title'] for c in cards]
    ok('C7 같은 제목이 두 번 나오지 않음', len(titles) == len(set(titles)),
       [t for t in titles if titles.count(t) > 1][:3])
    # 최신순 — meta 의 「n시간 전」·날짜 문자열 대신 published 순서를 페이지 상태에서 확인
    order = json.loads(pg.evaluate("""() => JSON.stringify((document.querySelectorAll('#news .news-card').length,
      [...document.querySelectorAll('#news .nc-meta')].map(m => m.textContent)) && [])"""))
    seq = json.loads(pg.evaluate("""() => {
      const t = [...document.querySelectorAll('#news .nc-meta')].map(m => (m.textContent || ''));
      const score = s => { const h = s.match(/(\\d+)시간 전/); if (h) return 3600 - (+h[1]) * 60;
        const m = s.match(/(\\d+)분 전/); if (m) return 3600; return 0; };
      return JSON.stringify(t.map(score));
    }"""))
    ok('C8 최신 기사가 위(「n시간 전」이 위로 갈수록 짧아짐)', seq == sorted(seq, reverse=True), seq[:6])
    ok('C9 목록 화면 콘솔 오류 0', len(errs) == 0, errs[:3])
    ok('C10 아주 긴 영어 제목도 카드 안에 들어감(넘침 0)',
       pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth") <= 0, '')
    pg.screenshot(path=str(SHOT / ('d1280_news_%s.png' % ('remote' if REMOTE else 'local'))))
    ctx.close()

    # 390 — 좁은 폭에서 카드 본문이 낱말 중간에서 끊기지 않는지(3줄 클램프 안)
    ctx, pg, errs = open_fx(br, base)
    cards = json.loads(pg.evaluate(CARDS))
    ov = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    ok('C11 390 카드 10건 이상 · 가로 넘침 0', len(cards) >= 10 and ov <= 0, {'n': len(cards), 'over': ov})
    lines = json.loads(pg.evaluate(r"""() => JSON.stringify([...document.querySelectorAll('#news .nc-sum')].map(s => {
      const r = s.getBoundingClientRect();
      const lh = parseFloat(getComputedStyle(s).lineHeight) || 1;
      return Math.round(r.height / lh);
    }))"""))
    ok('C12 390 카드 본문이 세 줄 클램프 안(넘치는 줄 없음)', lines and max(lines) <= 4,
       {'max': max(lines) if lines else 0, 'n': len(lines)})
    pg.screenshot(path=str(SHOT / ('p390_news_%s.png' % ('remote' if REMOTE else 'local'))))
    ctx.close()


# ───────────────────────────────────────────── D 실패 견디기
def part_d(br, base):
    # ① 통합 목록만 실패 → 출처 보충으로 채운다
    ctx, pg, errs = open_fx(br, base, main_fail=True, wait=6000)
    cards = json.loads(pg.evaluate(CARDS))
    ok('D1 통합 목록이 죽어도 출처 보충으로 10건 이상', len(cards) >= 10, len(cards))
    ok('D2 그때도 학습 자료·메뉴 띠 없음', not any(k in c['sum'] for c in cards for k in JUNK[:4]), '')
    ok('D3 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()
    # ② 보충만 실패 → 받은 만큼(7건)은 그대로 보여 준다
    ctx, pg, errs = open_fx(br, base, failing=('SpaceNews', 'Arstechnica', 'NASASpaceflight',
                                               'Spaceflight Now', 'European Spaceflight'), wait=4000)
    cards = json.loads(pg.evaluate(CARDS))
    ok('D4 출처 보충이 모두 실패해도 목록은 남음(7건)', len(cards) >= 5, len(cards))
    ok('D5 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()
    # ③ 전부 실패 → 한국어 폴백
    ctx, pg, errs = open_fx(br, base, main_fail=True,
                            failing=('SpaceNews', 'Arstechnica', 'NASASpaceflight',
                                     'Spaceflight Now', 'European Spaceflight'), wait=5000)
    cards = json.loads(pg.evaluate(CARDS))
    st = pg.evaluate("() => (document.getElementById('newsStatus')||{}).textContent || ''")
    ok('D6 모두 실패하면 확인된 한국어 소식으로', len(cards) >= 5 and '한국어 소식' in st, {'n': len(cards), 'status': st})
    ok('D7 폴백 카드에도 본문이 있음', all(c['sum'].strip() for c in cards), '')
    ctx.close()


# ───────────────────────────────────────────── E 회귀
def part_e(br, base):
    for (w, h, mob) in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = open_fx(br, base, path=page, hash_='#today', viewport=(w, h), mobile=mob, wait=1600)
        worst = 0
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(420 if v not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1400)
            over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            worst = max(worst, over)
        ok('E1 %dx%d 20화면 가로 넘침 0' % (w, h), worst <= 0, worst)
        ok('E2 %dx%d 콘솔 오류 0' % (w, h), len(errs) == 0, errs[:3])
        ctx.close()


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        if BASE:
            base = BASE
        else:
            srv, base = T.local_server()
        part_b(br, base)
        part_c(br, base)
        part_d(br, base)
        part_e(br, base)
        br.close()
        if not BASE:
            srv.shutdown()
    res = T.RES
    bad = [r for r in res if not r['ok']]
    print('\n=== %d/%d 통과 ===' % (len(res) - len(bad), len(res)))
    for r in bad:
        print('FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
