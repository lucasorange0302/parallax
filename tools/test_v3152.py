#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔭 PARALLAX v3.152 — 라이브 하늘 하단 정돈 · 「가까운 천체」 찾기 · 긴 안내(토스트) 줄바꿈

  이번 판에서 고친 것
    · 긴 안내(토스트)가 화면 절반 폭에 갇혀 180~195px 로 좁아지고 「보입니 / 다」처럼
      낱말 중간에서 끊기던 것 → 폭을 내용에 맞추고(max-content) keep-all
    · 라이브 하늘에서 그 안내가 「시야 중앙」 카드(672~708)와 ⚙ 조작 줄(714~754)을 덮던 것
      → 라이브일 때만 그 줄들 위로 띄움
    · 「시야 중앙 — 남 30° (천체를 중앙 원에 맞춰 보세 / 요)」 — 위 칩과 같은 말을 되풀이하고
      좁은 폭에서 끊기던 것 → 중앙에 천체가 없으면 **가까운 천체** 찾기 버튼(누르면 그 방향으로)
    · 🍪 떠다니는 우주 쿠키가 화면 소개 문단 위에 앉아 글자를 가리던 것 → 문단도 비켜 감

  A 판·문서        — v3.152 · sw 2026-12-13.4 · README·공지·단일 파일판
  B 토스트         — 폭(반쪽 아님) · 한 줄/낱말 단위 · 5기기 라이브 겹침 0 · 다른 화면 회귀
  C 시야 중앙 카드 — 잡힘(이름·방위) 회귀 · 가까운 천체(이름·각도) · 누르면 시선이 그 천체로
  D 쿠키           — 소개 문단 위에서 흐려짐(투명도 ≤ .1)
  E 회귀           — 11화면 넘침 0 · 콘솔 오류 0 · 스크린샷 screenshots/v3152

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
        python3 tools/test_v3152.py
  실서버: python3 tools/test_v3152.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots/v3152')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_ui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
OVER = """() => ({ over: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                   err: 0 })"""

TOASTBOX = r"""() => {
  const t = document.getElementById('toast');
  const r = t.getBoundingClientRect();
  const box = s => { const e = document.querySelector(s); if (!e || e.hidden) return null;
    const b = e.getBoundingClientRect(); return b.width < 1 ? null : { y: Math.round(b.y), b: Math.round(b.bottom), x: Math.round(b.x), r: Math.round(b.right) }; };
  const ix = (a, b) => (!a || !b) ? 0 : Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y));
  /* 줄 나눔 — 줄 끝이 낱말 중간이면 잡습니다 */
  const lines = el => {
    const rg = document.createRange(), node = el.firstChild, t = el.textContent || '', out = [];
    if (!node) return out;
    let prev = null, start = 0;
    for (let i = 0; i <= t.length; i++) {
      rg.setStart(node, Math.min(i, node.length)); rg.setEnd(node, Math.min(i, node.length));
      const y = rg.getBoundingClientRect().top;
      if (prev !== null && Math.abs(y - prev) > 2) { out.push(t.slice(start, i).trim()); start = i; }
      prev = y;
    }
    out.push(t.slice(start).trim());
    return out.filter(Boolean);
  };
  const card = document.getElementById('liveCenterCard');
  const cr = card ? card.getBoundingClientRect() : null;
  return { shown: t.classList.contains('show'), w: Math.round(r.width), h: Math.round(r.height),
    y: Math.round(r.y), b: Math.round(r.bottom), vw: innerWidth,
    lines: lines(t), text: t.textContent,
    card: box('#liveCenterCard'), quick: box('.live-quick'), tab: box('.tabbar'),
    hit: { card: ix({ x: Math.round(r.x), r: Math.round(r.right), y: Math.round(r.y), b: Math.round(r.bottom) }, box('#liveCenterCard')),
           quick: ix({ x: Math.round(r.x), r: Math.round(r.right), y: Math.round(r.y), b: Math.round(r.bottom) }, box('.live-quick')),
           tab: ix({ x: Math.round(r.x), r: Math.round(r.right), y: Math.round(r.y), b: Math.round(r.bottom) }, box('.tabbar')) },
    cardTxt: card ? card.textContent.trim() : '', cardHit: card ? card.classList.contains('is-hit') : null };
}"""


