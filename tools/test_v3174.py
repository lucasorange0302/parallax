#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.173 → v3.174 — 🍪 떠다니는 쿠키의 글자 판정 · 🌆 라이브 하늘 「아직 박명」

  17시 야간 회차. 실브라우저(390)로 두 가지를 재 보니 화면과 사실이 어긋나 있었습니다.
  ① 🍪 떠다니는 쿠키 — 예전에는 `h1`·`.section-head h2`·`.section-sub` 같은 **상자의 네모**만 봤습니다.
     · 도감: 표본 40개 중 40개(100%)가 글자 위였고 **12초 내내** 불투명도 0.06 — 쿠키가 없는 것처럼 사라졌습니다.
     · 기록관: 95%가 글자 위, 7.8초 연속 0.06.
     · 반대로 목록에 없는 글자(첫 방문 지역 안내·탭 이름)는 몰라서 **40px 원이 불투명(.42~.92)하게 글자를 덮었습니다.**
     → 쿠키 원 안의 다섯 점에서 elementsFromPoint + Range.getClientRects 로 **글자 줄 상자**를 직접 재고,
       글자 위에서는 18px(0.45배) · 불투명도 .22, 빈 자리에서는 다시 보이게 했습니다.
  ② 🌆 라이브 하늘 「☀️ 지금은 낮」 — 기준이 해 고도 −17.6°(천문박명 끝) 하나뿐이라
     해가 진 뒤(12/16 서울 17:15)부터 18:49까지도 「지금은 낮」이었습니다(실측 17:40 → 「☀️ 지금은 낮」).
     → 해가 진 뒤에는 「🌆 아직 박명」 + 설명에 천문박명 끝 시각(18:49).
     컴퓨터 「지금 볼 수 있는 것」 카드도 −0.833°~−6°는 「박명」으로 적습니다.

  A 판·소스 계약        — v3.174 · 캐시 2026-12-16.3 · 쿠키 글자 판정 · 박명 두 문턱 · 단일 파일판
  B 🍪 쿠키           — 글자 위 18px/.22 · 빈 자리에서 다시 보임 · 도감 글자 위 비율 · 연속 머묾 · 성능
  C 🌆 박명 칩        — 12:00 낮 · 17:40/18:00 박명(+18:49) · 19:30/22:00 숨김 · 360/390 자리 · 레드라이트 · 컴퓨터 안내
  D 사용 설명서        — 조작 사전 두 칩 · 개수(19·7·2·9) · 넘침 0
  E 전수             — 20화면 × 3기기 가로 넘침 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3174.py
  실서버: python3 tools/test_v3174.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3174_remote' if REMOTE else 'v3174')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
FIXRND = "Math.random = function(){ return 0.42; };"


def J(x):
    return json.loads(x) if isinstance(x, str) else x


def _no_blue(c):
    return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))


# ---------------------------------------------------------------- 계측 JS
SAMPLE = r"""() => {
  function nodeLines(node) {
    var rg = document.createRange(); rg.selectNodeContents(node);
    var out = [], rs = rg.getClientRects();
    for (var i = 0; i < rs.length; i++) if (rs[i].width > 1.5 && rs[i].height > 4) out.push(rs[i]);
    return out;
  }
  function hitAt(x, y) {
    var els = document.elementsFromPoint(x, y);
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (!e || e.nodeType !== 1) continue;
      if (e.id === 'cookieFloat' || (e.closest && e.closest('#cookieFloat'))) continue;
      var tn = [];
      for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) tn.push(n);
      for (var k = 0; k < tn.length; k++) {
        var lines = nodeLines(tn[k]);
        for (var j = 0; j < lines.length; j++) {
          var r = lines[j];
          if (x >= r.left - 1 && x <= r.right + 1 && y >= r.top - 1 && y <= r.bottom + 1)
            return { font: parseFloat(getComputedStyle(e).fontSize),
                     cls: String(e.className || ''), tag: e.tagName,
                     inFv: !!(e.closest && e.closest('#firstVisit')),
                     txt: tn[k].nodeValue.replace(/\s+/g, ' ').trim().slice(0, 20) };
        }
      }
    }
    return null;
  }
  const cf = document.getElementById('cookieFloat');
  if (!cf) return { none: true };
  const cs = getComputedStyle(cf);
  if (cs.display === 'none') return { hidden: true };
  const r = cf.getBoundingClientRect();
  const btn = cf.querySelector('.cookie-float-btn');
  let scale = 1;
  if (btn) {
    const tr = getComputedStyle(btn).transform;
    if (tr && tr !== 'none') {
      const m = tr.match(/matrix\(([^)]+)\)/);
      if (m) { const f = m[1].split(',').map(Number); scale = Math.sqrt(f[0] * f[0] + f[1] * f[1]) || 1; }
    }
  }
  const pts = [[r.left + r.width/2, r.top + r.height/2], [r.left + 6, r.top + 6], [r.right - 6, r.top + 6],
               [r.left + 6, r.bottom - 6], [r.right - 6, r.bottom - 6]];
  let hit = null;
  for (const p of pts) { const h = hitAt(p[0], p[1]); if (h) { hit = h; break; } }
  return { x: Math.round(r.x), y: Math.round(r.y), op: Number(cs.opacity),
           cls: cf.className, scale: Math.round(scale * 1000) / 1000,
           visW: Math.round(r.width * scale), hit: hit };
}"""

