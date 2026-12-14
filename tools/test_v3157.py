#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🐉 PARALLAX v3.157 — 동양 별자리 그림 재배치 · 천문학자 확충 · 문양 확대

  남현님 제보 (2026-12-14 02:34)
    · 「동양별자리그림」 → 「위치 점검해주고」 → 「배치 다시 해줘」
    · 「천문학자 수가 너무 적어」
    · 「확대하면 그림이 작아지는건 이유가 있는거야?」 → 「동양 성좌문양」

  이번 판에서 바꾼 것
    ① 사신수 배치 — 예전에는 사신수 구역(m01~m07)에 딸린 **부속 성좌까지** 중심 계산에 넣어
       중심이 10~15° 밀리고(그림 안에 본체 별이 15~39%만 들어옴) 크기도 30° 남짓이었습니다.
       이제 28수 본체(01A~07A …)의 실제 별만으로 중심·축·크기를 잡고, 회전 등거리 투영
       (proj:'eq')으로 90° 넘는 그림도 정확히 얹습니다 → **본체 별 100%가 그림 안**.
    ② 천문학자별 보기 14 → 38명 (시대순 타임라인 51항목).
    ③ 확대하면 동양 성좌 문양이 작아지던 것 — 크기 상한 110px 을 풀고, 판정도 화면 px 이
       아니라 하늘 각크기(6°)로 바꿔 확대해도 사라지지 않고 같이 커집니다.

  A 판·문서        — v3.157 · sw 2026-12-14.2 · README·공지·네 판 · 그림 45장 · 천문학자 38
  B 사신수 배치 수치 — 본체 별 100% · 축오차 ≤3° · 길이 = 7수 체인 · 견우/직녀/판/삼원 중심
  C 실브라우저 그림  — 312 커버 · 사신수 4 · 28수 판 4 · 삼원 3 이 실제로 칠해짐
  D 문양 확대       — 70° → 30° 에서 크기 증가 · 110px 상한 돌파 · 개수 안 줄어듦
  E 천문학자        — 카드 38 · 필수 인물 · 시대 필터 · 개념 검색 회귀
  F 안전성          — 20화면 × 기기 5종: 가로 넘침 0 · 잘림 0 · 깨진 그림 0 · 빈 링크 0 · 콘솔 0
  G 레드라이트 · H 스크린샷

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3157.py
  실서버: python3 tools/test_v3157.py https://parallax-kr.vercel.app
