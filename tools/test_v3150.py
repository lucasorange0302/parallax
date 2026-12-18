#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🧹 PARALLAX v3.150 — 페이지 통합(19 → 11화면) · 더보기 메뉴 단순화

  남현님 요청 「오늘은 합칠 수 있는 페이지 합치고 더보기 항목 줄이는 단순화 작업 좀 해줘」.

  A 판·문서      — 11개 화면 · 허브 패널 12개 · v3.150 · sw 2026-12-13.2 · README·공지
  B 허브 구조    — 관측 계획(3) · 커뮤니티(2) · 학습관(5) · 소식(3) · 단독 3
  C 옛 해시 호환 — #calendar #sites #mysky #guide #glossary #science #records
                   #spacearchive #notices → 그 허브의 알맞은 서브탭이 열린다
  D 더보기 메뉴  — 29항목 → 13항목, 4묶음, 중복 항목 없음, 앱 설치는 설치 가능할 때만
  E 서브탭 전환  — 탭을 누르면 그 패널 하나만 보인다(aria-selected·hidden 함께)
  F 내부 이동    — __views.go('mysky') · 기능 찾기 · 설명서/본문 링크가 허브 탭을 연다
  G 기기 5종     — 360·390·768·1024·1280 × 11화면 넘침 0 · 콘솔 오류 0
  H 탭바·레일    — 폰 하단 「더보기」 표시 · 데스크톱 레일 11줄

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
        python3 tools/test_v3150.py
  실서버: python3 tools/test_v3150.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOT = ROOT.parent / 'screenshots' / 'v3150'
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

HUBS = {
    'plan': ['calendar', 'sites', 'plan'],
    'board': ['board', 'mysky'],
    'learn': ['learn', 'guide', 'glossary', 'science', 'records'],
    'news': ['news', 'spacearchive', 'notices'],
}
SINGLE = ['today', 'skymap', 'live', 'catalog', 'lab', 'manual', 'mypage']
OLD_HASH = {
    'calendar': ('plan', 'calendar'), 'sites': ('plan', 'sites'), 'mysky': ('board', 'mysky'),
    'guide': ('learn', 'guide'), 'glossary': ('learn', 'glossary'), 'science': ('learn', 'science'),
    'records': ('learn', 'records'), 'spacearchive': ('news', 'spacearchive'), 'notices': ('news', 'notices'),
}

STATE = """() => {
  const secs = [...document.querySelectorAll('main > section[data-view]')];
  const shown = secs.filter(s => !s.hidden);
  const panels = [...document.querySelectorAll('main [data-panel]')];
  const visPanels = panels.filter(p => !p.hidden);
  const tabs = [...document.querySelectorAll('.hub-tab')];
  return {
    views: secs.length,
    view: shown.length ? shown[0].getAttribute('data-view') : null,
    shownCount: shown.length,
    screen: document.documentElement.getAttribute('data-screen'),
    hash: (location.hash || '').replace('#', ''),
    panel: visPanels.length ? visPanels[0].getAttribute('data-panel') : null,
    visPanels: visPanels.map(p => p.getAttribute('data-panel')),
    panelCount: panels.length,
    tabActive: tabs.filter(a => a.classList.contains('is-active')).map(a => a.getAttribute('href')),
    tabSelected: tabs.filter(a => a.getAttribute('aria-selected') === 'true').length,
    tabCount: tabs.length,
    docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    ver: (document.querySelector('[data-app-version]') || {}).textContent || '',
  };
}"""


def go(pg, h, wait=260):
    pg.evaluate("(h) => { location.hash = '#' + h; }", h)
    pg.wait_for_timeout(wait)
    return pg.evaluate(STATE)


