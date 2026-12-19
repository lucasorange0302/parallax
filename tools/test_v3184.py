#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.183 → v3.184 — 「가리키면 보이고, 누르면 답한다」

  01시 야간 회차. 20화면 × 5기기 점검이 깨끗해(넘침 0 · 콘솔 오류 0), 이번에는
  **누르고 가리키는 순간**을 쟀습니다 — v3.182 가 높이(닿는 면적)를 맞춰 준 조작들
  가운데 반응이 없던 자리입니다.

    ① 폰(390) 누름(:active) 무반응 56/225 → 2/225 (남은 둘은 돌리는 다이얼)
    ② 데스크톱(1280) hover 무반응 56/244 → 39/244
       (남은 39 = 이미 켜진 탭·칩 29 · 다이얼 4 · 자체 강조색 2 · 지도 SVG 2 · 토글 2)
    ③ 최신 공지 카드의 hover 테두리가 .nt-card.is-latest 에 덮여 있던 것(특이도)
    ④ 색은 새로 만들지 않음(--border-hi + 흰색 6%) · 값·문구·여백 그대로

  A 판·소스 계약   B 폰 누름 실측(CDP forcePseudoState)   C 데스크톱 hover 실측
  D 폭별(360·390·768·1024·1280)   E 전수(20화면 × 5기기)

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3184.py
  실서버: python3 tools/test_v3184.py https://parallax-kr.vercel.app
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

# 측정 대상 — 20화면에서 뽑은 대표 조작
PRESS_SAMPLE = ['today', 'calendar', 'sites', 'learn', 'glossary', 'records', 'notices', 'mysky']

STYLE = r"""sel => {
  const el = document.querySelector(sel);
  if (!el) return null;
  const s = getComputedStyle(el);
  return JSON.stringify({tf: s.transform, op: s.opacity, bg: s.backgroundColor, bgi: s.backgroundImage,
    bc: s.borderTopColor, c: s.color, sh: s.boxShadow, fi: s.filter});
}"""