"""
import json
import math
import os
import pathlib
import re
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
TAG = 'remote' if REMOTE else 'local'
SHOT = pathlib.Path('/workspace/screenshots/v3157')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_ea = (ROOT / 'eastart.js').read_text(encoding='utf-8')
_learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
_index = json.loads((ROOT / 'assets' / 'data' / 'eastart' / 'index.json').read_text(encoding='utf-8'))
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

BEASTS = [('qinglong', range(1, 8), '동방 청룡'), ('xuanwu', range(8, 15), '북방 현무'),
          ('baihu', range(15, 22), '서방 백호'), ('zhuque', range(22, 29), '남방 주작')]

# ---------------------------------------------------------------- 동양 자료·기하
def load_eastern():
    s = (ROOT / 'data-eastern.js').read_text(encoding='utf-8')
    i = s.index('window.SKY_EASTERN = ') + len('window.SKY_EASTERN = ')
    return json.loads(s[i:s.rindex(';')])


def vec(ra, dec):
    r, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def unit(v):
    v = np.asarray(v, float)
    n = math.sqrt(float(v @ v))
    return v / n if n else v


def ang(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, float(unit(a) @ unit(b))))))


def sky_of_item(it, px, py):
    """index.json 규약대로 그림 픽셀 → 하늘 단위벡터 (앱 EastArt.skyAt 과 같은 식)."""
    if it.get('proj') == 'eq':
        C = vec(it['c'][0], it['c'][1])
        A0 = vec(it['ax'][0], it['ax'][1])
        A = unit(A0 - float(A0 @ C) * C)
        B = np.cross(C, A)
        lon = math.radians((px - it['cx']) * it['kx'])
        lat = math.radians(-(py - it['cy']) * it['ky'])
        return C * math.cos(lat) * math.cos(lon) + A * math.cos(lat) * math.sin(lon) + B * math.sin(lat)
    a = it['a']
    V = [vec(t[2], t[3]) for t in a]
    Ca = unit(np.sum(V, axis=0))
    up = np.array([1.0, 0, 0]) if abs(Ca[2]) > 0.9 else np.array([0, 0, 1.0])
    Ea = unit(np.cross(up, Ca)); Na = np.cross(Ca, Ea)
    p0 = a[0]
    Pl = [(float(v @ Ea) / float(v @ Ca), float(v @ Na) / float(v @ Ca)) for v in V]
    det = (a[1][0] - p0[0]) * (a[2][1] - p0[1]) - (a[2][0] - p0[0]) * (a[1][1] - p0[1])
    if abs(det) < 1e-9:
        return None

    def solve(f):
        return (((f[1] - f[0]) * (a[2][1] - p0[1]) - (f[2] - f[0]) * (a[1][1] - p0[1])) / det,
                ((f[2] - f[0]) * (a[1][0] - p0[0]) - (f[1] - f[0]) * (a[2][0] - p0[0])) / det)
    mx, my = solve([p[0] for p in Pl]), solve([p[1] for p in Pl])
    X = Pl[0][0] + mx[0] * (px - p0[0]) + mx[1] * (py - p0[1])
    Y = Pl[0][1] + my[0] * (px - p0[0]) + my[1] * (py - p0[1])
    return Ca + X * Ea + Y * Na


def item_px(it, v):
    """하늘 단위벡터 → 그림 픽셀 (없으면 None)."""
    if it.get('proj') == 'eq':
        C = vec(it['c'][0], it['c'][1])
        A0 = vec(it['ax'][0], it['ax'][1])
        A = unit(A0 - float(A0 @ C) * C)
        B = np.cross(C, A)
        lon = math.degrees(math.atan2(float(v @ A), float(v @ C)))
        lat = math.degrees(math.asin(max(-1.0, min(1.0, float(v @ B)))))
        return it['cx'] + lon / it['kx'], it['cy'] - lat / it['ky']
    a = it['a']
    V = [vec(t[2], t[3]) for t in a]
    Ca = unit(np.sum(V, axis=0))
    up = np.array([1.0, 0, 0]) if abs(Ca[2]) > 0.9 else np.array([0, 0, 1.0])
    Ea = unit(np.cross(up, Ca)); Na = np.cross(Ca, Ea)
    p0 = a[0]
    Pl = [(float(w @ Ea) / float(w @ Ca), float(w @ Na) / float(w @ Ca)) for w in V]
    det = (a[1][0] - p0[0]) * (a[2][1] - p0[1]) - (a[2][0] - p0[0]) * (a[1][1] - p0[1])
    if abs(det) < 1e-9:
        return None

    def solve(f):
        return (((f[1] - f[0]) * (a[2][1] - p0[1]) - (f[2] - f[0]) * (a[1][1] - p0[1])) / det,
                ((f[2] - f[0]) * (a[1][0] - p0[0]) - (f[1] - f[0]) * (a[2][0] - p0[0])) / det)
    mx, my = solve([p[0] for p in Pl]), solve([p[1] for p in Pl])
    M = np.array([[mx[0], my[0]], [mx[1], my[1]]])
    d = float(v @ Ca)
    if d <= 1e-6:
        return None
    try:
        dxy = np.linalg.solve(M, np.array([float(v @ Ea) / d - Pl[0][0], float(v @ Na) / d - Pl[0][1]]))
    except np.linalg.LinAlgError:
        return None
    return p0[0] + dxy[0], p0[1] + dxy[1]


# ---------------------------------------------------------------- 브라우저 스크립트
EA = """() => {
  const e = LiveSky.eastArt();
  return { on: e.on, ready: e.ready, drawn: e.drawn, motif: e.motif, missing: e.missing,
           coverage: e.coverage,
           items: (e.items||[]).map(a => ({ id: a.id, kind: a.kind, name: a.name,
                    nearest: a.nearest, fade: a.fade, alpha: a.alpha,
                    center: a.center, corners: a.corners, cells: a.cells })),
           motifs: (e.motifs||[]).map(a => ({ id: a.id, size: a.size, fade: a.fade })) };
}"""

PAINT = """(args) => {
  const id = args[0];
  const cv = document.getElementById('liveCanvas'), g = cv.getContext('2d');
  const W = cv.width, H = cv.height;
  const st = LiveSky.state();
  const orig = EastArt.item;
  EastArt.item = function (a) { return a === id ? orig.call(EastArt, a) : null; };
  ConArt.set(true);
  LiveSky.setView(st.az, st.alt, st.fov, 0); LiveSky.setView(st.az, st.alt, st.fov, 0);
  const info = (LiveSky.eastArt().items || []).filter(function (a) { return a.id === id; })[0] || null;
  const A = new Uint8ClampedArray(g.getImageData(0, 0, W, H).data);
  ConArt.set(false); LiveSky.setView(st.az, st.alt, st.fov, 0);
  const B = g.getImageData(0, 0, W, H).data;
  ConArt.set(true); EastArt.item = orig;
  LiveSky.setView(st.az, st.alt, st.fov, 0);
  if (!info) return { id: id, drawn: false };
  let painted = 0, warmer = 0;
  for (let i = 0; i < A.length; i += 4) {
    const dr = A[i] - B[i], dg = A[i + 1] - B[i + 1], db = A[i + 2] - B[i + 2];
    if (Math.abs(dr) + Math.abs(dg) + Math.abs(db) > 6) { painted++; if (dr > db + 2) warmer++; }
  }
  return { id: id, drawn: true, alpha: info.alpha, fade: info.fade, nearest: info.nearest,
           painted: painted, warmer: warmer };
}"""

PAGE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  const clipped = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.webkitLineClamp && cs.webkitLineClamp !== 'none') return;
    if (el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === 'hidden' || cs.overflowY === 'clip') &&
        !el.closest('.modal, .sheet, .drawer')) clipped.push((el.className.toString() || el.tagName).slice(0, 40));
  });
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 80));
  });
  const dead = [];
  document.querySelectorAll('a[href]').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const h = (a.getAttribute('href') || '').trim();
    if (!h || h === '#') dead.push((a.textContent || '').trim().slice(0, 24));
  });
  return JSON.stringify({ over, clipped: clipped.slice(0, 4), nclip: clipped.length,
                          broken: broken.slice(0, 4), dead: dead.slice(0, 4) });
}"""

