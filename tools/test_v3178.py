#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.177 → v3.178 — 📍 폰에서 관측지 이름이 잘리던 것 · 🔤 좁은 칸의 안내 문구 · 🗺️ 범례 대비 · 조사

  02시 야간 회차. **20개 화면 × 5기기**(360·390·402·768·1024·1280)를 실브라우저로 열어
  겉은 이상이 없던(가로 넘침 0 · 콘솔 오류 0 · 깨진 이미지 0) 가운데, **선택 상자·입력칸 안의
  글자 폭**을 글꼴 계산값으로 재어 잘림을 찾았습니다.

    ① 📍 시·군·구 선택 상자 — 폰에서 「내 위치」와 반 칸씩 나눠 써 글자 자리가 95~110px 뿐이었고,
       34곳 관측 명소 이름(최장 「서산 류방택천문기상과학관」 196px)과 시·군·구 이름
       (「동대문구 · Bortle 8」 128px)이 거의 다 잘렸습니다(360 실측 25~31/26~35개, 390 18~29개).
       → 시·도 + 「내 위치」를 한 줄, 시·군·구는 제 줄을 다 쓰게(390 282px · 360 252px) → 잘림 0.
       데스크톱 1280도 시·군·구 229 → 268px 로 늘려 잘리던 3곳을 없앴습니다.
    ② 🔤 좁은 칸의 안내 문구 — 「서울 시·군·구 선택」 → 「시·군·구 선택」 · 「🏕️ 전국 관측 명소
       (34곳)」 → 「🏕️ 관측 명소」 · 내 사진 찾기(240px) → 「촬영지 · 제목으로 찾기」 ·
       학습관 검색(256px) → 「예: 연주시차, v = H₀d, 흑점」.
    ③ 🗺️ 지도 범례 「정보 없음」 — 3.37:1(작은 글자 기준 4.5:1 미달) → 5.3:1, 레드라이트 3.2 → 5.0.
    ④ 🇰🇷 이름 뒤 조사 — 「서산 류방택천문기상과학관로」 → 「…과학관으로」 (ㄹ·받침 없음은 「로」).

  A 판·소스 계약      — v3.178 · 캐시 2026-12-17.2 · flex 배치 · 새 문구 · 조사 · 범례 색
  B 선택 상자 글자     — 360·390·402·1280 시·도 17그룹 전 옵션 잘림 0 · 고른 명소 이름 잘림 0
  C 배치              — 시·도+내 위치 한 줄 · 시·군·구 제 줄 · 날짜·시각 한 줄 · 기기 폭별 넘침 0
  D 안내 문구          — 사진 찾기·학습관 검색 안내가 칸 안에 들어오는가
  E 범례 대비          — 일반·레드라이트 모두 4.5:1 위
  F 전수              — 20화면 × 3기기 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3178.py
  실서버: python3 tools/test_v3178.py https://parallax-kr.vercel.app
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3178_remote' if REMOTE else 'v3178')
SHOT.mkdir(parents=True, exist_ok=True)
TAG = 'r_' if REMOTE else ''

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def J(x):
    return json.loads(x) if isinstance(x, str) else x


# ────────────────────────────────────────────── 계측 JS
# 시·도 하나를 고른 뒤 그 시·군·구/명소 옵션 전체의 글자 폭과 칸 안쪽 폭을 잽니다.
OPTIONS = r"""(prov) => {
  const s = document.getElementById('provinceSelect');
  const d = document.getElementById('districtSelect');
  let cur = '';
  if (prov === null) { cur = d.selectedOptions[0] ? d.selectedOptions[0].textContent : ''; }
  else { s.value = prov; s.dispatchEvent(new Event('change', { bubbles: true })); }
  const cs = getComputedStyle(d), r = d.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = (cs.fontStyle || 'normal') + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const ls = parseFloat(cs.letterSpacing) || 0;
  const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  const avail = r.width - pad - 34;             /* 34 = 브라우저가 그리는 드롭다운 화살표 몫 */
  const opts = [...(prov === null ? [] : d.options)].map(o => ({ t: o.textContent, w: c.measureText(o.textContent).width + ls * o.textContent.length }));
  const cut = opts.filter(o => o.w > avail + 1.5);
  return JSON.stringify({ prov: prov, w: Math.round(r.width), avail: Math.round(avail), n: opts.length,
    cut: cut.length, worst: cut.sort((a, b) => b.w - a.w).slice(0, 2).map(o => [o.t, Math.round(o.w)]),
    cur: cur, curW: cur ? Math.round(c.measureText(cur).width + ls * cur.length) : 0 });
}"""