CHIP = r"""() => {
  const g = s => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return { t: (e.textContent || '').replace(/\s+/g, ' ').trim(), hidden: !!e.hidden,
             w: Math.round(r.width), h: Math.round(r.height), x: Math.round(r.x), y: Math.round(r.y),
             r: Math.round(r.right), b: Math.round(r.bottom), disp: c.display, color: c.color,
             title: e.getAttribute('title') || '', aria: e.getAttribute('aria-label') || '', cls: e.className }; };
  const chips = [...document.querySelectorAll('.live-hud-top .live-chip')]
    .filter(e => getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 1)
    .map(e => { const r = e.getBoundingClientRect();
      return { id: e.id, x: Math.round(r.x), y: Math.round(r.y), r: Math.round(r.right), b: Math.round(r.bottom) }; });
  return JSON.stringify({ chip: g('#liveDayChip'), hint: g('#liveDayHint'),
    note: g('#liveBestNote'), best: g('#liveBestRow'), chips: chips,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    red: document.body.classList.contains('red') });
}"""

MANUAL = r"""() => {
  const sec = document.getElementById('manual');
  const cats = [...sec.querySelectorAll('.op-cat')].map(c => {
    const h = c.querySelector('.op-cat-head');
    return { label: h ? h.textContent.replace(/\s+/g, ' ').trim() : '',
             badge: Number((c.querySelector('.op-cat-n') || {}).textContent || 0),
             items: c.querySelectorAll('.op-item').length };
  });
  const txt = sec.innerText.replace(/\s+/g, ' ');
  return JSON.stringify({ cats: cats, txt: txt,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""

PROBE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 70));
  });
  return JSON.stringify({ over: over, broken: broken });
}"""


def _overlap(a, b):
    return not (a['r'] <= b['x'] or b['r'] <= a['x'] or a['b'] <= b['y'] or b['b'] <= a['y'])


def _set_time(pg, hhmm):
    pg.evaluate("""(v) => {
      const card = document.getElementById('liveTimeCard');
      if (card && card.hidden) { const b = document.getElementById('liveTimeBtn'); if (b) b.click(); }
      const t = document.getElementById('ltcTime');
      t.value = v; t.dispatchEvent(new Event('change', { bubbles: true }));
    }""", hhmm)
    pg.wait_for_timeout(1100)


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    _patch = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    T.ok('A1 app.js — 판 표기 v3.174 이상 (APP_PATCH ≥ 84)', _patch >= 84 and
         'v3.174' in app, _patch)
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}
    def _vnum(s):
        vs = [(int(a), int(b)) for a, b in re.findall(r'PARALLAX v(\d+)\.(\d+)', s)]
        return max(vs) if vs else (0, 0)
    T.ok('A2 네 판 모두 「PARALLAX v3.174」 이상', all(_vnum(s) >= (3, 174) for s in pages.values()) and
         _vnum(single) >= (3, 174), [p for p, s in pages.items() if _vnum(s) < (3, 174)])
    _swver = re.search(r"var VERSION = '([^']+)';", sw).group(1)
    T.ok('A3 sw.js 캐시 2026-12-16.3 이상', _swver >= '2026-12-16.3', _swver)

    T.ok('A4 space-ui.js — 글자 줄 판정(elementsFromPoint + Range.getClientRects)',
         'function cfTextUnder()' in sui and 'document.elementsFromPoint' in sui
         and 'function cfPointText(x, y)' in sui and 'selectNodeContents(node)' in sui
         and 'cfPointText' in single)
    T.ok('A5 styles.css — 본문 위 18px · 불투명도 .22 (예전 .70)',
         '.cookie-float.is-text { opacity: .22;' in css and 'CFM.scT = bOver ? 0.45 : 1;' in sui)
    T.ok('A6 app.js — 해가 진 뒤(고도 −0.833°) 「🌆 아직 박명」 · 낮 기준(−17.6°)은 그대로',
         'const dayNow = sunAlt > -17.6;' in app and 'const sunUp = sunAlt > -0.833;' in app
         and '🌆 아직 박명' in app and '천문박명 끝 ' in app)
    T.ok('A7 「지금 볼 수 있는 것」 — 낮(−0.833°)과 박명(−6°)을 나눠 적는다',
         'if (r.sunAlt > -0.833)' in app and "note.textContent = '박명';" in app
         and '해는 졌지만 아직 환합니다' in app)
    T.ok('A8 사용 설명서 — 「☀️ 지금은 낮」과 「🌆 아직 박명」 두 칩',
         '☀️ 지금은 낮</kbd><kbd>🌆 아직 박명' in pages['index.html'] and '천문박명' in pages['index.html'])