# --------------------------------------------------------------------- A 판·문서
def part_a(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    n_sec = len(re.findall(r'<section[^>]*data-view="', idx))
    T.ok('A1 index.html 의 화면(section[data-view]) 이 11개', n_sec == 11, n_sec)
    panels = re.findall(r'data-panel="([a-z]+)"', idx)
    want = sorted([k for v in HUBS.values() for k in v if k != 'spacearchive'])
    T.ok('A2 정적 허브 패널 12개(자료관 1개는 space-ui.js 가 만듦)', sorted(panels) == want, panels)
    T.ok('A3 허브 4개 · 서브탭 13개', sum(len(v) for v in HUBS.values()) == 13, HUBS)
    T.ok('A4 더보기 메뉴에서 more-core·중복 쿠키 항목이 사라지고, 공유는 v3.166에 한 줄로 복원',
         'more-core' not in idx.split('id="moreMenu"')[1].split('id="appVer"')[0]
         and 'data-open="cookie"' not in idx.split('id="moreMenu"')[1].split('id="appVer"')[0]
         and idx.split('id="moreMenu"')[1].split('id="appVer"')[0].count('data-open="share"') == 1,
         'moreMenu')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    # v3.151 — 판이 올라가도 이 회귀 검사가 살아 있도록 「v3.150 이상」으로 읽습니다.
    import re as _re
    patch = int(_re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    T.ok('A5 app.js APP_RELEASE 39 · APP_PATCH 60 이상 (v3.150 이후)',
         "const APP_RELEASE = '39'" in app and patch >= 60, {'patch': patch})
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    swv = _re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A6 sw.js 캐시 2026-12-13.2 이상', swv.startswith('2026-12-1') and swv >= '2026-12-13.2', swv)
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')[:4000]
    T.ok('A7 README 최상단에 v3.150 이후 기록',
         bool(_re.search(r'v3\.1(5|6|7|8|9)\d', readme.split('##')[1])), readme.split('##')[1][:80])
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')[:60000]
    T.ok('A8 data-notices.js 에 v3.150 이 들어감', '3.150' in notices, 'data-notices')


# ----------------------------------------------------------------- 허브 구조·해시
def part_bc(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    st = go(pg, 'calendar')
    T.ok('B1 첫 화면이 관측 계획 허브 · 일정 탭', st['view'] == 'plan' and st['panel'] == 'calendar'
         and st['shownCount'] == 1, st)
    T.ok('B2 화면(section) 11개 · 패널 13개(자료관 포함)', st['views'] == 11 and st['panelCount'] == 13, st)

    counts = pg.evaluate("""() => Object.fromEntries(['plan','board','learn','news']
        .map(h => [h, document.querySelectorAll('#hub' + h.charAt(0).toUpperCase() + h.slice(1) + ' .hub-tab').length]))""")
    for hub, tabs in HUBS.items():
        T.ok('B4 %s 허브 서브탭 %d개' % (hub, len(tabs)), counts[hub] == len(tabs), counts)
        for tab in tabs:
            st = go(pg, tab)
            T.ok('B3 %s 탭 #%s → %s 허브 %s 패널 하나만' % (hub, tab, hub, tab),
                 st['view'] == hub and st['panel'] == tab and st['visPanels'] == [tab]
                 and st['shownCount'] == 1 and st['tabSelected'] == 1
                 and st['tabActive'] == ['#' + tab], st)

    for v in ['lab', 'manual', 'mypage']:
        st = go(pg, v)
        T.ok('B5 단독 화면 #%s — 패널 없이 그 화면만' % v,
             st['view'] == v and st['panel'] is None and st['shownCount'] == 1, st)

    # C 옛 해시 9종
    for h, (view, tab) in OLD_HASH.items():
        st = go(pg, h)
        T.ok('C 해시 #%s → %s 허브 · %s 탭' % (h, view, tab),
             st['view'] == view and st['panel'] == tab and st['screen'] == view
             and st['tabActive'] == ['#' + tab], st)

    # 새로고침 없이 해시로 바로 들어온 경우
    for h, (view, tab) in list(OLD_HASH.items())[:4]:
        ctx2, pg2, errs2 = T.open_page(br, base, 'mobile.html', '#' + h, viewport=(390, 844), mobile=True)
        st = pg2.evaluate(STATE)
        T.ok('C2 주소로 바로 #%s → %s/%s' % (h, view, tab), st['view'] == view and st['panel'] == tab, st)
        T.ok('C3 #%s 콘솔 오류 0' % h, not errs2, errs2[:2])
        ctx2.close()

    T.ok('C4 콘솔 오류 0', not errs, errs[:3])
    pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
    go(pg, 'calendar')
    pg.screenshot(path=str(SHOT / 'm390_hub_plan.png'))
    go(pg, 'learn'); pg.screenshot(path=str(SHOT / 'm390_hub_learn.png'))
    go(pg, 'news'); pg.screenshot(path=str(SHOT / 'm390_hub_news.png'))
    ctx.close()


# ------------------------------------------------------------------- D 더보기
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.click('#tabMore')
    pg.wait_for_timeout(400)
    m = pg.evaluate("""() => { const m = document.getElementById('moreMenu');
      const groups = [...m.querySelectorAll('.more-group')].map(g => g.getAttribute('aria-label'));
      const items = [...m.querySelectorAll('.more-item')].map(e => (e.textContent || '').trim().replace(/\\s+/g, ' '));
      return {items, groups, h: Math.round(m.getBoundingClientRect().height), scroll: m.scrollHeight,
              core: !!m.querySelector('.more-core'), cookieDup: !!m.querySelector('.more-group [data-open=\\"cookie\\"]'),
              shareDup: !!m.querySelector('.more-group [data-open=\\"share\\"]')}; }""")
    T.ok('D1 더보기 항목 15개 이하 (전 29개 → 절반 이하 · v3.166 공유·출처 2줄 포함)', len(m['items']) <= 15, m['items'])
    T.ok('D2 상단이 기능 찾기 + 사용 설명서', m['groups'][0] == '사용 설명서', m['groups'])
    for g in ['관측 · 커뮤니티', '배움 · 소식', '설정 · 실행', '도움 · 내 계정']:
        T.ok('D3 묶음 「%s」 있음' % g, g in m['groups'], m['groups'])
    T.ok('D4 중복 항목(하단 탭 4개 · 쿠키 열기) 정리됨 · 공유는 더보기에 한 줄(v3.166 복원)',
         not m['core'] and not m['cookieDup'] and m['shareDup'], m)
    T.ok('D5 메뉴 길이가 전(2,188px)의 절반 수준', m['scroll'] <= 1300, m['scroll'])
    SHOT.mkdir(parents=True, exist_ok=True)
    pg.screenshot(path=str(SHOT / 'm390_more_menu.png'))

    # D6 — 메뉴의 각 줄이 여는 곳
    want = {'관측 계획': ('plan', 'calendar'), '촬영 · 광학 계산기': ('lab', None),
            '커뮤니티': ('board', 'board'), '천문 학습관': ('learn', 'learn'),
            '우주 소식 · 자료': ('news', 'news')}
    for label, (view, tab) in want.items():
        pg.evaluate("() => { const m = document.getElementById('moreMenu'); if (m.hidden) document.getElementById('btnMore').click(); }")
        pg.wait_for_timeout(200)
        pg.evaluate("""(label) => {
          const items = [...document.querySelectorAll('#moreMenu .more-item')];
          const it = items.find(e => (e.textContent || '').replace(/\\s+/g, ' ').includes(label));
          if (it) it.click();
        }""", label)
        pg.wait_for_timeout(320)
        st = pg.evaluate(STATE)
        T.ok('D6 「%s」 → %s/%s' % (label, view, tab), st['view'] == view and st['panel'] == tab, st)

    # D7 — 「앱으로 설치」는 설치할 수 있을 때만: 지금(브라우저 탭·https/http)은 보이고,
    #      이미 앱으로 실행 중(standalone)이면 숨깁니다.
    vis_now = pg.evaluate("() => { const g = document.getElementById('morePwaGroup'); return g && !g.hidden; }")
    T.ok('D7 브라우저 탭에서는 「앱으로 설치」 줄이 보임', vis_now is True, vis_now)
    ctx2 = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                          locale='ko-KR', service_workers='block')
    ctx2.add_init_script("""(() => { const o = window.matchMedia.bind(window);
      window.matchMedia = (q) => /display-mode: standalone/.test(q)
        ? { matches: true, addEventListener() {}, removeEventListener() {}, addListener() {}, removeListener() {} }
        : o(q); })();""")
    pg2 = ctx2.new_page()
    pg2.goto(base + '/mobile.html', wait_until='domcontentloaded')
    pg2.wait_for_timeout(1400)
    hid = pg2.evaluate("""() => { const g = document.getElementById('morePwaGroup'); const i = document.getElementById('btnInstall');
      return {g: g ? g.hidden : null, item: i ? i.hidden : null, standalone: document.documentElement.getAttribute('data-standalone')}; }""")
    T.ok('D7b 앱(홈 화면)으로 실행 중이면 「앱으로 설치」 줄이 숨겨짐',
         hid['standalone'] == '1' and hid['g'] is True and hid['item'] is True, hid)
    ctx2.close()
    T.ok('D8 더보기 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


# ------------------------------------------------------- E 서브탭 클릭·붙박이
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    for hub, tabs in HUBS.items():
        go(pg, tabs[0])
        for tab in tabs[1:]:
            pg.click('.hub-tab[href="#%s"]' % tab)
            pg.wait_for_timeout(260)
            st = pg.evaluate(STATE)
            T.ok('E1 탭 눌러 #%s 열기' % tab, st['panel'] == tab and st['tabSelected'] == 1
                 and st['tabActive'] == ['#' + tab] and st['hash'] == tab, st)
    sticky = pg.evaluate("""() => { const n = document.querySelector('.hub-tabs');
      const cs = getComputedStyle(n); return {pos: cs.position, top: cs.top}; }""")
    T.ok('E2 허브 탭 줄이 머리말 아래에 붙박이(sticky)', sticky['pos'] == 'sticky', sticky)
    # 뒤로 가기 — 탭 전환이 기록에 쌓임
    go(pg, 'sites')
    pg.click('.hub-tab[href="#plan"]')
    pg.wait_for_timeout(280)
    pg.go_back()
    pg.wait_for_timeout(320)
    st = pg.evaluate(STATE)
    T.ok('E3 뒤로 가기 → 직전 서브탭으로 돌아옴', st['panel'] == 'sites', st)
    # 터치 영역·전환 모션
    pra = pg.evaluate("""() => { const tabs = [...document.querySelectorAll('#hubPlan .hub-tab')];
      const p = document.querySelector('#hubPlan .hub-panel.is-active');
      const cs = getComputedStyle(p);
      const tcs = getComputedStyle(tabs[0]);
      return {h: tabs.map(t => Math.round(t.getBoundingClientRect().height)),
              anim: cs.animationName, dur: cs.animationDuration, easing: cs.animationTimingFunction,
              transition: tcs.transitionDuration, gpu: cs.animationName !== 'none'}; }""")
    T.ok('E5 서브탭 터치 영역 44px 이상', all(h >= 44 for h in pra['h']), pra['h'])
    T.ok('E6 탭 전환에 페이드+슬라이드 모션(180~260ms · ease-out)',
         pra['anim'] == 'hubIn' and 0.18 <= float(pra['dur'].replace('s', '')) <= 0.26
         and 'cubic-bezier' in pra['easing'], pra)
    red = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block', reduced_motion='reduce')
    rp = red.new_page()
    rp.goto(base + '/mobile.html#sites', wait_until='domcontentloaded')
    rp.wait_for_timeout(1500)
    rm = rp.evaluate("""() => { const p = document.querySelector('#hubPlan .hub-panel.is-active');
      const m = document.getElementById('moreMenu'); m.hidden = false;
      return {panel: getComputedStyle(p).animationName, menu: getComputedStyle(m).animationName}; }""")
    T.ok('E7 prefers-reduced-motion 이면 모션을 끔', rm['panel'] == 'none' and rm['menu'] == 'none', rm)
    left = go(pg, 'sites', 420)
    tr = pg.evaluate("""() => { const p = document.querySelector('#hubPlan .hub-panel.is-active');
      const s = document.querySelector('main > section[data-view].is-active');
      return {panel: getComputedStyle(p).transform, section: getComputedStyle(s).transform}; }""")
    T.ok('E7b 전환이 끝나면 transform 이 남지 않음(붙박이·fixed 자식 안전)',
         tr['panel'] == 'none' and tr['section'] == 'none', tr)
    red.close()
    T.ok('E8 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


# ----------------------------------------------------------------- F 내부 이동
def part_f(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    for fn, view, tab in [("mysky", 'board', 'mysky'), ("guide", 'learn', 'guide'), ("spacearchive", 'news', 'spacearchive')]:
        pg.evaluate("(f) => window.__views.go(f)", fn)
        pg.wait_for_timeout(300)
        st = pg.evaluate(STATE)
        T.ok("F1 __views.go('%s') → %s/%s" % (fn, view, tab), st['view'] == view and st['panel'] == tab, st)

    # 기능 찾기 — 결과 줄에 허브 이름이 붙고, 누르면 그 탭이 열린다
    pg.click('#tabMore'); pg.wait_for_timeout(320)
    pg.fill('#siteFind', '명소')
    pg.wait_for_timeout(420)
    rows = pg.evaluate("""() => [...document.querySelectorAll('#siteFindList .mf-item')]
      .map(a => (a.textContent || '').replace(/\\s+/g, ' ').trim())""")
    T.ok('F2 기능 찾기 결과에 허브 이름 표시', any('관측 계획' in r for r in rows), rows[:3])
    pg.evaluate("""() => { const a = [...document.querySelectorAll('#siteFindList .mf-item')]
      .find(x => (x.textContent || '').includes('관측 명소 34곳')); if (a) a.click(); }""")
    pg.wait_for_timeout(420)
    st = pg.evaluate(STATE)
    T.ok('F3 「관측 명소 34곳」 검색 결과 → 관측 계획 · 명소 탭', st['view'] == 'plan' and st['panel'] == 'sites', st)

    # 설명서의 허브 링크
    pg.evaluate("() => window.__views.go('manual')"); pg.wait_for_timeout(220)
    pg.evaluate("""() => { const a = document.querySelector('#manual a[href="#learn"]'); if (a) a.click(); }""")
    pg.wait_for_timeout(320)
    st = pg.evaluate(STATE)
    T.ok('F4 설명서 카드 「천문 학습관」 → 학습관 허브', st['view'] == 'learn' and st['panel'] == 'learn', st)

    # 학습관 안에서 기록관으로 건너뛰는 카드(#records) — 같은 허브의 다른 탭
    pg.evaluate("() => window.__views.go('learn')"); pg.wait_for_timeout(220)
    pg.click('#learn a.learn-xlink[href="#records"]')
    pg.wait_for_timeout(340)
    st = pg.evaluate(STATE)
    T.ok('F5 학습관 「우주 기록관 보러 가기」 → 같은 허브의 기록관 탭', st['view'] == 'learn' and st['panel'] == 'records', st)

    # 초보자 가이드 7단계의 「관측 로그」 링크(#plan) — 다른 허브(관측 계획)의 탭
    pg.evaluate("() => window.__views.go('guide')"); pg.wait_for_timeout(220)
    pg.click('#guide a[href="#plan"]')
    pg.wait_for_timeout(340)
    st = pg.evaluate(STATE)
    T.ok('F5b 가이드 「관측 로그」 → 관측 계획 · 준비/기록 탭', st['view'] == 'plan' and st['panel'] == 'plan', st)
    # 허브로 묶인 뒤에도 「그 화면 고유의 그리기」가 도는지 — parallax:view 는 서브탭 이름으로 갑니다
    go(pg, 'notices', 900)
    n = pg.evaluate("() => document.querySelectorAll('#ntList .nt-card').length")
    T.ok('F7 공지사항 탭을 열면 업데이트 카드가 그려짐(>20장)', n > 20, n)
    go(pg, 'sites', 1400)
    nm = pg.evaluate("""() => ({sites: document.querySelectorAll('#siteGrid .site-card').length,
      count: (document.getElementById('siteCount') || {}).textContent || ''})""")
    T.ok('F8 관측 명소 탭을 열면 34곳 카드가 그려짐', nm['sites'] >= 34, nm)
    go(pg, 'calendar', 1200)
    d = pg.evaluate("() => document.querySelectorAll('#skcGrid button.skc-day').length")
    T.ok('F9 관측 일정 탭을 열면 밤하늘 달력이 그려짐(≥28칸)', d >= 28, d)
    T.ok('F6 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------ G 기기 5종 전수
def part_g(br, base):
    devices = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
    views = ['today', 'live', 'skymap', 'catalog'] + sum(HUBS.values(), []) + ['lab', 'manual', 'mypage']
    for w, h, mob in devices:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        bad = []
        for v in views:
            st = go(pg, v, 300)
            if st['docOver'] != 0 or st['shownCount'] != 1:
                bad.append((v, st['docOver'], st['shownCount']))
        T.ok('G1 %d×%d 17화면(11화면·13탭) 가로 넘침 0 · 화면 하나' % (w, h), not bad, bad[:5])
        T.ok('G2 %d×%d 콘솔 오류 0' % (w, h), not errs, errs[:3])
        if (w, h) in ((390, 844), (1280, 800)):
            go(pg, 'learn', 380)
            SHOT.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(SHOT / ('m390_learn_full.png' if mob else 'd1280_learn.png')))
            pg.evaluate("() => document.getElementById('moreMenu').hidden = false")
            pg.wait_for_timeout(200)
            name = 'm390_more_menu.png' if mob else 'd1280_more_menu.png'
            pg.screenshot(path=str(SHOT / name))
        ctx.close()


# ----------------------------------------------------------- H 탭바·레일·버전
def part_h(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mysky', viewport=(390, 844), mobile=True)
    st = pg.evaluate("""() => { const t = document.getElementById('tabMore');
      return {on: t.classList.contains('is-active'), nav: [...document.querySelectorAll('#tabBar [data-nav]')]
        .filter(e => e.classList.contains('is-active')).length}; }""")
    T.ok('H1 허브 화면에서 하단 「더보기」가 켜져 있음', st['on'] and st['nav'] == 0, st)
    go(pg, 'live')
    st = pg.evaluate("""() => ({on: document.getElementById('tabMore').classList.contains('is-active'),
      nav: [...document.querySelectorAll('#tabBar [data-nav]')].filter(e => e.classList.contains('is-active'))
        .map(e => e.getAttribute('data-nav'))})""")
    T.ok('H2 라이브 화면에서는 「라이브」 탭이 켜짐', (not st['on']) and st['nav'] == ['live'], st)
    ver = pg.evaluate("() => (document.querySelector('[data-app-version]') || {}).textContent || ''")
    T.ok('H3 앱 표기 PARALLAX v3.150 이상', ver.strip().startswith('PARALLAX v3.1') and ver.strip() >= 'PARALLAX v3.150', ver)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#learn', viewport=(1280, 800), mobile=False)
    st = pg.evaluate("""() => { const side = document.querySelectorAll('.app-side [data-view]');
      return {n: side.length, names: [...side].map(b => b.getAttribute('data-view')),
              on: [...side].filter(b => b.classList.contains('is-active')).map(b => b.getAttribute('data-view'))}; }""")
    T.ok('H4 데스크톱 레일 11줄 · 지금 화면 표시', st['n'] == 11 and st['on'] == ['learn'], st)
    T.ok('H5 데스크톱 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


def main():
    SHOT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        if BASE:
            base = BASE
        else:
            srv, base = T.local_server()
        part_a(br, base)
        part_bc(br, base)
        part_d(br, base)
        part_e(br, base)
        part_f(br, base)
        part_g(br, base)
        part_h(br, base)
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