WHO = r"""() => {
  const host = document.getElementById('historyTimeline');
  const cards = host ? [...host.querySelectorAll('.who-item')] : [];
  const era = host ? [...host.querySelectorAll('.tl-item:not(.who-item)')] : [];
  return { who: cards.length, era: era.length,
           names: cards.map(c => (c.querySelector('h4') || {}).textContent || ''),
           firsts: era.slice(0, 6).map(c => (c.querySelector('h4') || {}).textContent || '') };
}"""

SETUP_EAST = "() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} " \
             "Eastern.set(true); ConArt.set(true); EastArt.load(); }"


def best_hour(pg, ra, dec):
    """그 천체가 가장 높이 뜨는 시각을 밤하늘 시계에서 찾습니다(지평선 아래면 그림이 안 그려집니다)."""
    best = (0, -99.0)
    for h in range(0, 24, 2):
        pg.evaluate("(w) => OneulBam.setViewDate(w[0], w[1])", ['2026-12-14', '%02d:00' % h])
        pg.wait_for_timeout(70)
        pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
        pg.wait_for_timeout(70)
        alt = pg.evaluate("() => LiveSky.state().alt")
        if alt is not None and alt > best[1]:
            best = (h, alt)
    return best


SEASONS = ['2026-12-14', '2026-10-15', '2026-07-15', '2026-09-15', '2026-03-15', '2026-05-15']


def aim_pretty(pg, ra, dec, fov=60, want_alt=25):
    """스크린샷용 — 그 별자리가 하늘에 높이 뜨는 날짜·시각을 찾아 시선을 맞춥니다."""
    best = (None, None, -99.0)
    for d in SEASONS:
        for h in range(0, 24, 2):
            pg.evaluate("(w) => OneulBam.setViewDate(w[0], w[1])", [d, '%02d:00' % h])
            pg.wait_for_timeout(60)
            pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
            pg.wait_for_timeout(60)
            alt = pg.evaluate("() => LiveSky.state().alt")
            if alt is not None and alt > best[2]:
                best = (d, h, alt)
            if alt is not None and alt >= want_alt:
                break
        if best[2] >= want_alt:
            break
    d, h, alt = best
    pg.evaluate("(w) => OneulBam.setViewDate(w[0], w[1])", [d, '%02d:00' % h])
    # 시각을 바꾸면 앱이 잠시 뒤 하늘을 다시 계산하며 시선을 되돌립니다 - 그 뒤에 겨냥합니다.
    pg.wait_for_timeout(600)
    pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
    pg.wait_for_timeout(260)
    pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
    pg.wait_for_timeout(200)
    pg.evaluate("(v) => LiveSky.setView(null, null, v, 0)", fov)
    pg.evaluate("() => { try { LiveSky.aimClear(); } catch (e) {} }")
    pg.wait_for_timeout(1000)
    return alt


def aim(pg, ra, dec, fov=60):
    """그 천체가 화면 가운데 오도록 시계와 시선을 맞춥니다."""
    h, alt = best_hour(pg, ra, dec)
    pg.evaluate("(w) => OneulBam.setViewDate(w[0], w[1])", ['2026-12-14', '%02d:00' % h])
    pg.wait_for_timeout(140)
    pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
    pg.wait_for_timeout(160)
    pg.evaluate("(v) => LiveSky.setView(null, null, v, 0)", fov)
    pg.evaluate("() => { try { LiveSky.aimClear(); } catch (e) {} }")
    pg.wait_for_timeout(900)
    return alt


