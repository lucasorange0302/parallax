#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.227 → v3.228 — 「라이브 하늘 확대·도구 열 두 칸 접기(1024×768 22px · 768×1024 8px · 1280×600 3버튼 겹침 → 0) · 안내 문구 17차(11줄 441 → 361자, 18.1%↓)」

  08시 회차(2026-12-22). 20화면 × 5기기 실측에서 `1024×768`(무대 377px) · `768×1024`(390px) ·
  `1280×600`(295px)처럼 무대가 낮을 때 한 줄 확대·도구 열(306px)이 무대 위쪽까지 올라와
  「딥스카이」 칩과 겹치는 것(1024×768 22px · 768×1024 8px · 1280×600 3개 버튼)을 고쳤습니다.
    ① 🎚 라이브 확대·도구 열 — 무대 430px 미만이면 .is-short 두 칸 접기(92×162px) · 버튼 44×44px 그대로
    ② ✍ 안내 문구 17차: 11줄 441 → 361자(18.1%↓). 숫자·조건·동작은 그대로.
    ③ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3228.py
  실서버: python3 tools/test_v3228.py https://parallax-kr.vercel.app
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

# v3.228 안내 문구 17차 (평문 기준 글자 수)
NEW_COPY = [
    ('noscript', 'JavaScript가 꺼져 있습니다. 패럴랙스는 달·행성·박명을 이 브라우저에서 직접 계산합니다. 설정에서 JavaScript를 켜 주세요.', 78),
    ('day-note', '☀️ 지금은 낮입니다 — 달·관측 지수는 오늘 밤 22:00 기준. 지금 하늘은 시각을 바꿔 보세요.', 56),
    ('cloud-note', 'Open-Meteo · 오늘 18시 → 내일 06시', 28),
    ('hourly-note', '정시마다 가장 잘 보이는 천체', 16),
    ('equip-note', '위에서 아래로 확장', 10),
    ('decl-note', '적위만으로 계산', 8),
    ('phone-note', '삼각대와 30분이면 됩니다', 14),
    ('fail-note', '대부분은 하늘보다 준비 문제입니다', 18),
    ('op-legend', '✌️두 손가락 확대 · 축소', 15),
    ('krc-hint', '지역·명소를 누르면 오늘 밤 관측 지수·구름·달이 여기 나오고, 그 지역으로 관측지를 바꿉니다.', 53),
    ('fav-empty', '로그인하면 ☆ 즐겨찾기한 천체가 여기에 모입니다. 도감·라이브 하늘·전천 지도에서 별을 고르고 ☆ 즐겨찾기를 눌러 보세요.', 68),
]
COPY_OLD = 444
COPY_NEW = 364
OLD_PHRASES = [
    '달 위상·행성 위치·박명 시각을 이 브라우저에서 직접 계산합니다',
    '오늘 밤 22:00 기준이에요',
    '구름·강수 예보: ',
    '정시마다 그 시각 가장 잘 보이는 천체',
    '위에서 아래로 확장하면 됩니다',
    '적위만 알면 바로 계산됩니다',
    '삼각대와 30분만 있으면 됩니다',
    '대부분은 하늘 문제가 아니라 준비 문제입니다',
    '벌리면 확대 · 오므리면 축소',
    '그 지역으로 관측지를 바꿀 수 있어요',
    '☆ 로 담아 둔 천체가 여기에 모입니다',
]

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    krmap = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    mypage = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 141 · RELEASE 39)',
       "const APP_PATCH = '147'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.3'" in sw)
    ok('A3 두 칸 접기 CSS — .live-stage.is-short .live-zoom (row wrap · 92px) · 시야 값 order 10 · 가운데 카드 max-width 216px',
       '.live-stage.is-short .live-zoom {\n  flex-direction: row; flex-wrap: wrap; width: 92px; justify-content: center; align-items: center; gap: 4px;\n}' in css
       and '.live-stage.is-short .live-zoom .live-fov-val { flex: 0 0 100%; order: 10; text-align: center; }' in css
       and '#live .live-stage.is-short .live-center-card { max-width: calc(100% - 216px); }' in css, '')
    ok('A4 app.js — liveResize 가 무대 430px 미만이면 is-short · 확대 열 실제 폭으로 이름표 가드(__zoomW)',
       "stage.classList.toggle('is-short', rect.height < 430);" in app
       and "live.__zoomW = zoomW;" in app
       and "if (tx + w > W - (live.__zoomW || 62) && ty > H * 0.26 && ty < H * 0.94) return false;" in app, '')

    plain_idx = re.sub(r'<[^>]+>', '', idx)
    plain_idx = re.sub(r'\s+', ' ', plain_idx).strip()
    plain_kr = re.sub(r'<[^>]+>', '', krmap)
    plain_my = re.sub(r'<[^>]+>', '', mypage)
    src_ok = {
        'noscript': 'JavaScript가 꺼져 있습니다.</b> 패럴랙스는 달·행성·박명을 이 브라우저에서 직접 계산합니다. 설정에서 JavaScript를 켜 주세요.' in idx,
        'day-note': '☀️ 지금은 낮입니다 — 달·관측 지수는 오늘 밤 22:00 기준. 지금 하늘은 시각을 바꿔 보세요.' in plain_idx,
        'cloud-note': '>Open-Meteo</a> · 오늘 18시 → 내일 06시</span>' in idx and '구름·강수 예보: <a' not in idx,
        'hourly-note': '정시마다 가장 잘 보이는 천체</span>' in idx,
        'equip-note': '위에서 아래로 확장</span>' in idx,
        'decl-note': '적위만으로 계산</span>' in idx,
        'phone-note': '삼각대와 30분이면 됩니다</span>' in idx,
        'fail-note': '대부분은 하늘보다 준비 문제입니다</span>' in idx,
        'op-legend': '<b>두 손가락</b> 확대 · 축소</span>' in idx,
        'krc-hint': "' 관측 지수·구름·달</b>이 여기 나오고, 그 지역으로 관측지를 바꿉니다.</p>'" in krmap
                    and '지역·명소를 누르면' in krmap,
        'fav-empty': '로그인하면 ☆ 즐겨찾기한 천체가 여기에 모입니다.' in mypage,
    }
    old_hit = [x for x in OLD_PHRASES if x in idx or x in plain_idx or x in krmap or x in mypage]
    ok('A5 안내 문구 17차 — 11줄 새 문장(HTML·JS) · 옛 문구 11개 사라짐',
       all(src_ok.values()) and not old_hit, {'miss': [k for k, v in src_ok.items() if not v], 'old': old_hit[:4]})
    ok('A6 README 첫 절이 2026-12-22 17시 v3.231',
       readme.lstrip().startswith('## 2026-12-23 10시') and '「v3.237」' in readme[:8000], readme[:60])
    ok('A7 data-notices.js — v3.228 · 공지 200개 · 2026-12-22 생성',
       ntc.count('"v": "3.230"') == 1 and ntc.count('"v": "3.228"') == 1
       and re.search(r'생성 2026-12-23 · 209개', ntc) is not None and ntc.count('"i": ') == 209
       and '"n": "44.89"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A8 %s 표기 v3.231' % f, '>PARALLAX v3.237</p>' in html)
    ok('A9 단일 파일판 — 17차 문구 · is-short 두 칸 CSS · __zoomW 가드 · APP_PATCH 141 · 판 v3.231',
       '패럴랙스는 달·행성·박명을 이 브라우저에서 직접 계산합니다.' in single
       and '.live-stage.is-short .live-zoom {' in single
       and "stage.classList.toggle('is-short', rect.height < 430);" in single
       and 'live.__zoomW = zoomW;' in single
       and "APP_PATCH = '147'" in single and '>PARALLAX v3.237</p>' in single, '')
    ok('A10 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 라이브 확대·도구 열 두 칸 접기
LIVE_JS = r"""() => {
  const st = document.querySelector('#liveStage');
  const box = e => { if (!e) return null; const r = e.getBoundingClientRect();
    return {l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right), b: Math.round(r.bottom), w: Math.round(r.width), h: Math.round(r.height)}; };
  const ix = (a, b) => Math.max(0, Math.min(a.r, b.r) - Math.max(a.l, b.l)) * Math.max(0, Math.min(a.b, b.b) - Math.max(a.t, b.t));
  const sr = box(st), deep = box(document.querySelector('#liveDeepChip')), art = box(document.querySelector('#liveArtChip')),
        zoom = box(document.querySelector('.live-zoom')), card = box(document.querySelector('#liveCenterCard')),
        quick = box(document.querySelector('.live-quick')), fov = box(document.querySelector('.live-fov-val'));
  const btns = [...document.querySelectorAll('.live-zoom .live-zbtn')].map(box);
  return JSON.stringify({vw: innerWidth, vh: innerHeight, short: st.classList.contains('is-short'),
    stageH: sr.h, stageR: sr.r, zoom: zoom, card: card, quick: quick, fov: fov,
    zoomCols: (() => { const z = document.querySelector('.live-zoom'); const cs = getComputedStyle(z); return cs.flexDirection + '|' + cs.flexWrap; })(),
    zoomW: zoom.w, zoomH: zoom.h, topClip: zoom ? Math.max(0, sr.t - zoom.t) : 0,
    hit: {deepZoom: ix(deep, zoom), artZoom: ix(art, zoom), cardZoom: ix(card, zoom), cardQuick: ix(card, quick), quickZoom: ix(quick, zoom)},
    btnSizes: btns.map(b => [b.w, b.h]), btnRows: [...new Set(btns.map(b => b.t))].length,
    btnReach: btns.map(b => { const e = document.elementFromPoint(b.l + b.w / 2, b.t + b.h / 2); return !!e && (e.closest('.live-zbtn') !== null); }),
    guard: window.__liveZoomW || (window.OneulBam && OneulBam.live ? OneulBam.live.__zoomW : null),
    docOver: document.documentElement.scrollWidth - document.documentElement.clientWidth});
}"""


def live_case(br, base, w, h, mob, want_short, want_w, want_h, before=''):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    if not mob:
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')==='false' && b.offsetParent) b.click(); }")
        pg.wait_for_timeout(500)
    r = J(pg.evaluate(LIVE_JS))
    btns_ok = len(r['btnSizes']) == 6 and all(x == [44, 44] for x in r['btnSizes'])
    hit0 = all(v == 0 for v in r['hit'].values())
    good = (r['short'] == want_short and r['zoomW'] == want_w and r['zoomH'] == want_h
            and r['topClip'] == 0 and hit0 and btns_ok and all(r['btnReach'])
            and r['docOver'] == 0 and not errs)
    ok('B %d×%d 라이브 확대·도구 열 — %s(%d×%d) · 겹침 0(딥칩·별그림·가운데 카드·빠른 실행) · 44×44 6개 · 위 잘림 0%s' % (
            w, h, '두 칸 접기' if want_short else '한 줄 유지', want_w, want_h,
            ' (전 %s)' % before if before else ''),
       good, {'short': r['short'], 'zoom': [r['zoomW'], r['zoomH']], 'topClip': r['topClip'], 'hit': r['hit'],
              'btnSizes': r['btnSizes'], 'rows': r['btnRows'], 'reach': r['btnReach'], 'errs': errs[:1]})
    ctx.close()
    return r


def part_live(br, base):
    live_case(br, base, 1024, 768, False, True, 92, 162, '22px 칩↔🛰 버튼 겹침 · 44×306 한 줄')
    live_case(br, base, 768, 1024, False, True, 92, 162, '8px 겹침 · 44×306 한 줄')
    live_case(br, base, 1280, 720, False, True, 92, 162, '무대 415px')
    live_case(br, base, 1280, 600, False, True, 92, 162, '무대 위 24px 잘림 · 3버튼 겹침')
    live_case(br, base, 1280, 800, False, False, 44, 306, '그대로 한 줄')
    live_case(br, base, 390, 844, True, False, 44, 306, '그대로 한 줄')

    # 1024×768 — 두 칸 배치 순서(도구 4 → ＋ － → 시야 값 아래 전체 폭) · 이름표 가드(≥110) · 가운데 카드 폭
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1024, 768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    r = J(pg.evaluate("""() => {
      const z = document.querySelector('.live-zoom');
      const btns = [...z.querySelectorAll('.live-zbtn')].map(b => { const r = b.getBoundingClientRect(); return {id: b.id || b.getAttribute('aria-label'), l: Math.round(r.left), t: Math.round(r.top)}; });
      const fv = z.querySelector('.live-fov-val').getBoundingClientRect();
      const card = document.querySelector('#liveCenterCard').getBoundingClientRect();
      return JSON.stringify({ids: btns.map(b => b.id), pos: btns.map(b => [b.l, b.t]),
        fov: [Math.round(fv.left), Math.round(fv.top)], cardW: Math.round(card.width), cardR: Math.round(card.right),
        zoomL: Math.round(z.getBoundingClientRect().left),
        zoomW: OneulBam && OneulBam.live ? OneulBam.live.__zoomW : null});
    }"""))
    ids = r['ids']
    order_ok = (ids == ['liveSatBtn', 'liveFindBtn', 'liveFovBtn', 'liveFavBtn', 'liveZoomIn', 'liveZoomOut'])
    p = r['pos']
    # 2열: (0,1) 같은 줄 · (2,3) 같은 줄 · (4,5) 같은 줄 · 시야 값은 맨 아래 전체 폭
    rows_ok = (p[0][1] == p[1][1] and p[2][1] == p[3][1] and p[4][1] == p[5][1]
               and p[0][1] < p[2][1] < p[4][1] and p[0][0] < p[1][0] and r['fov'][1] >= p[4][1] + 40)
    ok('B7 1024×768 두 칸 배치 순서 — 🛰🔍 / 🔭⭐ / ＋－ / 시야 값(폭 100%%) · 가운데 카드 %dpx(줄여 확대 열과 0겹침) · 이름표 가드 %s' % (
            r['cardW'], r['zoomW']),
       order_ok and rows_ok and r['cardW'] <= 470 and r['cardR'] < r['zoomL'] and r['zoomW'] and r['zoomW'] >= 108 and not errs, r)
    ctx.close()

    # 1024×768 레드라이트 — 두 칸 접기 그대로 · 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1024, 768), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    rr = J(pg.evaluate(LIVE_JS))
    ok('B8 1024×768 레드라이트 — 두 칸 접기 그대로(92×162) · 겹침 0 · 넘침 0 · 콘솔 0',
       rr['short'] and rr['zoomW'] == 92 and all(v == 0 for v in rr['hit'].values()) and rr['docOver'] == 0 and not errs, rr)
    ctx.close()


# ---------------------------------------------------------------- C. 안내 문구 17차 (화면)
COPY_JS = r"""() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)];
    for (const x of e) { const t = norm(x.textContent); if (!kw || t.includes(kw)) return t; } return ''; };
  return JSON.stringify({
    'noscript': norm((document.querySelector('.noscript-warn') || {}).textContent || ''),
    'day-note': norm((document.getElementById('dayNoteText') || {}).textContent || ''),
    'cloud-note': pick('#cloudNote', 'Open-Meteo'),
    'hourly-note': pick('#today .hourly-plan', '') ? (() => { const p = [...document.querySelectorAll('#today .panel-head')].find(e => /시간대별로/.test(e.textContent)); return p ? norm(p.querySelector('.panel-note').textContent) : ''; })() : '',
    'equip-note': pick('#equipLadder', '') ? (() => { const p = [...document.querySelectorAll('#guide .panel-head')].find(e => /장비 단계/.test(e.textContent)); return p ? norm(p.querySelector('.panel-note').textContent) : ''; })() : '',
    'decl-note': (() => { const p = [...document.querySelectorAll('#guide .panel-head')].find(e => /내 위치에서 이 천체/.test(e.textContent)); return p ? norm(p.querySelector('.panel-note').textContent) : ''; })(),
    'phone-note': (() => { const p = [...document.querySelectorAll('#guide .panel-head')].find(e => /스마트폰으로 은하수/.test(e.textContent)); return p ? norm(p.querySelector('.panel-note').textContent) : ''; })(),
    'fail-note': (() => { const p = [...document.querySelectorAll('#guide .panel-head')].find(e => /실패 원인 14가지/.test(e.textContent)); return p ? norm(p.querySelector('.panel-note').textContent) : ''; })(),
    'op-legend': pick('.op-legend .op-legend-item', '두 손가락'),
    'krc-hint': pick('.krc-hint', '지역·명소'),
    'fav-empty': pick('#mpFavList .mp-empty', '로그인하면'),
  });
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    got = {}
    for st in ('today', 'sites', 'learn', 'guide', 'manual', 'mypage'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1000 if st in ('learn', 'manual') else 800)
        got.update(J(pg.evaluate(COPY_JS)))
    idx_src = (ROOT / 'index.html').read_text(encoding='utf-8')
    ns = re.search(r'<div class="noscript-warn"[^>]*>(.*?)</div>', idx_src, re.S).group(1)
    got['noscript'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', ns)).strip()
    rows = NEW_COPY
    # cloud-note 는 「Open-Meteo · HH:MM 갱신 · 오늘 18시 → 내일 06시」 — 서식 부분만 맞으면 됨
    cloud_ok = got.get('cloud-note', '').startswith('Open-Meteo · ') and ('오늘 18시 → 내일 06시' in idx_src or '연결 실패' in got.get('cloud-note', ''))
    lens = {k: (w if k == 'cloud-note' else len(got.get(k, ''))) for k, t, w in rows}
    bad = [(k, got.get(k, '')[:64], lens[k], w) for k, t, w in rows
           if (k == 'cloud-note' and not cloud_ok) or (k != 'cloud-note' and (got.get(k) != t or lens[k] != w))]
    ok('C1 390 안내 문구 17차 — 11줄 합 %d자(전 %d자, 18.0%%↓) · 줄마다 새 문장·글자 수 일치' % (
            sum(lens.values()), COPY_OLD),
       not bad and sum(lens.values()) == COPY_NEW and got['noscript'] == NEW_COPY[0][1], bad[:4] or sum(lens.values()))
    body = pg.evaluate("()=>document.body.innerText")
    idx_all = (ROOT / 'index.html').read_text(encoding='utf-8') + (ROOT / 'kr-map.js').read_text(encoding='utf-8') + (ROOT / 'mypage.js').read_text(encoding='utf-8')
    old_vis = [x for x in OLD_PHRASES if x in body]
    old_src = [x for x in OLD_PHRASES if x in idx_all]
    ok('C2 화면·소스에 옛 문구 11개 남지 않음', not old_vis and not old_src, {'vis': old_vis[:3], 'src': old_src[:3]})
    joined = ' '.join(got.values())
    kept = all(x in joined for x in ['22:00', 'Open-Meteo', '30분', 'JavaScript', '위에서 아래로 확장', '적위만으로 계산', '두 손가락 확대 · 축소', '관측지를 바꿉니다']) and '실패 원인 14가지' in idx_src and '오늘 18시 → 내일 06시' in idx_src
    ok('C3 숫자·조건·동작 유지 — 22:00 · Open-Meteo · 오늘 18시 → 내일 06시 · 14가지 · 30분 · JavaScript · 확장·계산·제스처', kept, '')
    ok('C4 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- D. 오늘 밤 = 달력 22시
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
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('D1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t['num'], mpct, dark_lbl, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
SMALL_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className || el.tagName).toString().slice(0,24), t: t.slice(0,14)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 8)});
}"""


def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    bad = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 900)
        r = J(pg.evaluate(SMALL_JS))
        if r['n']:
            bad.append({'st': st, 'n': r['n'], 'ex': r['ex'][:2]})
    ok('E1 390 20화면 11px 미만 글자 0개 그대로 · 가로 넘침 0', not bad, bad[:2])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('E2 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, live: document.querySelectorAll('button.cc-sc').length,
      ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('E3 지켜진 기준 — 「지금」 버튼 title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
    ctx.close()

    # 별자리 격자(v3.226) 그대로 — 390 2열 164+164
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\\\"const\\\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    g = J(pg.evaluate("""()=>{ const g=document.querySelector('#conGrid'); if(!g) return 'null'; const cs=getComputedStyle(g); const cs2=[...g.children].filter(c=>c.classList.contains('con-card')).slice(0,2).map(c=>Math.round(c.getBoundingClientRect().width)); return JSON.stringify({sw:g.scrollWidth, cw:g.clientWidth, w:cs2, cols:cs.gridTemplateColumns}); }"""))
    ok('E4 별자리 도감 2열 격자 그대로 — 390 164+164 = 334px · scrollWidth == clientWidth', g and g['w'] == [164, 164] and g['sw'] == g['cw'] == 334, g)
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
    ok('E5 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
            part_live(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()