# 「내 위치」를 눌러 자동 위치가 켜진 상태(글자가 가장 길 때)의 시·도 칸 폭
GEO_ON = r"""() => {
  const s = document.getElementById('provinceSelect');
  const g = document.getElementById('btnGeo');
  const lab = document.getElementById('geoLabel');
  const oldText = lab ? lab.textContent : '';
  if (lab) lab.textContent = '내 위치 · 자동';
  if (g) g.classList.add('is-on');
  const cs = getComputedStyle(s), r = s.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = (cs.fontStyle || 'normal') + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const sp = getComputedStyle(g);
  const widest = [...s.options].map(o => c.measureText(o.textContent).width).sort((a, b) => b - a)[0];
  const out = { provW: Math.round(r.width), provAvail: Math.round(r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 34),
    widest: Math.round(widest), geoW: Math.round(g.getBoundingClientRect().width),
    geoFit: Math.round(g.scrollWidth) <= Math.round(g.getBoundingClientRect().width) + 1,
    label: lab ? lab.textContent : '' };
  if (lab) lab.textContent = oldText;
  if (g) g.classList.remove('is-on');
  return JSON.stringify(out);
}"""

LAYOUT = r"""() => {
  const y = s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return Math.round(r.y + r.height); };
  const box = s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect();
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), b: Math.round(r.bottom) }; };
  const p = document.getElementById('controlPanel');
  return JSON.stringify({ prov: box('#provinceSelect'), dist: box('#districtSelect'), geo: box('#btnGeo'),
    date: box('#dateInput'), time: box('#timeInput'),
    panelOver: p ? Math.max(0, p.scrollWidth - p.clientWidth) : 0,
    rowOver: (() => { const r = document.querySelector('.control-row-region'); return r ? Math.max(0, r.scrollWidth - r.clientWidth) : 0; })() });
}"""

# 입력칸 안내 문구(placeholder)가 칸 안에 들어오는가 — CSS 패딩을 뺀 안쪽 폭과 글꼴 계산 폭
PH = r"""(sel) => {
  const el = document.querySelector(sel);
  if (!el) return JSON.stringify({ missing: sel });
  const cs = getComputedStyle(el), r = el.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = (cs.fontStyle || 'normal') + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const ls = parseFloat(cs.letterSpacing) || 0;
  const t = (el.getAttribute('placeholder') || el.value || '').trim();
  /* 안쪽 아이콘(🔍)이 있으면 그 몫 24px 을 더 뺍니다 */
  const icon = el.closest('.lu-search, .ms-search, .search-box') && el.parentElement &&
    getComputedStyle(el.parentElement).position === 'relative' ? 24 : 0;
  const avail = r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - icon;
  return JSON.stringify({ sel: sel, txt: t, w: Math.round(r.width), avail: Math.round(avail),
    need: Math.round(c.measureText(t).width + ls * t.length) });
}"""

CONTRAST = r"""(pairs) => {
  const lum = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(+m[0]) + 0.7152 * f(+m[1]) + 0.0722 * f(+m[2]); };
  return JSON.stringify(pairs.map(p => { const a = lum(p[0]), b = lum(p[1]);
    return { fg: p[0], bg: p[1], ratio: a === null || b === null ? null :
      Math.round(((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)) * 100) / 100 }; }));
}"""