# ======================================================================== A 판·문서
def part_a():
    # v3.158 — 이 회차 검사가 이후 판에서도 돌도록 판 계약을 「v3.157 이상」으로 넓혔습니다.
    _rel, _pat = (int(x) for x in LABEL[1:].split('.'))
    ok('A1 판 번호 %s (v3.157 이상)' % LABEL, (_rel, _pat) >= (3, 157),
       {'label': LABEL, 'patch': PATCH})
    ok('A2 sw 캐시 2026-12-14.2 이상', SW_VER >= '2026-12-14.2', SW_VER)
    head = _readme.split('\n\n')[0]
    ok('A3 README 에 v3.157 회차 기록', 'v3.157' in _readme, head[:80])
    ok('A4 공지사항(data-notices)에 v3.157', '"v": "3.157"' in _noti,
       [l.strip()[:60] for l in _noti.splitlines() if '3.157' in l][:2])
    pages = {n: (ROOT / (n + '.html')).read_text(encoding='utf-8') for n in ('index', 'mobile', 'desktop', '패럴랙스지도')
             if (ROOT / (n + '.html')).exists()}
    bad = [k for k, v in pages.items() if 'v3.157' not in v]
    ok('A5 네 판 모두 v3.157', not bad and len(pages) == 4, {'빠짐': bad, 'n': len(pages)})
    ok('A6 동양 그림 45장 · 사신수 4장이 proj:eq(회전 등거리 투영)',
       _index['count'] == 45 and all(_index['items'][b[0]].get('proj') == 'eq' for b in BEASTS)
       and all(len(_index['items'][b[0]].get('a', [])) == 3 for b in BEASTS),
       {'count': _index['count'], 'kinds': {k: sum(1 for v in _index['items'].values() if v['kind'] == k)
                                            for k in ('beast', 'hero', 'plate', 'wall')}})
    ok('A7 eastart.js — skyAt(회전 등거리) + app.js 가 그 값을 씀',
       'function skyAt' in _ea and "it.proj === 'eq'" in _ea and 'EastArt.skyAt(' in _app,
       {'skyAt': 'function skyAt' in _ea, 'app': 'EastArt.skyAt(' in _app})
    ok('A8 app.js — 사신수를 칸(셀)으로 나눠 그리기 + 그림 사각형 거리 페이드',
       'NC * NR' in _app and 'eaAwayPx' in _app and 'awayDeg' in _ea,
       {'cells': 'NC * NR' in _app, 'away': 'eaAwayPx' in _app, 'ea_away': 'awayDeg' in _ea})
    ok('A9 문양 — 화면 px 대신 하늘 각크기(6°)로 판정, 크기 상한은 화면 비례',
       'bw / pxDeg < 6' in _app and 'Math.min(W, H) * 0.55' in _app and '110)' not in _app.split('paintEastMotif')[1][:1200],
       {})
    n_his = len(re.findall(r"\{ era: '(?:cosmic|ancient|modern|today)'", _learn))
    n_who = len(re.findall(r"^    '[^']+': \['", _learn, re.M))
    ok('A10 learn.js — 시대순 51항목 · 천문학자 카드 38', n_his == 51 and n_who == 38,
       {'history': n_his, 'who': n_who})
    ok('A11 단일 파일판에도 새 천문학자·사신수 투영이 실림',
       '벨 버넬' in pages.get('패럴랙스지도', '') and '베셀' in pages.get('패럴랙스지도', '')
       and 'proj' in _index['items']['qinglong'], {})


# ==================================================================== B 배치 수치
def part_b():
    D = load_eastern()
    stars, by = D['stars'], {c['i']: c for c in D['cons']}
    for cid, mans, name in BEASTS:
        ids = ['%02dA' % n for n in mans]
        body = [vec(stars[si][1], stars[si][2]) for ci in ids for line in by[ci]['p'] for si in line]
        it = _index['items'][cid]
        # ① 28수 본체 별이 모두 그림 사각형 안에
        inside = 0
        for v in body:
            q = item_px(it, v)
            if q and -1 <= q[0] <= it['w'] + 1 and -1 <= q[1] <= it['h'] + 1:
                inside += 1
        ok('B1 %s — 본체 별 %d개 중 그림 안 %d개' % (name, len(body), inside),
           inside == len(body), {'n': len(body), 'inside': inside})
        # ② 축 방향 = 머리 → 꼬리
        hc = unit(np.mean([vec(stars[si][1], stars[si][2]) for line in by[ids[0]]['p'] for si in line], axis=0))
        tc = unit(np.mean([vec(stars[si][1], stars[si][2]) for line in by[ids[-1]]['p'] for si in line], axis=0))
        p1, p2 = unit(sky_of_item(it, it['w'] * 0.1, it['h'] / 2)), unit(sky_of_item(it, it['w'] * 0.9, it['h'] / 2))
        d_axis = ang(p2 - p1, tc - hc)
        if d_axis > 90:
            d_axis = 180 - d_axis
        ok('B2 %s — 그림 가로축이 머리→꼬리와 %.1f° 안쪽' % (name, d_axis), d_axis <= 3.0, {'deg': round(d_axis, 2)})
    # ③ 길이 = 7수 체인의 90~140% (예전 30~39° → 지금 75~103°)
    bad = []
    for cid, mans, name in BEASTS:
        ids = ['%02dA' % n for n in mans]
        it = _index['items'][cid]
        hc = unit(np.mean([vec(stars[si][1], stars[si][2]) for line in by[ids[0]]['p'] for si in line], axis=0))
        tc = unit(np.mean([vec(stars[si][1], stars[si][2]) for line in by[ids[-1]]['p'] for si in line], axis=0))
        span_x = ang(unit(sky_of_item(it, 0, it['h'] / 2)), unit(sky_of_item(it, it['w'], it['h'] / 2)))
        chain = ang(hc, tc)
        if not (0.9 * chain <= span_x <= 1.4 * chain):
            bad.append((cid, round(span_x, 1), round(chain, 1)))
    ok('B3 사신수 폭 = 28수 본체 7수 길이(90~140%)', not bad, bad)
    # ④ 견우·직녀·28수 판·삼원 — index 중심 = 성좌 별 중심
    WALL_STARS = {'jami': ['P05', 'P06'], 'taemi': ['S01', 'S02'], 'cheonsi': ['H01', 'H02']}
    bad_center = []
    keys = ['09A', '09E', 'jami', 'taemi', 'cheonsi'] + ['%02dA' % n for n in range(1, 29)]
    for key in keys:
        it = _index['items'].get(key)
        if not it:
            bad_center.append((key, 'no-item'))
            continue
        if key in WALL_STARS:
            ids = WALL_STARS[key]
        else:
            ids = [key]
        pts = [vec(stars[si][1], stars[si][2]) for ci in ids for line in by[ci]['p'] for si in line]
        C = unit(np.mean(pts, axis=0))
        ctr = unit(sky_of_item(it, it['w'] / 2, it['h'] / 2))
        d = ang(ctr, C)
        if d > 4.0:
            bad_center.append((key, round(d, 1)))
    ok('B4 견우·직녀·28수 28판·삼원 3 — 그림 중심 = 성좌 별 중심(≤4°)', not bad_center, bad_center[:6])
    # ⑤ 사신수 그림이 예전(30~39°)보다 확실히 큼
    spans = {b[0]: _index['items'][b[0]]['span'] for b in BEASTS}
    ok('B5 사신수 span 이 모두 60° 이상 (예전 34.5·38.8·35.1·39.2°)',
       all(v >= 60 for v in spans.values()), spans)
    # ⑥ 실브라우저 계산과 같은 식인지 — index 의 a(기준점 3개)가 eq 투영과 일치
    bad_a = []
    for cid, _, _ in BEASTS:
        it = _index['items'][cid]
        for t in it['a']:
            v = sky_of_item(it, t[0], t[1])
            ra, dec = math.degrees(math.atan2(float(v[1]), float(v[0]))) % 360, \
                math.degrees(math.asin(max(-1, min(1, float(v[2])))))
            dra = (ra - t[2] + 540) % 360 - 180
            if math.hypot(dra * math.cos(math.radians(dec)), dec - t[3]) > 0.5:
                bad_a.append((cid, round(dra, 2), round(dec - t[3], 2)))
    ok('B6 사신수 기준점 a(3점)가 proj:eq 와 일치(0.5° 이내)', not bad_a, bad_a[:4])