# ------------------------------------------------------------------ B 🍪 쿠키
def _samples(pg, view, n=14, gap=1100):
    pg.evaluate("location.hash = '#%s'" % view)
    pg.wait_for_timeout(2600)
    out = []
    for _ in range(n):
        out.append(pg.evaluate(SAMPLE))
        pg.wait_for_timeout(gap)
    return out


def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True,
                                init_extra=FIXRND)
    pg.evaluate("try{localStorage.setItem('bw.cookie.hidden.v1','0');}catch(e){}")
    pg.wait_for_timeout(2200)

    rec = _samples(pg, 'records', 14)
    live = [s for s in rec if not s.get('none') and not s.get('hidden')]
    over = [s for s in live if s.get('hit')]
    body = [s for s in over if s['hit']['font'] < 20]
    T.ok('B1 기록관 — 글자 위 표본이 실제로 나온다(검사가 경우를 밟았는지)',
         len(live) >= 10 and len(body) >= 3, {'live': len(live), 'over': len(over), 'body': len(body)})
    calm = [s for s in body if s['op'] <= 0.30 and s['visW'] <= 26]
    T.ok('B2 글자 위(본문) 표본 — 80% 이상이 불투명도 ≤ .30 (전환 중 표본은 뺌)',
         body and len(calm) >= 0.8 * len(body),
         {'calm': len(calm), 'of': len(body), 'ops': [round(s['op'], 2) for s in body]})
    T.ok('B3 글자 위 표본 — 80% 이상이 보이는 원 ≤ 26px (예전 40px)',
         body and len([s for s in body if s['visW'] <= 26]) >= 0.8 * len(body),
         [(s['visW'], s['scale']) for s in body])
    # 연속으로 글자 위에 머문 최장 표본 수
    best = cur = 0
    for s in live:
        cur = cur + 1 if s.get('hit') else 0
        best = max(best, cur)
    T.ok('B4 기록관 — 글자 위 연속 머묾 8표본 이하 (예전 26표본)', best <= 8, {'run': best})

    cat = _samples(pg, 'catalog', 12)
    clive = [s for s in cat if not s.get('none') and not s.get('hidden')]
    cover = [s for s in clive if s.get('hit')]
    free = [s for s in clive if not s.get('hit')]
    T.ok('B5 도감 — 글자 위 표본 40% 이하 (예전 100%)', clive and len(cover) <= 0.4 * len(clive),
         {'over': len(cover), 'of': len(clive)})
    T.ok('B6 빈 자리에서는 쿠키가 다시 보인다(불투명도 ≥ .90)',
         free and all(s['op'] >= 0.90 for s in free), [round(s['op'], 2) for s in free][:8])
    pg.screenshot(path=str(SHOT / ('%s_m390_catalog_cookie.png' % ('r' if REMOTE else 'l'))))

    # 첫 방문 지역 안내 글자 위 — 예전에는 목록에 없어 불투명하게 덮었습니다.
    pg.evaluate("""() => { try { const f = document.getElementById('firstVisit'); if (f) f.hidden = false; } catch (e) {} }""")
    pg.wait_for_timeout(700)
    ban = [s for s in _samples(pg, 'records', 8) if s.get('hit') and s['hit'].get('inFv')]
    T.ok('B7 첫 방문 안내 글자 위에서도 18px·.22 (예전 40px 불투명)',
         not ban or all(s['visW'] <= 26 and s['op'] <= 0.30 for s in ban),
         [(s['visW'], round(s['op'], 2)) for s in ban])

    pg.evaluate("location.hash = '#live'")
    pg.wait_for_timeout(1600)
    T.ok('B8 라이브 하늘에서는 떠다니는 쿠키를 띄우지 않는다(설계 그대로)',
         pg.evaluate("() => { const c = document.getElementById('cookieFloat'); return !c || getComputedStyle(c).display === 'none'; }"))
    fps = J(pg.evaluate("""() => new Promise(res => { let n = 0; const t0 = performance.now();
      function step() { n++; if (performance.now() - t0 < 2000) requestAnimationFrame(step); else res(JSON.stringify({n: n})); }
      requestAnimationFrame(step); })"""))
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(1500)
    fps2 = J(pg.evaluate("""() => new Promise(res => { let n = 0; const t0 = performance.now();
      function step() { n++; if (performance.now() - t0 < 2000) requestAnimationFrame(step); else res(JSON.stringify({n: n})); }
      requestAnimationFrame(step); })"""))
    T.ok('B9 글자 줄 재기가 프레임을 먹지 않는다(2초 rAF ≥ 100)', fps['n'] >= 100 and fps2['n'] >= 100,
         {'live': fps['n'], 'catalog': fps2['n']})
    T.ok('B10 쿠키 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ C 🌆 박명 칩
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)

    _set_time(pg, '12:00')
    d = J(pg.evaluate(CHIP))
    c = d['chip']
    T.ok('C1 12:00 — 「☀️ 지금은 낮」 · is-dusk 없음', c['t'] == '☀️ 지금은 낮' and not c['hidden']
         and 'is-dusk' not in c['cls'] and '지금은 낮입니다' in c['title'], c)
    _set_time(pg, '17:40')
    d17 = J(pg.evaluate(CHIP))
    c17 = d17['chip']
    T.ok('C2 17:40(일몰 뒤) — 「🌆 아직 박명」 · is-dusk · 설명에 천문박명 끝 시각',
         c17['t'] == '🌆 아직 박명' and not c17['hidden'] and 'is-dusk' in c17['cls']
         and '천문박명 끝' in c17['title'] and re.search(r'\d\d:\d\d', c17['title']) is not None, c17)
    T.ok('C3 17:40 — 칩 설명이 「낮」이라고 하지 않는다', '지금은 낮' not in c17['title'], c17['title'][:80])
    _set_time(pg, '18:00')
    c18 = J(pg.evaluate(CHIP))['chip']
    T.ok('C4 18:00 — 「🌆 아직 박명」 유지', c18['t'] == '🌆 아직 박명' and not c18['hidden'], c18['t'])
    _set_time(pg, '19:30')
    c19 = J(pg.evaluate(CHIP))['chip']
    T.ok('C5 19:30(천문박명 끝 뒤) — 칩 숨김', c19['hidden'] and c19['disp'] == 'none', c19)
    pg.screenshot(path=str(SHOT / ('%s_m390_live_1930.png' % ('r' if REMOTE else 'l'))))

    _set_time(pg, '17:40')
    pg.wait_for_timeout(600)
    d = J(pg.evaluate(CHIP))
    c = d['chip']
    others = [x for x in d['chips'] if x['id'] != 'liveDayChip']
    T.ok('C6 390 — 칩 81×25 · 다른 칩과 겹침 0 · 가로 넘침 0',
         c['w'] == 81 and c['h'] == 25 and all(not _overlap(c, o) for o in others) and d['over'] == 0,
         {'chip': [c['w'], c['h'], c['x'], c['y']], 'others': others})
    T.ok('C7 390 — 「지금 볼 수 있는 것」 카드가 「박명」으로 적는다(낮 아님)',
         d['note'] and d['note']['t'] == '박명', d['note'] and d['note']['t'])
    pg.screenshot(path=str(SHOT / ('%s_m390_live_1740.png' % ('r' if REMOTE else 'l'))))

    pg.evaluate("document.body.classList.add('red')")
    pg.wait_for_timeout(400)
    dred = J(pg.evaluate(CHIP))
    T.ok('C8 레드라이트 — 박명 칩 글자·배경 파란 우세 0',
         _no_blue(dred['chip']['color']) and dred['red'], dred['chip']['color'])
    pg.evaluate("document.body.classList.remove('red')")
    pg.evaluate("document.getElementById('liveDayChip').click()")
    pg.wait_for_timeout(700)
    T.ok('C9 칩을 누르면 하늘 시각 카드가 열린다',
         pg.evaluate("() => !document.getElementById('liveTimeCard').hidden"))
    pg.evaluate("() => { const b = document.getElementById('ltcClose'); if (b) b.click(); }")

    # 360
    ctx2 = br.new_context(viewport={'width': 360, 'height': 800}, is_mobile=True, has_touch=True,
                          locale='ko-KR', timezone_id='Asia/Seoul')
    pg2 = ctx2.new_page()
    pg2.goto(base + '/mobile.html#live', wait_until='load')
    try:
        pg2.wait_for_load_state('networkidle', timeout=8000)
    except Exception:
        pass
    pg2.wait_for_timeout(2200)
    _set_time(pg2, '17:40')
    d2 = J(pg2.evaluate(CHIP))
    c2 = d2['chip']
    others2 = [x for x in d2['chips'] if x['id'] != 'liveDayChip']
    T.ok('C10 360 — 칩 자리 · 겹침 0 · 가로 넘침 0',
         not c2['hidden'] and all(not _overlap(c2, o) for o in others2) and d2['over'] == 0,
         {'chip': [c2['w'], c2['h'], c2['x'], c2['y']], 'chips': d2['chips']})
    pg2.screenshot(path=str(SHOT / ('%s_m360_live_1740.png' % ('r' if REMOTE else 'l'))))
    ctx2.close()

    # 컴퓨터 1280 — 칩 없음 · 안내 문구
    ctx3 = br.new_context(viewport={'width': 1280, 'height': 800}, locale='ko-KR', timezone_id='Asia/Seoul')
    pg3 = ctx3.new_page()
    pg3.goto(base + '/desktop.html#live', wait_until='load')
    try:
        pg3.wait_for_load_state('networkidle', timeout=8000)
    except Exception:
        pass
    pg3.wait_for_timeout(2200)
    _set_time(pg3, '18:00')
    d3 = J(pg3.evaluate(CHIP))
    txt = (d3['hint'] or {}).get('t', '')
    T.ok('C11 1280 — 칩은 띄우지 않고 안내가 「아직 박명」 + 천문박명 끝 시각',
         (d3['chip'] or {}).get('disp') == 'none' and '아직 박명' in txt and '18:49' in txt, txt[:120])
    T.ok('C12 박명 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()
    ctx3.close()


# ------------------------------------------------------------------ D 사용 설명서
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    d = J(pg.evaluate(MANUAL))
    live_cat = [c for c in d['cats'] if '라이브' in c['label']]
    T.ok('D1 조작 사전 — 라이브 묶음에 「🌆 아직 박명」 항목', '🌆 아직 박명' in d['txt'] and
         '☀️ 지금은 낮' in d['txt'], [c['label'] for c in d['cats']][:3])
    counts = [c['items'] for c in d['cats']]
    T.ok('D2 배지 = 항목 수 (라이브 19 · 지도 7 · 2 · 9)', counts == [19, 7, 2, 9] and
         all(c['badge'] == c['items'] for c in d['cats']), counts)
    T.ok('D3 사용 설명서 가로 넘침 0', d['over'] == 0, d['over'])
    T.ok('D4 설명서 콘솔 오류 0', not errs, errs[:3])
    pg.screenshot(path=str(SHOT / ('%s_m390_manual.png' % ('r' if REMOTE else 'l'))))
    ctx.close()


# ------------------------------------------------------------------ E 전수
def part_e(br, base):
    devs = [(390, 844, True, 'mobile.html'), (360, 800, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]
    bad = []
    errall = []
    for (w, h, mob, page) in devs:
        ctx, pg, errs = T.open_page(br, base, page, '#' + VIEWS[0], viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1400)
            r = J(pg.evaluate(PROBE))
            if r['over'] > 0 or r['broken']:
                bad.append((w, h, v, r['over'], r['broken'][:2]))
        if errs:
            errall.append(((w, h), errs[:3]))
        ctx.close()
    T.ok('E1 20화면 × 3기기 — 가로 넘침 0 · 깨진 이미지 0', not bad, bad[:5])
    T.ok('E2 20화면 × 3기기 — 콘솔 오류 0', not errall, errall[:3])


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        part_a()
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            part_b(br, base)
            part_c(br, base)
            part_d(br, base)
            part_e(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n%s — %d/%d' % ('실서버' if REMOTE else '로컬', good, len(T.RES)))
    for r in T.RES:
        if not r['ok']:
            print('  FAIL', r['name'], json.dumps(r['detail'], ensure_ascii=False)[:300])


if __name__ == '__main__':
    main()