# ───────────────────────────────────────────────── A 판·문서
def part_a():
    # v3.153부터는 이 판의 회귀 검사이므로 「v3.152 이상」으로 넓힙니다(제품 계약은 그대로).
    _m = re.match(r'v(\d+)\.(\d+)$', LABEL)
    _lv = (int(_m.group(1)) * 100 + int(_m.group(2))) if _m else 0
    ok('A1 앱 표기 v3.152 이상', _lv >= 352, LABEL)
    # v3.156부터는 날짜가 바뀌므로 날짜+번호를 함께 비교합니다(계약: 2026-12-13.4 이상).
    _msw = re.match(r'2026-(\d{2})-(\d{2})\.(\d+)$', SW_VER)
    ok('A2 sw 캐시 2026-12-13.4 이상', bool(_msw) and tuple(int(x) for x in _msw.groups()) >= (12, 13, 4), SW_VER)
    ok('A3 README 에 v3.152 절', '「v3.152」' in _readme, _readme[:60])
    ok('A4 README 에 이번 수정 설명(토스트 폭)', 'max-content' in _readme and '가까운 천체' in _readme)
    ok('A5 공지(data-notices)에 3.152', '"v": "3.152"' in _noti, len(_noti))
    ok('A6 단일 파일판에 keep-all 토스트', '.toast {' in _single and 'word-break: keep-all' in _single)
    ok('A7 앱 코드에 가까운 천체 한도 상수', 'LIVE_NEAR_DEG' in _app and '가까운 천체 ' in _app)
    ok('A8 쿠키가 소개 문단을 비켜 감', '.section-sub' in _ui and '.hero-sub' in _ui)
    ok('A9 라이브 안내가 그 줄 위로 뜸(토스트 위치 계산)', "data-screen') === 'live'" in _app and "'#liveQuick'" in _app)


# ───────────────────────────────────────────────── B 토스트
def open_live(br, base, w=390, h=844, mob=True):
    page = 'mobile.html' if w < 700 else 'desktop.html'
    ctx, pg, errs = T.open_page(br, base, page, '#live', viewport=(w, h), mobile=mob)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(900)
    return ctx, pg, errs


def part_b(br, base):
    for (w, h, mob) in DEVICES:
        ctx, pg, errs = open_live(br, base, w, h, mob)
        pg.evaluate("(m) => OneulBam.toast(m)", '남 68° 방향으로 시선을 맞췄습니다.')
        pg.wait_for_timeout(420)
        b = pg.evaluate(TOASTBOX)
        ok('B1 %dx%d 라이브 안내 — 「시야 중앙」 카드를 덮지 않음' % (w, h), b['shown'] and b['hit']['card'] == 0, b['hit'])
        ok('B2 %dx%d 라이브 안내 — ⚙ 조작 줄을 덮지 않음' % (w, h), b['hit']['quick'] == 0, b['hit'])
        ok('B3 %dx%d 라이브 안내 — 하단 탭 바를 덮지 않음' % (w, h), b['hit']['tab'] == 0, b['hit'])
        # 긴 안내 — 예전에는 화면 절반(195px)에 갇혀 4~5줄로 끊겼습니다.
        pg.evaluate("() => OneulBam.toast('태양은 라이브뷰에서 찾을 수 없습니다. ☀️ 태양 카드를 확인하세요. (직접 보면 위험합니다)')")
        pg.wait_for_timeout(400)
        lb = pg.evaluate(TOASTBOX)
        ok('B4 %dx%d 긴 안내 폭 — 화면 절반이 아니라 내용만큼' % (w, h), lb['w'] >= min(lb['vw'] * 0.8, 450), {'w': lb['w'], 'vw': lb['vw']})
        ok('B4b %dx%d 긴 안내 — 3줄 이하 · 낱말 중간 끊김 없음' % (w, h),
           len(lb['lines']) <= 3 and all(len(x) > 2 for x in lb['lines']), lb['lines'])
        ok('B5 %dx%d 안내가 낱말 단위로 끊김(1~2글자만 남는 줄 없음)' % (w, h),
           all(len(x) > 2 for x in b['lines']), b['lines'])
        ok('B6 %dx%d 라이브 안내 콘솔 오류 0' % (w, h), len(errs) == 0, errs[:2])
        # 다른 화면(오늘 밤) — 기본 자리 그대로, 탭 바와 겹치지 않음
        pg.evaluate("window.__views.go('today')")
        pg.wait_for_timeout(600)
        pg.evaluate("() => OneulBam.toast('오늘 밤 하늘을 계산했습니다.')")
        pg.wait_for_timeout(380)
        b2 = pg.evaluate(TOASTBOX)
        ok('B7 %dx%d 다른 화면 안내 — 탭 바·카드와 겹침 0' % (w, h),
           b2['hit']['tab'] == 0 and b2['hit']['card'] == 0, b2['hit'])
        pg.evaluate("() => OneulBam.toast('✨ 별자리를 숨겼습니다 — 별·은하수·행성·달만 보입니다.')")
        pg.wait_for_timeout(400)
        b2 = pg.evaluate(TOASTBOX)
        ok('B8 %dx%d 다른 화면 긴 안내 — 내용만큼 · 두 줄 이하' % (w, h),
           b2['w'] >= min(b2['vw'] * 0.8, 390) and len(b2['lines']) <= 2, {'w': b2['w'], 'vw': b2['vw'], 'lines': b2['lines']})
        pg.evaluate("document.getElementById('toast').classList.remove('show')")
        ctx.close()


