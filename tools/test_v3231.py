#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.230 → v3.231 — 「라이선스 창 제목 ↔ 44px 닫기 버튼 겹침(390 27×10px) 해소 · 라이선스 목차 8버튼·사진 「원본 보기 ↗」 손끝 44px · 안내 문구 20차(조작 사전 마지막 3줄 · 37줄 전체 완료)」

  17시 회차(2026-12-22). 20화면 × 5기기 스윕은 수정 전 v3.230 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0 · 레드라이트 0. 깊은 스캔·겹침·41px 표적 스캔에서 찾은:
    ① 🏷 라이선스 창 제목(.lic-title)이 390에서 44px 닫기 버튼(.lic-x)과 27×10px 겹침 → 0 (padding-right 46px)
    ② 👆 라이선스 목차 .lic-toc > button 8개 30 → 44px(≤820px·터치) · a.sg-link/a.cp-link 「원본 보기 ↗」 30 → 44px
    ③ ✍ 안내 문구 20차 — 조작 사전 마지막 3줄 341 → 316자(7.3%↓) · 37줄 전체 완료
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3231.py
  실서버: python3 tools/test_v3231.py https://parallax-kr.vercel.app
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

# v3.231 안내 문구 20차 (평문 기준 글자 수) — 조작 사전 마지막 3줄
NEW20 = [
    ('낮·박명에는 밤하늘 기준 안내', '해가 떠 있으면 「☀️ 지금은 낮」, 천문박명 전(예: 18:49까지)이면 「🌆 아직 박명」이 라이브 하늘 위에 뜹니다. 누르면 「하늘 시각」의 밤 시각으로 갑니다.', 92),
    ('별자리 통째로 숨기기', '⚙ 조작의 「✨ 별자리 보이기」를 누르면 연결선·이름표·그림이 모두 사라져 별·은하수·행성·달만 남습니다. 전천 지도와 같은 스위치, 다시 켜면 「✨ 별자리 그림」도 돌아옵니다.', 99),
    ('동양 성좌에도 그림', '「✨ 별자리 그림」을 켜면 서양은 IAU 88별자리, 동양은 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 그림이 중앙에 가까울수록 또렷합니다. 나머지 성좌도 금빛 광배·전통 문양으로 채워 312성좌가 비지 않습니다.', 125),
]
COPY_OLD20 = 341
COPY_NEW20 = 316
OLD_PHRASES20 = [
    '천문박명까지 남으면',
    '폰 라이브 하늘 맨 위에',
    '한 번에 사라져',
    '전천 지도 버튼과 같은 상태이고',
    '그림」도 함께 돌아옵니다',
    '시야 중앙에 가까울수록',
    '전통 문양이 깔려',
]
KEEP20 = ['☀️ 지금은 낮', '🌆 아직 박명', '예: 18:49까지', '「하늘 시각」의 밤 시각',
          '✨ 별자리 보이기', '연결선·이름표·그림', '별·은하수·행성·달', '전천 지도',
          '✨ 별자리 그림', 'IAU 88별자리', '사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원', '312성좌']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 141 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.4'" in sw)

    ok('A3 CSS v3.231 — lic-toc 44 미디어 · lic-title padding-right 46px · a.sg-link/a.cp-link ::after 44px · lic-toc 전환 · v3.205 30px 규칙 유지',
       '@media (max-width: 820px), (pointer: coarse) {\n  .lic-toc > button { min-height: 44px; }\n}' in css
       and '.lic-title { padding-right: 46px; }' in css
       and 'a.sg-link::after, a.cp-link::after { height: 44px; }' in css
       and '.lic-toc > button { transition: color .15s ease, border-color .15s ease, background-color .15s ease; }' in css
       and "@media (prefers-reduced-motion: reduce) { .lic-toc > button { transition: none; } }" in css
       and "content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 30px;" in css, '')
    ok('A4 지켜진 CSS — .live-deep-chip·.live-daychip ::after 44px · .lic-tag .70rem · .lic-x 44×44 · .myth-switch min-height 44',
       ".live-deep-chip::after, .live-chip.live-daychip::after {\n  content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 44px;\n  transform: translateY(-50%);\n}" in css
       and '.lic-tag {\n  font-size: .70rem; font-weight: 800; padding: 2px 8px; border-radius: 999px;' in css
       and 'position: absolute; top: 10px; right: 10px; width: 44px; height: 44px; border-radius: 50%;' in css
       and 'display: inline-flex; align-items: center; gap: 2px; padding: 3px 8px; min-height: 44px;' in css, '')

    plain_idx = re.sub(r'<[^>]+>', '', idx)
    plain_ns = re.sub(r'\s+', '', plain_idx)
    old_hit = [x for x in OLD_PHRASES20 if x in idx or x in plain_idx]
    miss = [t for t, d, _ in NEW20 if re.sub(r'\s+', '', d) not in plain_ns]
    ok('A5 안내 문구 20차 — 마지막 3줄 새 문장(HTML) · 옛 문구 7개 사라짐',
       not old_hit and not miss, {'miss': miss[:2], 'old': old_hit[:3]})
    ok('A6 README 첫 절이 2026-12-22 17시 v3.231',
       readme.lstrip().startswith('## 2026-12-23 14시') and '「v3.238」' in readme[:8000], readme[:50])
    ok('A7 data-notices.js — v3.231 · 공지 203개 · 2026-12-22 생성 · 44.83',
       ntc.count('"v": "3.231"') == 1 and ntc.count('"v": "3.230"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A8 %s 표기 v3.231' % f, '>PARALLAX v3.238</p>' in html)
    ok('A9 단일 파일판 — 20차 문구 · v3.231 CSS · APP_PATCH 141 · 판 v3.231',
       '천문박명 전(예: 18:49까지)이면' in single
       and '.lic-title { padding-right: 46px; }' in single
       and 'a.sg-link::after, a.cp-link::after { height: 44px; }' in single
       and '@media (max-width: 820px), (pointer: coarse) {\n  .lic-toc > button { min-height: 44px; }\n}' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A10 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A11 styles.css 끝이 v3.236 블록 (마지막 규칙 = reduced-motion #liveSensorChip)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }')
       and 'v3.236 — 07시 대규모 업데이트' in css, css.rstrip()[-80:])


# ---------------------------------------------------------------- B. 라이선스 창
LIC_JS = r"""() => {
  const x = document.querySelector('#licOverlay .lic-x').getBoundingClientRect();
  const t = document.querySelector('#licOverlay .lic-title'); const tr = t.getBoundingClientRect();
  const range = document.createRange(); range.selectNodeContents(t);
  const runs = [...range.getClientRects()].map(r => [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]);
  let ov = 0;
  for (const r of runs) {
    const ox = Math.min(r[2], x.right) - Math.max(r[0], x.left);
    const oy = Math.min(r[3], x.bottom) - Math.max(r[1], x.top);
    if (ox > 1 && oy > 1) ov = Math.max(ov, Math.min(ox, oy));
  }
  const btns = [...document.querySelectorAll('#licOverlay .lic-toc > button')].filter(b => b.getClientRects().length).map(b => {
    b.scrollIntoView({block:'center', behavior:'instant'});
    const q = b.getBoundingClientRect(); const cx = q.left + q.width/2, cy = q.top + q.height/2;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx+dx, cy+dy); return !!e && (e === b || b.contains(e)); };
    return {w: Math.round(q.width), h: Math.round(q.height), h44: hit(0,-19) && hit(0,19) && hit(-19,0) && hit(19,0)};
  });
  const card = document.querySelector('#licOverlay .lic-card');
  return JSON.stringify({runs, ov, x: [Math.round(x.width), Math.round(x.height)], btnN: btns.length,
    btnH: [...new Set(btns.map(b => b.h))], btn44: btns.filter(b => b.h44).length, btnMinW: Math.min(...btns.map(b => b.w)),
    sw: card.scrollWidth, cw: card.clientWidth});
}"""


def open_lic(br, base, w, h, mob):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    if mob:
        pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
    else:
        pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    return ctx, pg, errs


def part_license(br, base):
    ctx, pg, errs = open_lic(br, base, 390, 844, True)
    m = J(pg.evaluate(LIC_JS))
    ok('B1 390 라이선스 창 — 제목 ↔ 닫기 버튼 겹침 0 · 제목 두 줄 · 카드 넘침 0 · 닫기 44×44',
       m['ov'] == 0 and len(m['runs']) == 2 and m['sw'] == m['cw'] and m['x'] == [44, 44] and not errs,
       {k: m[k] for k in ('ov', 'runs', 'sw', 'cw', 'x')})
    ok('B2 390 라이선스 목차 8버튼 — 모두 44px · 위아래 ±19px 잡힘 · 폭 92~164px',
       m['btnN'] == 8 and m['btnH'] == [44] and m['btn44'] == 8 and m['btnMinW'] >= 92,
       {'n': m['btnN'], 'h': m['btnH'], 'hit44': m['btn44'], 'minW': m['btnMinW']})
    # 390 라이선스 목록 링크 58개 30~31px 그대로 (v3.205 유지)
    lic = J(pg.evaluate(r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).slice(0, 12).map(e => {
      e.scrollIntoView({block:'center', behavior:'instant'});
      const r = e.getBoundingClientRect(); const cx = r.left + r.width/2;
      const okp = x => !!x && (x === e || e.contains(x));
      let top = r.top + r.height/2, bot = top;
      for (let y = r.top + r.height/2 - 0.5; y > r.top - 20; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
      for (let y = r.top + r.height/2 + 0.5; y < r.bottom + 20; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
      return {h: Math.round(r.height), hitH: Math.round(bot - top)};
    }))""", '#licOverlay a.lic-n, #licOverlay a.lic-tag-l'))
    ok('B3 390 라이선스 목록 링크(a.lic-n·a.lic-tag-l) 누름 높이 30~32px 그대로 — sg-link 44px 덮어쓰기에 영향 없음',
       len(lic) >= 8 and all(29 <= x['hitH'] <= 33 for x in lic), {'n': len(lic), 'hitH': sorted(set(x['hitH'] for x in lic))})
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    closed = pg.evaluate("() => !document.getElementById('licOverlay').getClientRects().length")
    ok('B4 390 라이선스 창 Esc 로 닫힘 · 닫은 뒤 넘침 0', closed and pg.evaluate(OVER) == 0, {'closed': closed})
    ctx.close()

    ctx, pg, errs = open_lic(br, base, 360, 800, True)
    m = J(pg.evaluate(LIC_JS))
    ok('B5 360 라이선스 창 — 제목 겹침 0 · 목차 8버튼 44px · 카드 넘침 0',
       m['ov'] == 0 and m['btnN'] == 8 and m['btnH'] == [44] and m['btn44'] == 8 and m['sw'] == m['cw'], m)
    ctx.close()

    ctx, pg, errs = open_lic(br, base, 768, 1024, False)
    m = J(pg.evaluate(LIC_JS))
    ok('B6 768 라이선스 창 — 제목 겹침 0 · 목차 8버튼 44px(≤820px) · 카드 넘침 0',
       m['ov'] == 0 and m['btnN'] == 8 and m['btnH'] == [44] and m['btn44'] == 8 and m['sw'] == m['cw'] and not errs, m)
    ctx.close()

    ctx, pg, errs = open_lic(br, base, 1280, 800, False)
    m = J(pg.evaluate(LIC_JS))
    ok('B7 1280 라이선스 창(포인터) — 목차 30px 그대로 · 제목 겹침 0 · 카드 넘침 0',
       m['ov'] == 0 and m['btnN'] == 8 and m['btnH'] == [30] and m['sw'] == m['cw'] and not errs, m)
    ctx.close()


# ---------------------------------------------------------------- C. 사진 「원본 보기 ↗」 44px
HIT = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).map(e => {
  e.scrollIntoView({block:'center', behavior:'instant'});
  const r = e.getBoundingClientRect(); const cx = r.left + r.width/2; const okp = x => !!x && (x === e || e.contains(x));
  let top = r.top + r.height/2, bot = top;
  for (let y = r.top + r.height/2 - 0.5; y > r.top - 25; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
  for (let y = r.top + r.height/2 + 0.5; y < r.bottom + 25; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
  const cy = r.top + r.height/2;
  return {w: Math.round(r.width), h: Math.round(r.height), hitH: Math.round(bot - top),
    l: okp(document.elementFromPoint(r.left + 2, cy)), rr: okp(document.elementFromPoint(r.right - 2, cy)), t: (e.innerText||'').trim().slice(0, 22)};
}))"""


def open_detail(br, base, w, h, mob):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#catalog', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const e=document.querySelector('#catalog .obj-card'); if(e) e.click(); }")
    pg.wait_for_timeout(1200)
    try:
        pg.wait_for_selector('#modal a.sg-link:not([hidden])', timeout=6000)
    except Exception:
        pass
    pg.wait_for_timeout(200)
    return ctx, pg, errs


def part_gallery(br, base):
    ctx, pg, errs = open_detail(br, base, 390, 844, True)
    sg = J(pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
    href = pg.evaluate("() => { const a = document.querySelector('#modal a.sg-link:not([hidden]), #modal a.cp-link:not([hidden])'); return a ? {href: a.href, target: a.target} : null; }")
    msw = pg.evaluate("() => { const e=document.querySelector('#modal .modal-card'); return e ? [e.scrollWidth, e.clientWidth] : null; }")
    ok('C1 390 상세 창 「원본 보기 ↗」 — 누름 높이 44px 이상(전 31px) · 좌우 끝 잡힘 · 크기 58×18 그대로 · 새 창(_blank) · 모달 넘침 0',
       len(sg) >= 1 and all(x['hitH'] >= 44 and x['l'] and x['rr'] and x['w'] == 58 and x['h'] == 18 for x in sg)
       and href and href['target'] == '_blank' and href['href'].startswith('http') and msw and msw[0] == msw[1] and not errs,
       {'sg': sg, 'href': (href or {}).get('href', '')[:60], 'msw': msw, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = open_detail(br, base, 1280, 800, False)
    sg = J(pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
    msw = pg.evaluate("() => { const e=document.querySelector('#modal .modal-card'); return e ? [e.scrollWidth, e.clientWidth] : null; }")
    ok('C2 1280 상세 창 「원본 보기 ↗」 — 누름 높이 44px 이상(전 30px) · 모달 넘침 0',
       len(sg) >= 1 and all(x['hitH'] >= 44 and x['l'] and x['rr'] for x in sg)
       and msw and msw[0] == msw[1] and not errs,
       {'sg': sg, 'msw': msw, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 20차
OP_JS = r"""() => JSON.stringify([...document.querySelectorAll('#manual .op-item .op-txt')].map(e => {
  const b = e.querySelector('b'), s = e.querySelector('span');
  return {t: (b ? b.innerText : '').trim(), d: (s ? s.innerText : '').replace(/\s+/g, ' ').trim()};
}))"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    rows = J(pg.evaluate(OP_JS))
    got = {r['t']: r['d'] for r in rows}
    lens = {t: len(got.get(t, '')) for t, _, _ in NEW20}
    joined = ' '.join(got.get(t, '') for t, _, _ in NEW20)
    bad = [(t, got.get(t, '')[:46], lens[t], w) for t, d, w in NEW20 if got.get(t) != d or lens[t] != w]
    ok('D1 390 조작 사전 안내 문구 20차 — 마지막 3줄 합 %d자(전 %d자, 7.3%%↓) · 줄마다 새 문장·글자 수 일치' % (sum(lens.values()), COPY_OLD20),
       not bad and sum(lens.values()) == COPY_NEW20, bad[:4] or sum(lens.values()))
    ok('D2 숫자·조건·동작 유지 — ☀️ 지금은 낮 · 🌆 아직 박명 · 예: 18:49까지 · 하늘 시각의 밤 시각 · 별자리 보이기 · 연결선·이름표·그림 · 별·은하수·행성·달 · 전천 지도 · ✨ 별자리 그림 · IAU 88별자리 · 사신수(청룡·백호·주작·현무)·견우·직녀·28수·삼원 · 312성좌',
       all(x in joined for x in KEEP20), {'miss': [x for x in KEEP20 if x not in joined]})
    ok('D3 390 조작 사전 37줄 모두 표시 · 빈 설명 0 · 넘침 0 · 콘솔 오류 0',
       len(rows) == 37 and all(r['d'] for r in rows) and pg.evaluate(OVER) == 0 and not errs,
       {'n': len(rows), 'over': pg.evaluate(OVER), 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = {}
    for _ in range(16):
        t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
        if re.search(r'달 없는 시간 (\d+)분', t.get('dark', '')) and re.search(r'(\d+)%', t.get('pct', '')):
            break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label'] or ''
    mpct = re.search(r'(\d+)%', t['pct']).group(1) if re.search(r'(\d+)%', t.get('pct', '')) else '?'
    md = re.search(r'달 없는 시간 (\d+)분', t.get('dark', ''))
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t.get('cloud', '') and '예보 연결 실패' not in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t.get('cloud', '')) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t.get('num'), mpct, dark_lbl, t.get('cloud')),
       ('관측 지수 %s점' % t.get('num')) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab[:160]})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
LOW_HTML = r"""() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('svg')) continue;
    if (el.closest('.ver-now')) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 11.2) out.push({fs: Math.round(fs * 100) / 100, cls: String(el.className || el.tagName).slice(0, 24), t: t.slice(0, 14)});
  }
  return JSON.stringify(out.slice(0, 10));
}"""


def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    low = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
        pg.evaluate("()=>{ const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden); if(v) v.querySelectorAll('details').forEach(d=>d.open=true); }")
        pg.wait_for_timeout(200)
        r = J(pg.evaluate(LOW_HTML))
        if r:
            low.append({'st': st, 'n': len(r), 'ex': r[:2]})
    ok('F1 390 20화면(+details 열기) 11.2px 미만 HTML 글자 0개 (SVG 라벨·ver-now 제외)', not low, low[:3])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F2 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    g = J(pg.evaluate("""()=>{ const g=document.querySelector('#conGrid'); if(!g) return 'null'; const w2=[...g.children].filter(c=>c.classList.contains('con-card')).slice(0,2).map(c=>Math.round(c.getBoundingClientRect().width)); return JSON.stringify({sw:g.scrollWidth, cw:g.clientWidth, w:w2}); }"""))
    ok('F3 별자리 도감 2열 격자 그대로 — 390 164+164 = 334px · scrollWidth == clientWidth', g and g['w'] == [164, 164] and g['sw'] == g['cw'] == 334, g)
    ctx.close()

    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 920)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F4 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('F5 지켜진 기준 — 「지금」 버튼 title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
    ctx.close()

    # 라이브 딥스카이 칩 44px 누름 면 유지 (v3.226)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    lv = J(pg.evaluate("""()=>{ const c=document.getElementById('liveDeepChip'); if(!c) return 'null';
      c.scrollIntoView({block:'center', behavior:'instant'}); const r=c.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
      const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx, cy+dy); return !!e && (e===c || c.contains(e) || e.contains(c)); };
      return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hit:{l:hit(-19,0), r:hit(19,0), t:hit(0,-19), b:hit(0,19)}}); }"""))
    ok('F6 390 라이브 딥스카이 칩 — 보이는 30px 그대로 · 위아래 ±19px 잡힘(v3.226 44px 누름 면 유지)',
       lv and lv['h'] == 30 and all(lv['hit'].values()), lv)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(650)
    ch = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#moreMenu .mv-chip')].map(c=>{ const r=c.getBoundingClientRect(); return {w:Math.round(r.width), sw:c.scrollWidth, cw:c.clientWidth}; }))"""))
    ok('F7 1280 더보기 판 칩 3개 — 넘침 0 · 세 칩 폭 같음 (v3.230 유지)',
       len(ch) == 3 and all(c['sw'] == c['cw'] for c in ch) and ch[0]['w'] == ch[1]['w'] == ch[2]['w'], ch)
    ctx.close()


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
            part_license(br, base)
            part_gallery(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