LEGEND = r"""() => {
  const el = document.querySelector('.krmap-legend .krl-key.kr-t0');
  if (!el) return JSON.stringify({ missing: true });
  const bg = (() => { for (let p = el; p; p = p.parentElement) { const c = getComputedStyle(p).backgroundColor;
      const m = String(c).match(/[\d.]+/g); if (m && (m.length < 4 || +m[3] >= .85)) return c; }
    return getComputedStyle(document.body).backgroundColor; })();
  return JSON.stringify({ color: getComputedStyle(el).color, bg: bg, txt: (el.textContent || '').trim() });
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


# ────────────────────────────────────────────── A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    pages = {p: (ROOT / p).read_text(encoding='utf-8') for p in ('index.html', 'mobile.html', 'desktop.html')}
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    nd = (ROOT / 'data-notices.js').read_text(encoding='utf-8')

    # v3.179 — 이 검사는 「이번 판이 v3.178 이상인가」만 봅니다(판이 오를 때마다 고치지 않게).
    _rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    _patch = int(re.search(r"const APP_PATCH = '(\d+)'", app).group(1))
    T.ok('A1 app.js — 판 표기 v3.178 이상 (APP_PATCH ≥ 88)',
         (_rel > 39 or (_rel == 39 and _patch >= 88)) and 'v3.178' in app, {'rel': _rel, 'patch': _patch})
    _label = 'PARALLAX v%d.%d' % (_rel // 10, (_rel % 10) * 10 + _patch)
    T.ok('A2 네 판 모두 「%s」' % _label,
         all(_label in s for s in pages.values()) and _label in single,
         [p for p, s in pages.items() if _label not in s])
    # v3.184 — 뒤 회차가 날짜를 넘겨도 통과하도록 '연·월·일·번호' 로 비교합니다.
    _m = re.search(r"var VERSION = '(\d{4})-(\d\d)-(\d\d)\.(\d+)'", sw)
    T.ok('A3 sw.js 캐시 2026-12-17.2 이상',
         bool(_m) and tuple(int(x) for x in _m.groups()) >= (2026, 12, 17, 2),
         re.search(r"var VERSION = '([^']+)'", sw).group(1))

    T.ok('A4 layout-mobile — 관측지 줄이 flex(시·도 / 시·군·구 / 내 위치 / 날짜·시각 각 한 줄)',
         re.search(r'\.control-row-region \{\s*display: flex; flex-wrap: wrap; gap: 8px; align-items: flex-end;', lm) is not None
         and '.control-row-region > .field-prov { flex: 1 1 100%; order: 1; }' in lm
         and '.control-row-region > .field-dist { flex: 1 1 100%; order: 2; max-width: 100%; }' in lm
         and '.control-row-region > #btnGeo {\n  flex: 1 1 100%; order: 3;' in lm
         and '.control-row-region > .field-date { flex: 1 1 110px; order: 4; }' in lm)

    T.ok('A5 layout-desktop — 1280 시·군·구 몫 확대 · 1279 이하는 3줄',
         'minmax(190px, 1.02fr) minmax(190px, 1.28fr) auto minmax(148px, .74fr) minmax(138px, .7fr)' in ld
         and '@media (max-width: 1279px)' in ld
         and 'grid-template-areas: "prov dist" "date time" "geo geo";' in ld)

    T.ok('A6 app.js — 시·도·시·군·구 이름 문구(시·군·구 선택 · 🏕️ 관측 명소 · 명소 N곳에서 고르기)',
         "'<option value=\"\">시·군·구 선택</option>'" in app
         and '🏕️ 관측 명소</option>' in app
         and "'<option value=\"\">관측 명소 ' + D.sites.length + '곳에서 고르기</option>'" in app
         and 'esc(prov.short) + \' 시·군·구 선택\'' not in app)

    T.ok('A7 내 사진 찾기 안내 — 「촬영지 · 제목으로 찾기」(index·mobile·desktop·단일판)',
         all('placeholder="촬영지 · 제목으로 찾기"' in s for s in pages.values())
         and 'placeholder="촬영지 · 제목으로 찾기"' in single
         and '관측 대상 · 촬영지 · 제목으로 찾기' not in pages['index.html'])

    T.ok('A8 학습관 검색 안내 — 「예: 연주시차, v = H₀d, 흑점」',
         'placeholder="예: 연주시차, v = H₀d, 흑점"' in learn and '적색편이, v = H₀d' not in learn)

    T.ok('A9 지도 범례 「정보 없음」 대비 — 일반 #7f8899 · 레드라이트 #b3775f',
         '.krl-key.kr-t0 { color: #7f8899; }' in css and '.krl-score.kr-t0 { color: #7f8899; }' in css
         and 'body.red .krl-key.kr-t0, body.red .krl-score.kr-t0 { color: #b3775f; }' in css)

    T.ok('A10 조사 — roJosa(ㄹ·받침 없음 「로」 / 그 밖 「으로」) + 관측지 바꿈 안내에 사용',
         'function roJosa(word)' in app and "jong === 0 || jong === 8" in app
         and "s.name + roJosa(s.name) + ' 관측지를 바꿨습니다.'" in app
         and "s.name + '로 관측지를 바꿨습니다.'" not in app)

    # v3.180 — 판 고정 해제: README·공지에 v3.178 회차 기록이 남아 있으면 통과
    T.ok('A11 README 에 v3.178 회차 기록이 있다',
         readme.lstrip().startswith('## ') and '## 2026-12-17 02시 야간 대규모 업데이트' in readme and '「v3.178」' in readme,
         readme[:90])
    T.ok('A12 공지사항(data-notices)에 v3.178 항목이 있다', '"v": "3.178"' in nd,
         nd.split('items', 1)[1][:160])
    T.ok('A13 단일 파일판도 같은 규칙 — data-single 560px 이하에서 관측지 줄을 한 줄씩',
         'html[data-single="1"] .control-row-region > .field { flex: 1 1 100%; max-width: 100%; }' in single
         and '@media (max-width: 560px)' in single)


# ────────────────────────────────────────────── B 선택 상자 글자
def part_b(br, base):
    # 17개 시·도 그룹 전부 — 폰 3폭
    for (w, h) in [(360, 800), (390, 844), (402, 874)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, h), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                    "localStorage.setItem('bw.cookie.hidden.v1','1');"
                    "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                    "}catch(e){}")
        pg.wait_for_timeout(1600)
        provs = pg.evaluate("() => [...document.querySelectorAll('#provinceSelect option')].map(o => o.value)")
        bad = {}
        worst = 0
        n_opt = 0
        for pid in provs:
            d = J(pg.evaluate(OPTIONS, pid))
            n_opt += d['n']
            worst = max(worst, d['avail'])
            if d['cut']:
                bad[pid] = d['worst']
        T.ok('B1 %dx%d — 시·도 %d그룹 · 옵션 %d개 글자 잘림 0 (글자 자리 %dpx)'
             % (w, h, len(provs), n_opt, worst), not bad, bad)
        # 기본 상태(서울 · 안내 문구)도 칸 안
        d = J(pg.evaluate(OPTIONS, 'p:seoul'))
        T.ok('B2 %dx%d — 「시·군·구 선택」 안내가 칸 안(필요 %dpx / 자리 %dpx)'
             % (w, h, 92, d['avail']), d['avail'] >= 92 + 2, d['avail'])
        # 가장 긴 명소 이름을 고른 상태
        d = J(pg.evaluate("""() => {
          const s = document.getElementById('provinceSelect'); s.value = 'spots'; s.dispatchEvent(new Event('change'));
          const sel = document.getElementById('districtSelect');
          const o = [...sel.options].find(o => o.textContent.indexOf('서산 류방택') >= 0);
          sel.value = o.value; sel.dispatchEvent(new Event('change'));
          const cs = getComputedStyle(sel), r = sel.getBoundingClientRect();
          const c = document.createElement('canvas').getContext('2d'); c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
          const t = sel.selectedOptions[0].textContent;
          return JSON.stringify({ t: t, need: Math.round(c.measureText(t).width),
            avail: Math.round(r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 34) });
        }"""))
        T.ok('B3 %dx%d — 고른 이름 「%s」가 칸 안(필요 %dpx / 자리 %dpx)'
             % (w, h, d['t'], d['need'], d['avail']), d['need'] <= d['avail'] - 1, d)
        if w == 390:
            pg.wait_for_timeout(900)
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(300)
            try:
                pg.query_selector('#controlPanel').screenshot(path=str(SHOT / (TAG + 'm390_picker_spot.png')))
            except Exception:
                pass
        # 「내 위치 · 자동」이 켜져 글자가 가장 길 때도 시·도 칸이 넉넉한가
        g = J(pg.evaluate(GEO_ON))
        T.ok('B4 %dx%d — 「내 위치 · 자동」일 때 시·도 칸 자리 %dpx ≥ 가장 긴 시·도 이름 %dpx'
             % (w, h, g['provAvail'], g['widest']), g['widest'] <= g['provAvail'],
             {'need': g['widest'], 'avail': g['provAvail'], 'geoW': g['geoW'], 'geoFit': g['geoFit']})
        T.ok('B5 %dx%d 과정 콘솔 오류 0' % (w, h), not errs, errs[:3])
        ctx.close()

    # 데스크톱 1280 — 같은 잣대
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                "}catch(e){}")
    pg.wait_for_timeout(1600)
    provs = pg.evaluate("() => [...document.querySelectorAll('#provinceSelect option')].map(o => o.value)")
    bad = {}
    for pid in provs:
        d = J(pg.evaluate(OPTIONS, pid))
        if d['cut']:
            bad[pid] = d['worst']
    T.ok('B6 1280 — 시·도 %d그룹 옵션 글자 잘림 0' % len(provs), not bad, bad)
    g = J(pg.evaluate(GEO_ON))
    T.ok('B7 1280 — 「내 위치 · 자동」일 때도 시·도 자리 %dpx ≥ %dpx' % (g['provAvail'], g['widest']),
         g['widest'] <= g['provAvail'], g)
    try:
        pg.query_selector('#controlPanel').screenshot(path=str(SHOT / (TAG + 'd1280_picker.png')))
    except Exception:
        pass
    T.ok('B8 1280 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 단일 파일판(패럴랙스지도.html) — 폰에서도 시·군·구가 제 줄을 다 쓰는가
    ctx, pg, errs = T.open_page(br, base, '패럴랙스지도.html', '#today', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(2000)
    d = J(pg.evaluate("""() => {
      const p = document.getElementById('controlPanel');
      const s = document.getElementById('provinceSelect');
      s.value = 'spots'; s.dispatchEvent(new Event('change'));
      const sel = document.getElementById('districtSelect');
      const cs = getComputedStyle(sel), r = sel.getBoundingClientRect();
      const c = document.createElement('canvas').getContext('2d');
      c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
      const widest = Math.round(Math.max(...[...sel.options].map(o => c.measureText(o.textContent).width)));
      return JSON.stringify({ single: document.documentElement.getAttribute('data-single'),
        panel: Math.round(p.getBoundingClientRect().width), dist: Math.round(r.width),
        avail: Math.round(r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 34),
        widest: widest, over: Math.max(0, p.scrollWidth - p.clientWidth) });
    }"""))
    T.ok('B9 단일 파일판 390 — 시·군·구 폭 %dpx(자리 %d) ≥ 가장 긴 이름 %dpx · 넘침 0'
         % (d['dist'], d['avail'], d['widest']),
         d['single'] == '1' and d['widest'] <= d['avail'] and d['over'] == 0, d)
    T.ok('B10 단일 파일판 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ────────────────────────────────────────────── C 배치
def part_c(br, base):
    for (w, h) in [(360, 800), (390, 844), (402, 874)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, h), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                    "localStorage.setItem('bw.cookie.hidden.v1','1');"
                    "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                    "}catch(e){}")
        pg.wait_for_timeout(1500)
        d = J(pg.evaluate(LAYOUT))
        T.ok('C1 %dx%d — 시·도(y%d) → 시·군·구(y%d) → 내 위치(y%d) 차례로 한 줄씩'
             % (w, h, d['prov']['y'], d['dist']['y'], d['geo']['y']),
             d['dist']['y'] > d['prov']['y'] + 20 and d['geo']['y'] > d['dist']['y'] + 20
             and d['date']['y'] > d['geo']['y'] + 20, d)
        T.ok('C2 %dx%d — 시·도·시·군·구·내 위치가 각각 제 줄을 다 씀(폭 %d/%d/%d)'
             % (w, h, d['prov']['w'], d['dist']['w'], d['geo']['w']),
             all(x['w'] >= d['dist']['w'] - 1 for x in (d['prov'], d['dist'], d['geo'])) and d['dist']['w'] >= w - 54 - 2,
             {'prov': d['prov']['w'], 'dist': d['dist']['w'], 'geo': d['geo']['w'], 'panel': w - 54})
        T.ok('C3 %dx%d — 날짜·시각이 한 줄(%d/%d) · 넘침 0(패널 %d · 줄 %d)'
             % (w, h, d['date']['y'], d['time']['y'], d['panelOver'], d['rowOver']),
             d['date']['y'] == d['time']['y'] and d['panelOver'] == 0 and d['rowOver'] == 0, d)
        T.ok('C4 %dx%d — 「내 위치」 높이 %dpx · 누를 수 있는 크기' % (w, h, d['geo']['h']), d['geo']['h'] >= 44, d['geo'])
        if w == 390:
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(SHOT / (TAG + 'm390_picker_open.png')))
        T.ok('C5 %dx%d 과정 콘솔 오류 0' % (w, h), not errs, errs[:3])
        ctx.close()

    for (w, h, mob, page) in [(768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(1400)
        d = J(pg.evaluate(LAYOUT))
        T.ok('C6 %dx%d — 관측지 줄 넘침 0(패널 %d · 줄 %d)' % (w, h, d['panelOver'], d['rowOver']),
             d['panelOver'] == 0 and d['rowOver'] == 0, d)
        if w == 1280:
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(SHOT / (TAG + 'd1280_today.png')))
        ctx.close()


# ────────────────────────────────────────────── D 안내 문구
def part_d(br, base):
    for (w, h) in [(360, 800), (390, 844), (402, 874)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mysky', viewport=(w, h), mobile=True)
        pg.wait_for_timeout(1600)
        d = J(pg.evaluate(PH, '#msSearch'))
        T.ok('D1 %dx%d — 내 사진 찾기 안내가 칸 안(필요 %dpx / 자리 %dpx): %s'
             % (w, h, d['need'], d['avail'], d['txt']), d['need'] <= d['avail'] - 2, d)
        pg.evaluate("location.hash = '#learn'")
        pg.wait_for_timeout(1400)
        d2 = J(pg.evaluate(PH, '#luSearch'))
        T.ok('D2 %dx%d — 학습관 검색 안내가 칸 안(필요 %dpx / 자리 %dpx): %s'
             % (w, h, d2['need'], d2['avail'], d2['txt']), d2['need'] <= d2['avail'] - 2, d2)
        if w == 390:
            pg.evaluate("location.hash = '#mysky'")
            pg.wait_for_timeout(1200)
            try:
                pg.screenshot(path=str(SHOT / (TAG + 'm390_mysky_search.png')),
                              clip={'x': 10, 'y': 340, 'width': 370, 'height': 100})
            except Exception:
                pass
        T.ok('D3 %dx%d 과정 콘솔 오류 0' % (w, h), not errs, errs[:3])
        ctx.close()


# ────────────────────────────────────────────── E 범례 대비
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(2000)
    d = J(pg.evaluate(LEGEND))
    c = J(pg.evaluate(CONTRAST, [[d.get('color', 'rgb(127,136,153)'), d.get('bg', 'rgb(5,7,15)')]]))
    T.ok('E1 일반 모드 — 지도 범례 「정보 없음」 대비 %.2f:1 ≥ 4.5 (%s / %s)'
         % (c[0]['ratio'] or 0, d.get('color'), d.get('bg')), (c[0]['ratio'] or 0) >= 4.5, c[0])
    pg.keyboard.press('r')
    pg.wait_for_timeout(700)
    d2 = J(pg.evaluate(LEGEND))
    c2 = J(pg.evaluate(CONTRAST, [[d2.get('color', 'rgb(179,119,95)'), d2.get('bg', 'rgb(8,0,0)')]]))
    T.ok('E2 레드라이트 — 같은 자리 대비 %.2f:1 ≥ 4.5 (%s / %s)'
         % (c2[0]['ratio'] or 0, d2.get('color'), d2.get('bg')), (c2[0]['ratio'] or 0) >= 4.5, c2[0])
    try:
        pg.query_selector('.krmap-legend').screenshot(path=str(SHOT / (TAG + 'm390_legend_red.png')))
    except Exception:
        pass
    T.ok('E3 과정 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ────────────────────────────────────────────── F 전수
def part_f(br, base):
    fails = []
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                    "localStorage.setItem('bw.cookie.hidden.v1','1');"
                    "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                    "}catch(e){}")
        bad = {}
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
            r = J(pg.evaluate(PROBE))
            if r['over'] > 0 or r['broken']:
                bad[v] = r
        if bad:
            fails.append((w, h, bad))
        if errs:
            fails.append((w, h, {'errs': errs[:3]}))
        ctx.close()
    T.ok('F1 20화면 × 3기기 — 가로 넘침 0 · 깨진 이미지 0 · 콘솔 오류 0', not fails, fails[:2])


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    part_a()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            part_b(br, base)
            part_c(br, base)
            part_d(br, base)
            part_e(br, base)
            part_f(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n%d/%d 통과' % (good, len(T.RES)))
    if good != len(T.RES):
        print('실패:', [r['name'] for r in T.RES if not r['ok']])
        sys.exit(1)


if __name__ == '__main__':
    main()