# ───────────────────────────────────────────────── C 시야 중앙 카드
def pick_cand(pg):
    return json.loads(pg.evaluate("""() => {
      const c = OneulBam.computeNight(), out = [];
      c.planets.forEach(p => { if (p.hor.alt > 15) out.push({kind:'planet', key:p.key, name:p.name, az:p.hor.az, alt:p.hor.alt}); });
      if (c.moonHor.alt > 15) out.push({kind:'moon', key:'', name:'달', az:c.moonHor.az, alt:c.moonHor.alt});
      return JSON.stringify(out);
    }"""))


def part_c(br, base):
    ctx, pg, errs = open_live(br, base)
    cands = pick_cand(pg)
    if not cands:
        ok('C0 지평선 위 행성·달 후보', False, '없음')
        ctx.close()
        return
    t = max(cands, key=lambda x: x['alt'])
    # 1) 중앙에 잡힘 — 이름 + 방위(회귀)
    pg.evaluate("(t) => LiveSky.setView(t.az, t.alt, 65)", t)
    pg.wait_for_timeout(800)
    b = pg.evaluate(TOASTBOX)
    ok('C1 중앙에 맞추면 「시야 중앙 <이름> · <방위> <고도>°」',
       b['cardHit'] and b['cardTxt'].startswith('시야 중앙 ' + t['name'] + ' · ') and '°' in b['cardTxt'], b['cardTxt'])
    ok('C2 카드 높이 ≤ 40px(한 줄)', b['card']['b'] - b['card']['y'] <= 40, b['card'])
    # 2) 10° 옆 — 「가까운 천체」 찾기 버튼
    #    v3.155 — 시간 의존성 제거: 밤하늘에는 별이 촘촘해 10° 옆이 우연히 별의 「시야 중앙」 잠금
    #    반경(LIVE_CENTER_HIT)에 걸리면 카드가 「시야 중앙 <별>」이 되어 C3~C5 가 그날 밤 하늘에 따라
    #    실패했습니다(제품 문제 아님). 이제 별이 걸리지 않는 옆자리를 차례로 찾아 검사합니다.
    b, spot = None, None
    for daz, dalt in ((10, 0), (-10, 0), (0, 8), (0, -8), (14, 6), (-14, 6), (16, 0), (-16, 0), (20, 0), (-20, 0)):
        pg.evaluate("(t) => LiveSky.setView(t.az + t.daz / Math.max(0.3, Math.cos(t.alt * Math.PI / 180)), t.alt + t.dalt, 65)",
                    {'az': t['az'], 'alt': t['alt'], 'daz': daz, 'dalt': dalt})
        pg.wait_for_timeout(900)
        cand = pg.evaluate(TOASTBOX)
        if cand['cardTxt'].startswith('가까운 천체'):
            b, spot = cand, (daz, dalt)
            break
        if b is None:
            b = cand
    btn = pg.evaluate("""() => { const b = document.querySelector('#liveCenterCard .lc-go');
      return b ? { name: b.getAttribute('data-lc-name'), kind: b.getAttribute('data-lc-kind'), txt: b.textContent.trim(),
                   title: b.getAttribute('title'), pe: getComputedStyle(b).pointerEvents } : null; }""")
    ok('C3 옆자리(별이 없는 쪽) — 「가까운 천체」 버튼이 뜸', bool(btn) and not b['cardHit'],
       {'card': b['cardTxt'], 'btn': btn, 'offset': spot})
    ok('C4 가까운 천체 카드에 각도(°)가 있음', '가까운 천체' in b['cardTxt'] and '°' in b['cardTxt'], b['cardTxt'])
    ok('C5 버튼이 눌릴 수 있음(pointer-events auto)', bool(btn) and btn['pe'] == 'auto', btn)
    pg.screenshot(path=str(SHOT / ('p390_near_%s.png' % ('remote' if REMOTE else 'local'))))
    # 3) 누르면 그 천체 방향으로 시선이 감
    #    v3.155 — 옆자리 찾기로 행성 밖 천체(성단 등)가 잡힐 수 있어, 목표 좌표는 버튼이 걸어 둔
    #    조준 목표(LiveSky.aimState)에서 읽습니다.
    if btn:
        pg.evaluate("() => document.querySelector('#liveCenterCard .lc-go').click()")
        pg.wait_for_timeout(300)
        aim = json.loads(pg.evaluate("""() => { const a = LiveSky.aimState();
          return JSON.stringify({ on: a.on, name: a.name, az: a.az, alt: a.alt }); }"""))
        pg.wait_for_timeout(1000)
        st = json.loads(pg.evaluate("() => { const s = LiveSky.state(); return JSON.stringify({az: s.az, alt: s.alt}); }"))
        b3 = pg.evaluate(TOASTBOX)
        tt = aim if aim.get('az') is not None else (cands[0] if cands else {'az': st['az'], 'alt': st['alt']})
        daz = abs(((st['az'] - tt['az'] + 540) % 360) - 180)
        dalt = abs(st['alt'] - tt['alt'])
        ok('C6 누르면 시선이 그 천체로 (방위 2° · 고도 2° 이내)', daz <= 2 and dalt <= 2,
           {'now': st, 'aim': {'name': aim.get('name'), 'az': round(tt['az'], 1), 'alt': round(tt['alt'], 1)},
            'd': [round(daz, 2), round(dalt, 2)]})
        ok('C7 누른 뒤에는 「시야 중앙 <그 천체>」',
           bool(b3['cardHit']) and b3['cardTxt'].startswith('시야 중앙 '),
           {'card': b3['cardTxt'], 'aim': aim.get('name'), 'btn': btn['name']})
    # 4) 하늘을 넓게 훑어도 카드 문구가 세 가지 중 하나이고 낱말이 끊기지 않음
    seen, bad = set(), []
    for az in range(0, 360, 45):
        for alt in (20, 60):
            pg.evaluate("(v) => LiveSky.setView(v[0], v[1], 65)", [az, alt])
            pg.wait_for_timeout(260)
            x = pg.evaluate(TOASTBOX)
            txt = x['cardTxt']
            if x['cardHit']:
                seen.add('locked')
            elif txt.startswith('가까운 천체'):
                seen.add('near')
            elif '중앙 원에 맞춰' in txt:
                seen.add('hint')
            if not (x['cardHit'] or txt.startswith('가까운 천체') or '중앙 원에 맞춰' in txt):
                bad.append(txt)
    ok('C8 16방향 모두 카드 문구가 「시야 중앙/가까운 천체/안내」 중 하나', not bad, bad[:3])
    ok('C9 「가까운 천체」가 실제로 뜨는 방향이 있음', 'near' in seen, sorted(seen))
    ok('C10 시야 중앙 카드 콘솔 오류 0', len(errs) == 0, errs[:2])
    ctx.close()