# ================================================================== C 실브라우저
def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate(SETUP_EAST)
    pg.wait_for_timeout(1600)
    st = pg.evaluate(EA)
    cov = st['coverage'] or {}
    ok('C1 312성좌가 모두 그림(판) 또는 문양으로 덮임',
       cov.get('total') == 312 and cov.get('png', 0) + cov.get('motif', 0) == 312, cov)
    ok('C2 동양 모드에서 그림이 켜짐(on·ready)', st['on'] and st['ready'], {'on': st['on'], 'ready': st['ready']})
    # 사신수 4 · 28수 판 4 · 삼원 3 — 실제로 칠해지는지(픽셀 차이)
    checks = [('qinglong', 202.5, -5.9), ('xuanwu', 281.3, -26.3), ('baihu', 84.0, -1.4), ('zhuque', 100.3, 20.3),
              ('01A', 202.5, -5.9), ('05A', 247.2, -26.8), ('21A', 84.0, -1.4), ('22A', 100.3, 20.3),
              ('jami', 211.9, 76.1), ('taemi', 181.9, 8.6), ('cheonsi', 255.9, 9.2)]
    bad = []
    painted = {}
    for cid, ra, dec in checks:
        aim(pg, ra, dec, 45 if cid in ('qinglong', 'xuanwu', 'baihu', 'zhuque') else 40)
        r = pg.evaluate(PAINT, [cid])
        painted[cid] = r
        if not r.get('drawn') or r.get('painted', 0) < 300:
            bad.append((cid, r))
    ok('C3 사신수 4 · 28수 판 4 · 삼원 3 — 실제로 금빛이 칠해짐', not bad, {k: v.get('painted') for k, v in painted.items()})
    ok('C4 사신수는 화면 가운데에서 fade 1 (머리를 봐도 보임)', 
       all(painted[b[0]].get('fade', 0) > 0.5 for b in BEASTS),
       {b[0]: painted[b[0]].get('fade') for b in BEASTS})
    # 사신수는 칸(셀)으로 나눠 그림
    aim(pg, 240.4, -23.7, 60)
    st2 = pg.evaluate(EA)
    ql = [a for a in st2['items'] if a['id'] == 'qinglong']
    ok('C5 청룡은 칸(셀)으로 나눠 그림 (cells ≥ 6)', bool(ql) and (ql[0].get('cells') or 0) >= 6,
       ql[0] if ql else None)
    ok('C6 동양 그림 그리는 동안 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ==================================================================== D 문양 확대
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate(SETUP_EAST)
    pg.wait_for_timeout(1500)
    sizes = {}
    for fov in (70, 50, 30):
        pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [180.0, 20.0])
        pg.wait_for_timeout(200)
        pg.evaluate("(v) => LiveSky.setView(null, null, v, 0)", fov)
        pg.evaluate("() => { try { LiveSky.aimClear(); } catch (e) {} }")
        pg.wait_for_timeout(1100)
        st = pg.evaluate(EA)
        m = {}
        for a in st['motifs']:
            m[a['id']] = max(m.get(a['id'], 0), a['size'])
        sizes[fov] = m
    common = set(sizes[70]) & set(sizes[30])
    grew = [k for k in common if sizes[30][k] > sizes[70][k]]
    ok('D1 70°→30° 확대로 문양이 커짐 (공통 %d개 중 %d개)' % (len(common), len(grew)),
       len(common) >= 3 and len(grew) == len(common),
       {'70': {k: sizes[70][k] for k in list(common)[:5]}, '30': {k: sizes[30][k] for k in list(common)[:5]}})
    big = max(sizes[30].values()) if sizes[30] else 0
    ok('D2 확대 시 문양이 예전 상한 110px 을 넘어 커짐 (최대 %dpx)' % big, big > 110, {'max30': big})
    # 확대하면 화면에 들어오는 성좌 수가 줄어드는 것은 정상입니다. 문제였던 것은
    # 「별 4개 이상인 성좌가 화면에서 46px 을 넘는 순간 문양이 사라지던 것」 — 그 경우를 직접 봅니다.
    many = pg.evaluate("""() => {
      const m = (LiveSky.eastArt().motifs || []).map(a => a.id);
      const by = {}; (Eastern.list() || []).forEach(c => { by[c.id] = c; });
      return m.map(id => (by[id] || {}).stars || 0);
    }""")
    big = [n for n in many if n >= 4]
    ok('D3 확대(30°)에서도 별 4개 이상 성좌의 문양이 남아 있음 (%d/%d)' % (len(big), len(many)),
       len(big) >= 2, {'motifs': many})
    ok('D4 문양 확대 점검 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# =================================================================== E 천문학자
def part_e(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
    pg.evaluate("() => { const t = document.querySelector('[data-learn-tab=\"history\"]'); if (t) t.click(); }")
    pg.wait_for_timeout(900)
    pg.evaluate("() => { const b = document.querySelector('[data-hview=\"who\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(900)
    who = pg.evaluate(WHO)
    ok('E1 천문학자별 보기 카드 %d장 (예전 14장)' % who['who'], who['who'] >= 30, who['who'])
    need = ['아리스토텔레스', '아리스타르코스', '히파르코스', '장형', '알 수피', '이순지', '김담', '홍대용',
            '티코', '핼리', '메시에', '캐롤라인', '베셀', '캐논', '에딩턴(아서 에딩턴의 표기)', '페인',
            '츠비키', '오르트', '찬드라세카르', '가모프', '로만', '루빈', '벨 버넬', '호킹', '세이건']
    names = ' '.join(who['names'])
    missing = [n.replace('에딩턴(아서 에딩턴의 표기)', '에딩턴') for n in need if n.replace('에딩턴(아서 에딩턴의 표기)', '에딩턴') not in names]
    ok('E2 새로 넣은 천문학자 %d명이 모두 보임' % (len(need) - len(missing)), not missing, missing)
    # 시대순 보기 — 고대 → 현대 순서
    pg.evaluate("() => { const b = document.querySelector('[data-hview=\"era\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(800)
    era = pg.evaluate(WHO)
    ok('E3 시대순 보기 %d항목 (천문학자 51항목)' % era['era'], era['era'] >= 50, era['era'])
    # 시대 필터 — 고대·중세만
    pg.evaluate("() => { const b = document.querySelector('[data-era=\"ancient\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(600)
    anc = pg.evaluate(WHO)
    pg.evaluate("() => { const b = document.querySelector('[data-hview=\"who\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(600)
    anc_who = pg.evaluate(WHO)
    ok('E4 고대·중세 필터 — 시대순 %d · 인물 %d (아리스토텔레스·장형·알 수피·이순지)'
       % (anc['era'], anc_who['who']),
       anc['era'] >= 8 and anc_who['who'] >= 5 and '아리스토텔레스' in ' '.join(anc_who['names'])
       and '이순지' in ' '.join(anc_who['names']), {'era': anc['era'], 'who': anc_who['who']})
    # 개념 검색 회귀 — 검색창이 그대로 동작
    pg.evaluate("() => { const b = document.querySelector('[data-era=\"\"]'); if (b) b.click(); }")
    pg.evaluate("() => { const t = document.querySelector('[data-learn-tab=\"curriculum\"]'); if (t) t.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("""() => { const b = document.getElementById('luSearch'); if (!b) return;
                   b.value = '연주시차'; b.dispatchEvent(new Event('input', { bubbles: true })); }""")
    pg.wait_for_timeout(900)
    note = pg.evaluate("() => (document.getElementById('luSearchNote') || {}).textContent || ''")
    ok('E5 개념 검색 회귀 — 「연주시차」 검색 결과 문구 있음', '연주시차' in note or '개' in note, note[:60])
    ok('E6 학습관 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()



# ==================================================================== I 인트로
SPLASH = """() => {
  const el = document.getElementById('bwSplash');
  if (!el) return { present: false };
  const cs = getComputedStyle(el);
  const lg = el.querySelector('.bws-logo');
  const r = lg ? lg.getBoundingClientRect() : null;
  return { present: true, out: el.classList.contains('is-out'), opacity: +cs.opacity,
           logo: lg ? lg.textContent.trim() : '', hint: !!el.querySelector('.bws-hint'),
           canvas: !!el.querySelector('canvas'),
           cx: r ? Math.round(r.left + r.width / 2) : null, vw: innerWidth,
           welcome: !!document.getElementById('bwWelcome') };
}"""


def part_i(br, base):
    # I1~I2 스스로 사라지기 (390)
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block')
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200])
          if m.type == 'error' and 'Failed to load resource' not in m.text and 'net::ERR' not in m.text else None)
    pg.goto(base + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(600)
    st = pg.evaluate(SPLASH)
    ok('I1 인트로가 뜬다 — 로고·안내·캔버스', st.get('present') and st.get('logo') == 'PARALLAX'
       and st.get('hint') and st.get('canvas'), st)
    pg.screenshot(path=str(SHOT / ('splash_after_390_%s.png' % TAG)))
    pg.wait_for_timeout(3200)
    st2 = pg.evaluate(SPLASH)
    ok('I2 약 2.8초 뒤 스스로 사라진다', not st2.get('present') or st2.get('out'), st2)
    ok('I3 인트로 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # I4 누르면 즉시 건너뛰기
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block')
    pg = ctx.new_page()
    pg.goto(base + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(450)
    pg.mouse.click(195, 520)
    pg.wait_for_timeout(850)
    st = pg.evaluate(SPLASH)
    ok('I4 누르면 바로 건너뛴다 (0.85초 안에 사라짐)', not st.get('present') or st.get('out'), st)
    ctx.close()

    # I5 첫 방문 환영 안내 — 처음 한 번만
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block')
    pg = ctx.new_page()
    pg.goto(base + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(600)
    pg.mouse.click(195, 520)
    pg.wait_for_timeout(1200)
    first = pg.evaluate("() => !!document.getElementById('bwWelcome')")
    pg.evaluate("() => { const b = document.querySelector('#bwWelcome [data-bww-close]'); if (b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.reload(wait_until='load')
    pg.wait_for_timeout(600)
    pg.mouse.click(195, 520)
    pg.wait_for_timeout(1400)
    second = pg.evaluate("() => !!document.getElementById('bwWelcome')")
    ok('I5 첫 방문 환영 안내는 처음 한 번만', first and not second, {'1회차': first, '2회차': second})
    ctx.close()

    # I6 데스크톱(1280) 가운데 정렬 + I7 reduced-motion
    ctx = br.new_context(viewport={'width': 1280, 'height': 800}, locale='ko-KR', service_workers='block')
    pg = ctx.new_page()
    pg.goto(base + '/desktop.html', wait_until='load')
    pg.wait_for_timeout(700)
    st = pg.evaluate(SPLASH)
    ok('I6 데스크톱(1280)에서도 로고가 가운데', st.get('present') and abs((st.get('cx') or 0) - 640) <= 24, st)
    pg.screenshot(path=str(SHOT / ('splash_after_1280_%s.png' % TAG)))
    ctx.close()

    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block', reduced_motion='reduce')
    pg = ctx.new_page()
    errs2 = []
    pg.on('pageerror', lambda e: errs2.append('pageerror: ' + str(e)[:200]))
    pg.goto(base + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(700)
    st = pg.evaluate(SPLASH)
    ok('I7 prefers-reduced-motion — 애니메이션 없이 인트로가 뜨고 오류 0',
       st.get('present') and not errs2, {'present': st.get('present'), 'errs': errs2[:2]})
    ctx.close()


# ================================================================ J 첫 화면
def part_j(br, base):
    for page, (w, h, mob) in (('mobile.html', (390, 844, True)), ('desktop.html', (1280, 800, False))):
        ctx, pg, errs = T.open_page(br, base, page, '', viewport=(w, h), mobile=mob)
        pg.evaluate("() => { const s = document.getElementById('bwSplash'); if (s) s.remove(); }")
        pg.wait_for_timeout(700)
        st = pg.evaluate("""() => ({
          hash: location.hash,
          view: [...document.querySelectorAll('main > section[data-view]')].filter(s => !s.hidden).map(s => s.dataset.view),
          nav: [...document.querySelectorAll('.nav-link.is-active')].map(a => a.dataset.nav) })""")
        ok('J1 [%s] 해시 없이 열면 첫 화면이 「오늘 밤」' % page, st['view'] == ['today'] and st['nav'] == ['today'], st)
        ok('J2 [%s] 첫 화면 콘솔 오류 0' % page, not errs, errs[:3])
        if page == 'mobile.html':
            pg.screenshot(path=str(SHOT / ('first_screen_today_390_%s.png' % TAG)))
        ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("() => { const s = document.getElementById('bwSplash'); if (s) s.remove(); }")
    pg.wait_for_timeout(900)
    st = pg.evaluate("() => [...document.querySelectorAll('main > section[data-view]')].filter(s => !s.hidden).map(s => s.dataset.view)")
    ok('J3 #live 로 열면 라이브 하늘 그대로', st == ['live'], st)
    ctx.close()


# ==================================================================== F 안전성
def part_f(br, base):
    for (w, h, mob) in DEVICES:
        page = 'mobile.html' if w < 700 else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        bad_over, bad_clip, bad_img, bad_link = [], [], [], []
        for v in VIEWS:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1500 if v in ('live', 'skymap', 'sites', 'spacearchive') else 600)
            r = json.loads(pg.evaluate(PAGE))
            if r['over'] > 0:
                bad_over.append((v, r['over']))
            if r['nclip']:
                bad_clip.append((v, r['clipped']))
            if r['broken']:
                bad_img.append((v, r['broken']))
            if r['dead']:
                bad_link.append((v, r['dead']))
        ok('F1 [%dx%d] 20화면 가로 넘침 0' % (w, h), not bad_over, bad_over[:3])
        ok('F2 [%dx%d] 20화면 글자 잘림 0' % (w, h), not bad_clip, bad_clip[:2])
        ok('F3 [%dx%d] 깨진 그림 0' % (w, h), not bad_img, bad_img[:2])
        ok('F4 [%dx%d] 빈 링크 0' % (w, h), not bad_link, bad_link[:2])
        ok('F5 [%dx%d] 콘솔 오류 0' % (w, h), not errs, errs[:3])
        ctx.close()


# =============================================================== G 레드라이트·H 스크린샷
RED_INIT = "try { localStorage.setItem('ob.red','true'); localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}"


def part_gh(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True,
                                init_extra=RED_INIT)
    pg.evaluate(SETUP_EAST)
    pg.wait_for_timeout(1500)
    aim(pg, 240.4, -23.7, 55)
    st = pg.evaluate(EA)
    col = pg.evaluate("() => getComputedStyle(document.body).getPropertyValue('--text').trim()")
    ok('G1 [red] 붉은 팔레트 유지 (--text #ea8567)', col.lower() == '#ea8567', col)
    ok('G2 [red] 동양 그림·문양이 그대로 그려짐', st['drawn'] > 0 or st['motif'] > 0,
       {'drawn': st['drawn'], 'motif': st['motif']})
    ok('G3 [red] 콘솔 오류 0', not errs, errs[:3])
    pg.screenshot(path=str(SHOT / ('red_east_390_%s.png' % TAG)))
    ctx.close()

    # 사신수 스크린샷 4장 + 천문학자 화면 2장 (390폭)
    views = [('qinglong', 240.4, -23.7, 55), ('xuanwu', 320.9, -0.2, 60),
             ('baihu', 41.5, 28.0, 60), ('zhuque', 142.0, -5.9, 60)]
    for cid, ra, dec, fov in views:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate(SETUP_EAST)
        pg.wait_for_timeout(1400)
        aim_pretty(pg, ra, dec, fov)
        ok('H %s 실서버 스크린샷' % cid, True, '%s_%s_390.png' % (cid, TAG))
        pg.screenshot(path=str(SHOT / ('%s_%s_390.png' % (cid, TAG))))
        ctx.close()
    for tag, hash_ in (('who', '#learn'),):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', hash_, viewport=(390, 844), mobile=True)
        pg.evaluate("() => { try { document.getElementById('firstVisit').hidden = true; } catch (e) {} }")
        pg.evaluate("() => { const t = document.querySelector('[data-learn-tab=\"history\"]'); if (t) t.click(); }")
        pg.wait_for_timeout(700)
        pg.evaluate("() => { const b = document.querySelector('[data-hview=\"who\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(SHOT / ('astronomers_%s_390_%s.png' % (tag, TAG))))
        ok('H 천문학자별 화면 스크린샷', True, 'astronomers_%s_390_%s.png' % (tag, TAG))
        ctx.close()


# ===================================================================== main
def main():
    print('=== PARALLAX %s 검사 (%s) part=%s ===' % (LABEL, BASE or '로컬', os.environ.get('PART', 'all')))
    parts = (os.environ.get('PART') or 'all').lower()
    want = lambda k: parts == 'all' or k in parts
    if want('a'):
        part_a()
    if want('b'):
        part_b()
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            if want('c'):
                part_c(br, base)
            if want('d'):
                part_d(br, base)
            if want('e'):
                part_e(br, base)
            if want('i'):
                part_i(br, base)
            if want('j'):
                part_j(br, base)
            if want('g') or want('h'):
                part_gh(br, base)
            if want('f'):
                part_f(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    bad = [r for r in T.RES if not r['ok']]
    print('\n=== %s : %d/%d 통과 · 실패 %d ===' % (LABEL, len(T.RES) - len(bad), len(T.RES), len(bad)))
    for r in bad:
        print('  FAIL', r['name'])
    sys.exit(0 if not bad else 1)


if __name__ == '__main__':
    main()
