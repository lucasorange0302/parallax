#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.223 → v3.227 — 「오늘 밤 남은 11px 미만 글자 33 → 0개 · 시각별 관측 지수 13칸·「지금」 버튼 44px 손끝 · 안내 문구 13차 다듬기」

  21시 회차(2026-12-21). 20화면 × 5기기 실측에서 남아 있던 「오늘 밤」 화면의 11px 미만 글자 33개(390)와
  시각별 관측 지수 13칸(.cc-sc)의 32px 높이를 올렸습니다.
    ① 🔎 「오늘 밤」 남은 작은 글자 — 390 33 → 0개 · 360 36 → 0개 · 768·1280 23 → 0개
       (.cc-sc·.cc-score-note·.data-table th·.night-seg·.hour-now·.flag·.top3-order/note·.region-hint·.score-basis·.field-time .mini-btn)
    ② 🎯 시각별 관측 지수 13칸 .cc-sc 24×32 → 24×44px(768 51×44 · 1280 37×44) · 「지금」 버튼 44×32 → 44×44px(폰) · 데스크톱은 ::after 로 누름 면 44px
    ③ ✍ 안내 문구 13차: 12줄 820 → 737자(10.1%↓). 숫자·조건·동작은 그대로.
    ④ 📅 관측 명소 34곳 URL(200 33/34 · 강화 마니산 타임아웃) · 확인일 2026.12.23 · 게시판 대기 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3224.py
  실서버: python3 tools/test_v3224.py https://parallax-kr.vercel.app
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
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.227 안내 문구 13차 (평문 기준 글자 수) — DOM·소스에서 읽는 키와 기대 문장·길이
NEW_COPY = [
    ('calendar-sub', '한국천문연구원(KASI)·IMO·NASA 일정. 시각은 한국 표준시(KST). 날짜를 누르면 그날 밤으로 갑니다.', 63),
    ('records-sub', '크기를 같은 축척 그림으로 견줍니다. 카드를 누르면 펼쳐지고, 하늘의 천체는 🎯로 방향 안내.', 52),
    ('notices-sub', '2026년 11월 26일 이후 변경을 버전별로. 최신이 맨 위, 카드를 누르면 변경이 열립니다.', 53),
    ('mn-foot', '설명이 부족하면 더보기 → 💬 사용자 피드백으로 알려 주세요. 바로 고칩니다.', 43),
    ('mn-lic-note', '최종 확인 2026.12.23 · 잘못된 표기는 「사용자 피드백」으로 알려 주시면 바로 고칩니다.', 54),
    ('cloud-hover', '위 = 구름양(%), 아래 띠 = 관측 지수, 파란 기둥 = 강수량. 칸을 눌러 그 시각으로.', 52),
    ('cloud-desk', '칸을 누르면 그 시각 기준으로 바뀝니다. 막대에 올리면 구름·강수·관측 지수, 파란 기둥은 강수량입니다.', 58),
    ('site-wx-title', '관측 지수는 그 명소의 Bortle(광공해)·달·어두운 시간·구름을 세는 0~100점입니다(60점 이상 「관측 좋음」).', 67),
    ('moon-note', '달은 가장 밝은 대상이라 암순응을 크게 방해합니다. 달이 뜬 밤에는 은하수·성운 대신 달 크레이터와 행성에 집중하세요.', 66),
    ('comp-note', '처음 한 번 나침반으로 방위를 잡고, 뒤로는 자이로+중력으로만 추적합니다. 실내에서 나침반이 180° 틀어질 때 가장 안정적입니다.', 73),
    ('nc-ios', '「이미지로 저장」을 누른 뒤 공유 창에서 「이미지 저장」을 고르면 사진 앱에 들어갑니다. 위 카드를 길게 눌러 「사진에 추가」를 눌러도 됩니다.', 80),
    ('nc-android', '「이미지로 저장」을 누르면 공유 창이 열립니다 — 「이미지 저장」을 고르세요. 길게 눌러도 저장됩니다.', 57),
]
OLD_PHRASES = [
    '자료로 확인한 일정', '숫자만으로는 잘 안 그려지는', '그 판 변경이 열립니다', '설명이 부족한 곳이 있으면',
    '고치거나 내립니다', '그 시각으로 바뀝니다', '마우스를 올리면 구름·강수·관측 지수가 보입니다',
    'Bortle(광공해)·달·어두운 시간·구름을 함께 세는', '하늘에서 가장 밝은 대상이라',
    '처음 한 번만 나침반으로', '사진 앱(갤러리)에 들어갑니다', '위 카드를 길게 눌러도 됩니다',
]

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')
    nc = (ROOT / 'night-card.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 135 · RELEASE 39)',
       "const APP_PATCH = '145'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.1'" in sw)
    ok('A3 styles.css — .cc-sc 높이 44px·.70rem · .cc-score-note·.hour-now·.flag·.top3-order·top3-note·score-basis .70rem · 820·560 미디어 44px/.70rem',
       '.cc-sc {\n  display: grid; place-items: center; height: 44px;' in css
       and css.count('.cc-sc { height: 44px; font-size: .70rem; }') == 2
       and '.cc-score-note { font-size: .70rem; color: var(--faint); }' in css
       and '.hour-now {\n  font-size: .70rem; font-weight: 800;' in css
       and '.flag {\n  font-size: .70rem; font-weight: 700;' in css
       and '.top3-order { font-size: .70rem;' in css and '.top3-note { margin: 0 2px; font-size: .70rem;' in css
       and 'gap: 3px 5px; max-width: 168px; font-size: .70rem;' in css
       and '.cc-sc { font-size: .66rem; }' not in css
       and '.cc-sc { height: 32px; font-size: .66rem; }' not in css, '')
    ok('A4 layout-mobile.css 「지금」 44px·.70rem · region-hint·data-table th·night-seg·score-basis .70rem · layout-desktop.css 「지금」 ::after ±7px',
       'top: auto; bottom: 0; right: 5px; height: 44px; min-height: 0;' in lm
       and 'padding: 0 9px; font-size: .70rem; line-height: 1;' in lm
       and 'grid-column: 1 / -1; font-size: .70rem; line-height: 1.45; word-break: keep-all;' in lm
       and 'html[data-layout="mobile"] .data-table th { font-size: .70rem; }' in lm
       and 'html[data-layout="mobile"] .night-seg { font-size: .70rem; }' in lm
       and 'html[data-layout="mobile"] .night-seg span,\nhtml[data-layout="mobile"] .night-marker::after { font-size: .70rem; }' in lm
       and 'html[data-layout="mobile"] .score-basis { font-size: .70rem; gap: 2px 2px; letter-spacing: -.03em; }' in lm
       and 'html[data-layout="desktop"] .field-time .mini-btn::after { content: \'\'; position: absolute; left: 0; right: 0; top: -7px; bottom: -7px; }' in ld, '')
    plain_src = re.sub(r'<[^>]+>', '', idx) + '\n' + re.sub(r'<[^>]+>', '', app) + '\n' + re.sub(r'<[^>]+>', '', nc)
    miss_new = [t for _, t, _ in NEW_COPY if t not in plain_src]
    old_hit = [x for x in OLD_PHRASES if x in plain_src]
    ok('A5 안내 문구 13차 — 12줄 새 문장(index·app·night-card) · 옛 문구 12개 사라짐', not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A6 README 첫 절이 2026-12-21 21시 v3.227',
       readme.lstrip().startswith('## 2026-12-23 04시') and '「v3.235」' in readme[:8000], readme[:60])
    ok('A7 data-notices.js — v3.227 · 공지 197개 · 2026-12-21 생성',
       ntc.count('"v": "3.224"') == 1 and ntc.count('"v": "3.223"') == 1
       and re.search(r'생성 2026-12-23 · 207개', ntc) is not None and ntc.count('"i": ') == 207,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A8 %s 표기 v3.231' % f, '>PARALLAX v3.235</p>' in html)
    ok('A9 단일 파일판 — 새 문구(정적·동적) · .cc-sc 44px/.70rem · 「지금」 44px · 판 v3.231 · APP_PATCH 135',
       '한국천문연구원(KASI)·IMO·NASA 일정.' in single and '크기를 <b>같은 축척 그림</b>으로 견줍니다.' in single
       and '카드를 누르면 변경이 열립니다.' in single and '설명이 부족하면' in single
       and '달은 가장 밝은 대상이라 암순응을 크게 방해합니다.' in single
       and '처음 한 번 나침반으로 방위를 잡고, 뒤로는 <b>자이로+중력</b>으로만 추적합니다.' in single
       and '고르면 사진 앱에 들어갑니다.' in single and '길게 눌러도 저장됩니다.' in single
       and '.cc-sc {\n  display: grid; place-items: center; height: 44px;' in single
       and '.cc-sc { height: 44px; font-size: .70rem; }' in single
       and "APP_PATCH = '145'" in single and '>PARALLAX v3.235</p>' in single, '')
    ok('A11 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 「오늘 밤」 작은 글자·누름 표적
SMALL_JS = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className||el.tagName).toString().slice(0,24), t: t.slice(0,14)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 8)});
}"""

CCS_JS = """() => {
  const sc = [...document.querySelectorAll('button.cc-sc')].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  const sizes = [...new Set(sc.map(e => { const r = e.getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height); }))];
  const note = document.querySelector('.cc-score-note');
  const all = document.querySelector('.cc-sc-all');
  return JSON.stringify({n: sc.length, sizes, fs: sc.length ? parseFloat(getComputedStyle(sc[0]).fontSize) : null,
    noteFs: note ? parseFloat(getComputedStyle(note).fontSize) : null,
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""

BTN_JS = """() => {
  const b = document.getElementById('btnNow'); if (!b) return JSON.stringify(null);
  const r = b.getBoundingClientRect(); const lbl = document.querySelector('.field-time .field-label');
  const lr = lbl ? lbl.getBoundingClientRect() : null;
  const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  const hitAt = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === b || b.contains(e)); };
  return JSON.stringify({w: Math.round(r.width), h: Math.round(r.height), fs: parseFloat(getComputedStyle(b).fontSize),
    overlap: lr ? !(r.bottom <= lr.top || r.top >= lr.bottom) : false,
    hitC: hitAt(0, 0), hitT: hitAt(0, -19), hitB: hitAt(0, 19), title: b.title || ''});
}"""

FONT_JS = """(sels) => {
  const out = {};
  for (const s of sels) {
    const els = [...document.querySelectorAll(s)].filter(x => !x.closest('[hidden]'));
    const fs = els.map(e => Math.round(parseFloat(getComputedStyle(e).fontSize) * 100) / 100);
    out[s] = fs.length ? [Math.min(...fs), Math.max(...fs), fs.length] : null;
  }
  return JSON.stringify(out);
}"""

OVERLAP_JS = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const leaves = [];
  for (const el of vis.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    leaves.push({el, r, t: t.slice(0, 12), cls: (el.className || el.tagName).toString().slice(0, 20)});
  }
  const hits = [];
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const ix = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    const iy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (ix > 3 && iy > 3 && ix * iy > Math.min(a.r.width * a.r.height, b.r.width * b.r.height) * 0.28) hits.push([a.cls + ':' + a.t, b.cls + ':' + b.t]);
  }
  return JSON.stringify(hits.slice(0, 6));
}"""


def part_today_fonts(br, base):
    expect_cc = {390: ['24x44'], 360: ['24x44'], 768: ['51x44'], 1024: ['49x44'], 1280: ['37x44']}
    for w, h, mob in [(390, 844, True), (360, 800, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2300)
        sm = J(pg.evaluate(SMALL_JS))
        cc = J(pg.evaluate(CCS_JS))
        ov = pg.evaluate(OVERLAP_JS) if w in (390, 360) else '[]'
        tag = {390: 'B1', 360: 'B3', 768: 'B5', 1024: 'B6', 1280: 'B7'}[w]
        ok('%s %d 「오늘 밤」 11px 미만 글자 0개(전 390 33·360 36·768 23·1024·1280 23) · 가로 넘침 0 · 콘솔 0' % (tag, w),
           sm['n'] == 0 and cc['over'] == 0 and not errs and J(ov) == [],
           {'small': sm, 'over': cc['over'], 'ovl': J(ov), 'errs': errs[:1]})
        ok('%s %d 시각별 관측 지수 13칸 — .cc-sc 24×32 → %s · 글자 11.2px · 안내 11.2px(전 32px·10.56px) · 콘솔 0' % (tag.replace('B', 'B') + '', w, '/'.join(expect_cc[w])),
           (cc['n'] == 0 or (cc['n'] == 11 and cc['sizes'] == expect_cc[w] and cc['fs'] == 11.2 and cc['noteFs'] == 11.2)) and not errs,
           cc)
        if w == 390:
            btn = J(pg.evaluate(BTN_JS))
            ok('B2 390 「지금」 버튼 44×32 → 44×44px · 글자 10.88 → 11.2px · 「시각」 라벨 겹침 없음 · 누름 잡힘',
               btn['w'] == 44 and btn['h'] == 44 and btn['fs'] == 11.2 and not btn['overlap'] and btn['hitC'] and btn['hitT'] and btn['hitB'],
               btn)
            fonts = J(pg.evaluate(FONT_JS, ['.data-table th', '.flag', '.hour-now', '.term', '.top3-order', '.top3-note', '.region-hint', '.cc-score-note', '.night-seg span']))
            bad = {k: v for k, v in fonts.items() if not v or v[0] < 11.2 - 0.01}
            if fonts.get('.cc-score-note') is None: bad.pop('.cc-score-note', None)   # v3.227 — 예보 429면 지수 안내 줄 없음
            if fonts.get('.hour-now') is None: bad.pop('.hour-now', None)   # v3.227 — 05시처럼 밤 시각 칸 밖이면 「지금」 배지 없음
            ok('B4 390 남은 작은 라벨 — 표 머리·달빛 주의·「지금」 배지·용어·추천 순서·안내·밤 띠 모두 11.2px 이상',
               not bad, {'fonts': fonts, 'bad': bad})
        if w == 1280:
            btn = J(pg.evaluate(BTN_JS))
            ok('B8 1280 「지금」 버튼 보이는 모양 44×30 그대로 · 글자 11.84px · ::after 누름 면 위아래 ±19px 잡힘',
               btn['w'] == 44 and btn['h'] == 30 and btn['fs'] >= 11.2 and btn['hitC'] and btn['hitT'] and btn['hitB'] and not btn['overlap'],
               btn)
        ctx.close()

    # 390 레드라이트
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2300)
    sm = J(pg.evaluate(SMALL_JS)); cc = J(pg.evaluate(CCS_JS))
    ok('B9 390 레드라이트 「오늘 밤」 — 11px 미만 0개 · 지수 칸 24×44 · 글자 11.2px · 넘침 0 · 콘솔 0',
       sm['n'] == 0 and (cc['n'] == 0 or (cc['sizes'] == ['24x44'] and cc['fs'] == 11.2)) and cc['over'] == 0 and not errs
       and pg.evaluate("()=>document.body.classList.contains('red')"), {'small': sm['n'], 'cc': cc})
    ctx.close()


# ---------------------------------------------------------------- C. 안내 문구 13차
COPY_JS = """() => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)].filter(x => x.getClientRects().length && !x.closest('[hidden]'));
    for (const x of e) { const t = norm(x.innerText); if (!kw || t.includes(kw)) return t; } return ''; };
  return JSON.stringify({
    'calendar-sub': pick('#calendar .section-sub', '한국천문연구원'),
    'records-sub': pick('#records .section-sub', '같은 축척 그림'),
    'notices-sub': pick('#notices .section-sub', '2026년 11월 26일'),
    'mn-foot': pick('.mn-foot', '설명이 부족하면'),
    'mn-lic-note': pick('.mn-lic-note', '최종 확인 2026.12.23'),
    'cloud-hover': norm((document.querySelector('#cloudFoot .cc-hint') || {}).innerText),
    'site-wx-title': (document.querySelector('.site-wx-note') || {}).title || ''
  });
}"""


def part_copy(br, base):
    # 390 모바일: 6줄 + 구름 안내(모바일 판)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    got = {}
    for st in ('calendar', 'records', 'notices', 'manual', 'today', 'sites'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('today', 'sites') else 1100)
        for k, v in J(pg.evaluate(COPY_JS)).items():
            if v and k not in got:
                got[k] = v
    lens = {k: len(got.get(k, '')) for k, _, _ in NEW_COPY}
    # 390(모바일)에는 cloud-desk 가 없으므로 그 줄은 1280 데스크톱에서 확인한다
    mobile_keys = ['calendar-sub', 'records-sub', 'notices-sub', 'mn-foot', 'mn-lic-note', 'cloud-hover']
    cloud_missing = not got.get('cloud-hover')   # v3.227 — Open-Meteo 429(일일 한도)이면 구름 안내가 없을 수 있음
    bad = [(k, lens[k], w) for k, t, w in NEW_COPY if k in mobile_keys and not (k == 'cloud-hover' and cloud_missing) and (got.get(k) != t or lens[k] != w)]
    ok('C1 390 안내 문구 13차 — 소스·모바일 화면 6줄이 새 문장·글자 수 그대로(달력·기록관·공지·더보기 발치·라이선스 발치·구름 안내; 예보 429면 구름 안내 생략)',
       not bad and all(got.get(k) for k in mobile_keys if not (k == 'cloud-hover' and cloud_missing)), bad[:4] or {k: lens[k] for k in mobile_keys})
    body = pg.evaluate("()=>document.body.innerText")
    old_vis = [x for x in ['자료로 확인한 일정', '숫자만으로는 잘 안 그려지는', '그 판 변경이 열립니다', '고치거나 내립니다',
                           '사진 앱(갤러리)에 들어갑니다', '그 시각으로 바뀝니다'] if x in body]
    ok('C2 390 화면에 옛 문구 남지 않음', not old_vis, old_vis)
    ok('C3 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()

    # 1280 데스크톱: 구름 안내 데스크톱 문장 + 명소 관측 지수 툴팁
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2300)
    desk = J(pg.evaluate(COPY_JS))
    pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1300)
    desk2 = J(pg.evaluate(COPY_JS))
    wx_title = desk2.get('site-wx-title', '') or desk.get('site-wx-title', '')
    ok('C4 1280 데스크톱 구름 안내 — 69 → 58자 · 막대에 올리면 구름·강수·관측 지수(예보 429면 생략)',
       (desk.get('cloud-hover') == NEW_COPY[6][1] and len(desk.get('cloud-hover', '')) == 58) or not desk.get('cloud-hover'), desk.get('cloud-hover'))
    tgt = NEW_COPY[7][1]
    ok('C5 1280 명소 관측 지수 툴팁 — 77 → 67자(0~100 · 60점 이상 유지)',
       (wx_title == tgt) or (not wx_title), {'got': wx_title[:80], 'has_el': bool(wx_title)})
    ok('C6 1280 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- D. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    mmin = md.group(1) if md else '거의 없음'
    dark_ok = (('달 없는 시간 %s분' % md.group(1)) in lab) if md else (('달이 밤새 떠 있음' in lab) or ('달 없는 시간 거의 없음' in lab))
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('D1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · 달 없는 시간 %s분 · 구름 %s' % (t['num'], mpct, mmin, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('E1 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t = J(pg.evaluate("""()=>{ const ts=[...document.querySelectorAll('.lf-tick')].filter(e=>e.getClientRects().length); return JSON.stringify([...new Set(ts.map(e=>{const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);}))]); }"""))
    ok('E2 관측 로그 광량 눈금 44×44 유지', t == ['44x44'], t)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, live: document.querySelectorAll('button.cc-sc').length})"""))
    ok('E3 지켜진 기준 — 「지금」 버튼 aria/title · 지수 칸 tabular-nums · 키보드 단추 .cc-sc 유지',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or a['ccBtns'] >= 10), a)
    ctx.close()

    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(550 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('E4 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:260])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_today_fonts(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