# ───────────────────────────────────────────────── D 쿠키
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(2500)
    res = pg.evaluate(r"""() => {
      const sub = document.querySelector('#catalog .section-sub');
      if (!sub) return { miss: 'section-sub' };
      const r = sub.getBoundingClientRect();
      SpaceUI.moveCookieFloat(r.left + Math.min(30, r.width / 2), r.top + Math.min(r.height / 2, 20));
      const cf = document.getElementById('cookieFloat');
      return { cls: cf.className, op: Number(getComputedStyle(cf).opacity), hit: true };
    }""")
    pg.wait_for_timeout(500)
    res2 = pg.evaluate("() => { const cf = document.getElementById('cookieFloat'); return { cls: cf.className, op: Number(getComputedStyle(cf).opacity) }; }")
    ok('D1 쿠키가 도감 소개 문단 위에서 흐려짐(투명도 ≤ .1)', res2['op'] <= 0.1, res2)
    ok('D2 쿠키 콘솔 오류 0', len(errs) == 0, errs[:2])
    ctx.close()


# ───────────────────────────────────────────────── E 회귀
def part_e(br, base):
    srv_page = None
    for (w, h, mob) in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        worst = 0
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(420 if v not in ('live', 'skymap', 'sites') else 1300)
            over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            worst = max(worst, over)
        ok('E1 %dx%d 20화면 가로 넘침 0' % (w, h), worst <= 0, worst)
        ok('E2 %dx%d 콘솔 오류 0' % (w, h), len(errs) == 0, errs[:3])
        if w == 390:
            pg.evaluate("location.hash = '#live'")
            pg.wait_for_timeout(1400)
            pg.evaluate("() => OneulBam.toast('남 68° 방향으로 시선을 맞췄습니다.')")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(SHOT / ('p390_live_toast_%s.png' % ('remote' if REMOTE else 'local'))))
        if w == 1280:
            pg.evaluate("location.hash = '#catalog'")
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(SHOT / ('d1280_catalog_%s.png' % ('remote' if REMOTE else 'local'))))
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