ENUM = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '[]';
  const out = [], seen = {};
  sec.querySelectorAll('a[href], button, summary, [role="button"], [tabindex="0"]').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 40 || r.height < 20) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || s.pointerEvents === 'none' || el.disabled) return;
    const cls = (el.className || el.tagName).toString().split(' ')
      .filter(c => c && c !== 'is-active' && c !== 'is-on' && c !== 'is-open' && !c.startsWith('is-'))
      .slice(0, 2).join('.');
    const key = cls + '|' + Math.round(r.width / 10) + 'x' + Math.round(r.height / 10);
    if (seen[key]) return;
    seen[key] = 1;
    el.setAttribute('data-v184', key);
    out.push({cls: cls.slice(0, 34) || el.tagName, key: key,
      t: (el.innerText || el.getAttribute('aria-label') || el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 24)});
  });
  return JSON.stringify(out.slice(0, 40));
}"""

SEL_OF = r"""key => {
  const el = document.querySelector('[data-v184="' + CSS.escape(key) + '"]');
  if (!el) return null;
  const s = getComputedStyle(el);
  return JSON.stringify({tf: s.transform, op: s.opacity, bg: s.backgroundColor, bgi: s.backgroundImage,
    bc: s.borderTopColor, c: s.color, sh: s.boxShadow, fi: s.filter});
}"""


class Force:
    """CDP 로 :hover / :active 를 강제합니다(DevTools 의 상태 강제와 같은 방식).
    좌표로 누르는 방식과 달리 화면 밖·가려진 요소도 정확히 잽니다."""

    def __init__(self, ctx, pg):
        self.pg, self.cdp = pg, ctx.new_cdp_session(pg)
        self.cdp.send('DOM.enable')
        self.cdp.send('CSS.enable')
        self.cdp.send('DOM.getDocument', {'depth': 0})

    def _node(self, expr):
        obj = self.cdp.send('Runtime.evaluate', {'expression': expr})['result']
        if not obj.get('objectId'):
            return None
        return self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']

    def set(self, expr, pseudo):
        node = self._node(expr)
        if node is None:
            return False
        try:
            self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})
        except Exception:
            self.cdp.send('DOM.getDocument', {'depth': 0})
            node = self._node(expr)
            if node is None:
                return False
            self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})
        return True

    def diff(self, sel, pseudo):
        """sel 요소에 pseudo 를 걸고, 바뀐 스타일 속성 이름 목록을 돌려줍니다."""
        b = self.pg.evaluate(STYLE, sel)
        if b is None:
            return None, None
        if not self.set('document.querySelector(%s)' % json.dumps(sel), pseudo):
            return None, None
        a = self.pg.evaluate(STYLE, sel)
        self.set('document.querySelector(%s)' % json.dumps(sel), '')
        bb, aa = json.loads(b), json.loads(a or '{}')
        return [k for k in bb if bb[k] != aa.get(k)], (bb, aa)


def kill_motion(pg):
    """측정은 전이를 끄고 '최종 상태'로 — 전이 중간값에 흔들리지 않게."""
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')


# ------------------------------------------------------------------ A 판·소스
def part_a():
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    notices = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    pat = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    label = 'PARALLAX v%d.%d' % (rel // 10, (rel % 10) * 10 + pat)
    T.ok('A1 app.js 판 상수 → v3.184 이상', (rel // 10, (rel % 10) * 10 + pat) >= (3, 184), label)
    T.ok('A2 sw.js 캐시 2026-12-18.1 이상',
         bool(re.search(r"var VERSION = '(2026-12-18\.\d+|2026-12-(1[89]|[2-9]\d)\.\d|202[7-9]-\d\d-\d\d\.\d)';", sw)),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))
    T.ok('A3 데스크톱 hover — 펼침 줄·목록 줄 규칙',
         'summary:hover,' in css and '.krl-item:hover,' in css
         and 'summary:hover,\n  .krl-item:hover,\n  .font-ctrl button:hover,' in css, '')
    T.ok('A4 데스크톱 hover — 최신 공지 카드가 특이도로 덮이지 않게(금빛을 한 단계 밝힘)',
         '.nt-card.is-latest:hover { border-color: rgba(255, 212, 121, .62); }' in css, '')
    T.ok('A5 데스크톱 hover — 토글 스위치는 안쪽 트랙이 답함',
         '.lo-switch:hover .lo-switch-track { box-shadow: inset 0 0 0 1px var(--border-hi); }' in css, '')
    T.ok('A6 폰 누름 — 세 눈금(.995 · .97 · .96) 규칙',
         'transform: scale(.995); opacity: .94;' in css and 'transform: scale(.97); opacity: .82;' in css
         and 'transform: scale(.96); opacity: .85;' in css, '')
    T.ok('A7 폰 누름 — 공지 카드·펼침 줄·달력 칸·지역 줄·칩이 모두 들어 있음',
         all(s in css for s in ['.nt-card:active', 'summary:active', '.skc-day:active',
                                '.krl-item:active', '.nt-chip:active', '.rec-chip:active',
                                '.learn-unit-head:active', '.dd-card:active']), '')
    T.ok('A8 레드라이트 — hover 바탕은 붉은 톤', 'body.red .krl-item:hover' in css, '')
    T.ok('A9 단일 파일판에도 같은 두 블록',
         '.nt-card.is-latest:hover { border-color: rgba(255, 212, 121, .62); }' in single
         and '.learn-unit-head:active' in single and 'summary:active' in single, '')
    # v3.185 — 맨 위 회차가 새 판으로 바뀌므로, 그 판의 기록이 README 어딘가에 남아 있는지로 고정 해제
    T.ok('A10 README 에 v3.184 회차 기록이 남아 있음',
         '## 2026-12-18 01시' in readme and '「v3.184」' in readme, readme[:70])
    # v3.185 — 맨 위 공지가 새 판이 되어, 그 판의 공지가 목록 안에 남아 있는지로 고정 해제
    # v3.191 — 회차가 쌓여 4,000자 창 밖으로 밀려 문서 전체에서 확인
    T.ok('A11 공지 목록에 3.184 가 남아 있음', '"v": "3.184"' in notices, notices[:120])
    n = re.search(r'생성 2026-12-19 · (\d+)개', notices)
    # v3.185 — 공지가 한 개 늘어 157개. 「156개 이상」으로 고정 해제
    T.ok('A12 공지 개수 156개 이상', bool(n) and int(n.group(1)) >= 156, n.group(1) if n else None)
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        T.ok('A13 %s 표기 v3.184' % f,
             bool(re.search(r'<p class="more-ver" id="appVer"[^>]*>PARALLAX v(3\.184|3\.18[5-9]|3\.19\d|3\.20\d|[4-9]\.\d+)</p>', html)))


# ------------------------------------------------------------------ B 폰 누름
def part_b(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    kill_motion(pg)
    F = Force(ctx, pg)

    cases = [
        ('B1 공지 카드(.nt-card)', '#notices', '#ntList .nt-card'),
        ('B2 최신 공지 카드(.nt-card.is-latest)', '#notices', '#ntList .nt-card.is-latest'),
        ('B3 공지 필터 칩(.nt-chip)', '#notices', '#ntFilters .nt-chip'),
        ('B4 용어사전 펼침 줄(summary)', '#glossary', '#glossary summary'),
        ('B5 달력 칸(.skc-day)', '#calendar', '#skcGrid .skc-day:not(.is-out)'),
        ('B6 지역 목록(.krl-item)', '#sites', '.krl-item'),
        ('B7 기록관 칩(.rec-chip)', '#records', '.rec-chip'),
        ('B8 학습관 단원 줄(.learn-unit-head)', '#learn', '.learn-unit-head'),
        ('B9 D-Day 카드(.dd-card)', '#calendar', '.dd-card'),
    ]
    for name, view, sel in cases:
        pg.evaluate("v => { location.hash = v; }", view)
        pg.wait_for_timeout(1100)
        d, pair = F.diff(sel, 'active')
        T.ok('%s — 누르는 동안 스타일이 바뀜' % name, bool(d), (d, pair))
    T.ok('B10 390 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


def part_b2(br):
    """대표 조작 전수 — 폰(390)에서 누르는 동안 아무 반응이 없는 개수."""
    ctx, pg, errs = T.open_page(br, BASE or '', 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    kill_motion(pg)
    F = Force(ctx, pg)
    tot = flat = 0
    rows = []
    for st in PRESS_SAMPLE:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900)
        items = json.loads(pg.evaluate(ENUM))
        for it in items:
            expr = 'document.querySelector(\'[data-v184="\' + CSS.escape(%s) + \'"]\')' % json.dumps(it['key'])
            b = pg.evaluate(SEL_OF, it['key'])
            if b is None:
                continue
            if not F.set(expr, 'active'):
                continue
            a = pg.evaluate(SEL_OF, it['key'])
            F.set(expr, '')
            if a is None:
                continue
            bb, aa = json.loads(b), json.loads(a)
            tot += 1
            if all(bb[k] == aa[k] for k in bb):
                flat += 1
                rows.append((st, it['cls'], it['t']))
    T.ok('B11 폰 누름 — 대표 조작 %d개 중 무반응 %d개(≤3)' % (tot, flat), flat <= 3, rows[:6])
    T.ok('B12 폰 누름 — 남은 무반응은 돌리는 다이얼뿐',
         all(r[1] in ('dial', 'tm-dial') for r in rows), [r[1] for r in rows])
    ctx.close()


# ------------------------------------------------------------------ C 데스크톱 hover
def part_c(br):
    ctx, pg, errs = T.open_page(br, BASE or '', 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    kill_motion(pg)
    F = Force(ctx, pg)
    cases = [
        ('C1 펼침 줄(summary hover)', '#glossary', '#glossary summary', ['bg', 'bc']),
        ('C2 지역 목록(.krl-item hover)', '#sites', '.krl-item', ['bg', 'bc']),
        ('C3 최신 공지 카드(.nt-card.is-latest hover)', '#notices', '#ntList .nt-card.is-latest', ['bc']),
        ('C4 실험실 탭 비활성(.lab-tab hover)', '#lab', '.lab-tabs .lab-tab:not(.is-active)', ['c', 'bc']),
        ('C5 입자 크기 버튼(.lu-fonts button hover)', '#learn', '.lu-fonts button', ['c', 'bc', 'bg']),
    ]
    for name, view, sel, keys in cases:
        pg.evaluate("v => { location.hash = v; }", view)
        pg.wait_for_timeout(1100)
        d, pair = F.diff(sel, 'hover')
        T.ok('%s — %s 중 하나가 바뀜' % (name, '/'.join(keys)),
             bool(d) and any(k in d for k in keys), (d, pair))
    # 토글 스위치 — 스위치가 아니라 안쪽 트랙이 답하는지
    pg.evaluate("() => { location.hash = '#live'; }")
    pg.wait_for_timeout(1200)
    b = json.loads(pg.evaluate(STYLE, '.lo-switch-track') or '{}')
    F.set('document.querySelector(".lo-switch")', 'hover')
    a = json.loads(pg.evaluate(STYLE, '.lo-switch-track') or '{}')
    F.set('document.querySelector(".lo-switch")', '')
    T.ok('C6 토글 스위치 — hover 에 안쪽 트랙 테두리가 또렷해짐', bool(b) and b.get('sh') != a.get('sh'), (b.get('sh'), a.get('sh')))
    T.ok('C7 1280 콘솔 오류 0', not errs, errs[:2])
    ctx.close()


def part_c2(br):
    """대표 조작 전수 — 데스크톱(1280)에서 hover 에 반응이 없는 개수."""
    ctx, pg, errs = T.open_page(br, BASE or '', 'desktop.html', '#today', viewport=(1280, 900), mobile=False)
    kill_motion(pg)
    F = Force(ctx, pg)
    tot = flat = 0
    rows = []
    for st in PRESS_SAMPLE:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900)
        items = json.loads(pg.evaluate(ENUM))
        for it in items:
            expr = 'document.querySelector(\'[data-v184="\' + CSS.escape(%s) + \'"]\')' % json.dumps(it['key'])
            b = pg.evaluate(SEL_OF, it['key'])
            if b is None or not F.set(expr, 'hover'):
                continue
            a = pg.evaluate(SEL_OF, it['key'])
            F.set(expr, '')
            if a is None:
                continue
            bb, aa = json.loads(b), json.loads(a)
            tot += 1
            if all(bb[k] == aa[k] for k in bb):
                flat += 1
                rows.append((st, it['cls'], it['t']))
    T.ok('C8 데스크톱 hover — 대표 조작 %d개 중 무반응 %d개(≤18)' % (tot, flat), flat <= 18, rows[:8])
    T.ok('C9 남은 무반응은 켜진 탭·칩·다이얼·지도 SVG',
         all(r[1] in ('chip', 'hub-tab', 'cat-tab', 'learn-tab', 'tier-tab', 'lab-tab', 'rec-chip',
                      'chip.bortle-chip', 'chip.learn-level', 'dial', 'tm-dial',
                      '[object.SVGAnimatedString]', 'mini-btn', 'pad-btn.pad-c') for r in rows),
         [r[1] for r in rows])
    ctx.close()


# ------------------------------------------------------------------ D 폭별
def part_d(br):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        kill_motion(pg)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        over = []
        heights = {}
        for st in ('today', 'notices', 'glossary', 'calendar'):
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700)
            d = json.loads(pg.evaluate("""() => {
              const de = document.documentElement;
              const h = {};
              ['.nt-card', 'summary', '.skc-day'].forEach(sel => {
                const el = document.querySelector(sel);
                if (el) h[sel] = el.offsetHeight;
              });
              return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), h});
            }"""))
            if d['over']:
                over.append((st, d['over']))
            heights.update(d['h'])
        T.ok('D%d 가로 넘침 0 (오늘 밤·공지·용어사전·달력)' % w, not over, over[:3])
        F = Force(ctx, pg)
        # 눌러도 자리(레이아웃)는 그대로 — offsetHeight 는 transform 에 흔들리지 않습니다
        b = json.loads(pg.evaluate(STYLE, '.skc-day:not(.is-out)') or '{}')
        F.set('document.querySelector(".skc-day:not(.is-out)")', 'active')
        pg.wait_for_timeout(80)
        after_h = pg.evaluate("() => (document.querySelector('.skc-day:not(.is-out)') || {}).offsetHeight")
        F.set('document.querySelector(".skc-day:not(.is-out)")', '')
        T.ok('D%d 누름이 자리를 밀지 않음(달력 칸 높이 그대로)' % w,
             heights.get('.skc-day') is None or after_h == heights.get('.skc-day'),
             (heights.get('.skc-day'), after_h))
        T.ok('D%d 콘솔 오류 0' % w, not errs, errs[:2])
        ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br):
    problems = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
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
    T.ok('E1 20화면 × 5기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not problems, problems[:4])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    globals()['BASE'] = base
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br)
            part_b2(br)
            part_c(br)
            part_c2(br)
            part_d(br)
            part_e(br)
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
