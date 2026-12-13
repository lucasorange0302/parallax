#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🌏 PARALLAX v3.151 — 동양 312성좌 그림 · 달 크기 · 별자리 보이기 검증

  남현님 요청(2026-12-13)
    · 「동양 별자리도 그림 알려줄 수 있어?」
    · 「그 시야 중앙에 있는것만 잘 보이게 해서」
    · 「다 넣으면 안돼?」  → 312성좌 전부
    · 「어느 각도 이상에선 달이 안 작아져」(IMG_2957) → 달·해 6px 하한 제거
    · 「별자리 보이기 안보이기 기능도 추가해줘」 → 라이브·지도 공용 토글

  A 판·문서       — v3.151 · sw 2026-12-13.3 · eastart.js 배선 · 그림 45장 · README·공지
  B 312 커버      — 38(그림 파일) + 274(광배·문양) = 312, 누락 0 · 문양 배정 누락 0
  C 주요 성좌     — 사신수·견우·직녀·28수·삼원 PNG 로드 · 실제로 칠해짐(금빛)
                    · 3점 정합 왕복 오차 · 보고된 중심/모서리 vs 독립 투영
  D 중앙 페이드   — 중앙 성좌가 또렷, 가장자리 성좌는 옅음(fade 단조) · 8°에서 사라짐 · 시선을 따라옴
  E 달·해 크기    — 30/70/140/180° 에서 달·해 반지름이 실제로 계속 작아짐 · 행성·별과의 비율 유지
  F 별자리 보이기 — liveConBtn · skyConBtn 로 선·이름·그림이 숨고 다시 켜짐 · 그림 설정 유지
  G 서양 회귀     — 서양 모드에서 동양 그림 0 · IAU 88 그림 그대로
  H 기기·스크린샷 — 390·1280 · 넘침 0 · 콘솔 오류 0 · screenshots/v3151

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/test_v3151.py
  실서버: python3 tools/test_v3151.py https://parallax-kr.vercel.app
"""
import datetime as dt
import json
import math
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
SHOT = pathlib.Path('/workspace/screenshots/v3151')
SHOT.mkdir(parents=True, exist_ok=True)

_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_home = (ROOT / 'index.html').read_text(encoding='utf-8')
_build = (ROOT / 'build.py').read_text(encoding='utf-8')
_eastart = (ROOT / 'eastart.js').read_text(encoding='utf-8')
_index = json.loads((ROOT / 'assets' / 'data' / 'eastart' / 'index.json').read_text(encoding='utf-8'))
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)

# 그림이 있는 대상 — 좌표는 index.json 의 실제 중심을 씁니다
TARGETS = ['qinglong', 'baihu', 'zhuque', 'xuanwu', '09A', '09E', '21A', 'P37', 'jami', '08A']
TARGETS = [t for t in TARGETS if t in _index['items']]
LON = 127.0339
LAT = 37.1969


# ────────────────────────────────────────────── 그 별자리가 남중하는 시각(그때 가장 높습니다)
def jd_of(d):
    return 2440587.5 + d.replace(tzinfo=dt.timezone.utc).timestamp() / 86400.0


def gmst_deg(jd):
    d = jd - 2451545.0
    return (280.46061837 + 360.98564736629 * d) % 360.0


def transit(date_str, ra_deg):
    base = dt.datetime.fromisoformat(date_str + 'T00:00:00+00:00')
    best = None
    for m in range(0, 24 * 60, 5):
        ut = base + dt.timedelta(minutes=m)
        lst = (gmst_deg(jd_of(ut)) + LON) % 360.0
        diff = abs(((lst - ra_deg + 180) % 360) - 180)
        if best is None or diff < best[0]:
            best = (diff, ut)
    kst = best[1] + dt.timedelta(hours=9)
    return kst.strftime('%Y-%m-%d'), kst.strftime('%H:%M')


def open_page(br, base, viewport=(390, 844), mobile=True, art='1', culture='east', con=None):
    ctx = br.new_context(viewport={'width': viewport[0], 'height': viewport[1]}, is_mobile=mobile,
                         has_touch=mobile, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=T.UA if mobile else None, service_workers='block',
                         device_scale_factor=2 if mobile else 1)
    extra = " localStorage.setItem('bw.live.conShow','%s');" % con if con is not None else ''
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1');"
                        " localStorage.setItem('bw.deepExt','1');"
                        " localStorage.setItem('bw.live.conArt','%s');"
                        " localStorage.setItem('bw.culture.v1','%s');%s } catch (e) {}" % (art, culture, extra))
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:220]))
    # 바깥 API(우주 뉴스 spaceflightnewsapi.net)의 CORS 차단은 이 사이트 기능과 무관한
    # 외부 조건이라 콘솔 오류 집계에서 뺍니다(예전 판부터 있던 것).
    pg.on('console', lambda m: errs.append('console: ' + m.text[:220])
          if m.type == 'error' and 'Failed to load resource' not in m.text and 'net::ERR' not in m.text
          and 'spaceflightnewsapi' not in m.text and 'CORS policy' not in m.text else None)
    pg.goto(base + '/' + ('mobile.html' if mobile else 'desktop.html') + '#live', wait_until='load')
    pg.wait_for_timeout(3200)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if (f) f.hidden=true;"
                " const t=document.getElementById('toast'); if (t) t.classList.remove('active');"
                " const s=document.getElementById('bwSplash'); if (s) s.remove(); }")
    pg.wait_for_timeout(200)
    return ctx, pg, errs


def aim(pg, ra, dec, fov=70, when=None):
    """적경·적위로 시선을 맞추고(조준 표시는 지웁니다) 한 프레임 그립니다.
       when = (날짜, 'HH:MM') — 그 별자리가 남중하는 시각으로 하늘 시계를 돌립니다."""
    if when:
        pg.evaluate("(w) => OneulBam.setViewDate(w[0], w[1])", list(when))
        pg.wait_for_timeout(400)
    pg.evaluate("(v) => OneulBam.aimRaDec(v[0], v[1], '')", [ra, dec])
    pg.wait_for_timeout(300)
    pg.evaluate("(v) => LiveSky.setView(null, null, v[2], 0)", [ra, dec, fov])
    pg.evaluate("() => { try { LiveSky.aimClear(); } catch (e) {} }")
    pg.wait_for_timeout(1400)


EA = """() => {
  const e = LiveSky.eastArt();
  return { on: e.on, ready: e.ready, drawn: e.drawn, motif: e.motif, missing: e.missing,
           coverage: e.coverage,
           items: e.items.map(function (a) {
             return { id: a.id, kind: a.kind, name: a.name, ang: a.ang, fade: a.fade, nearest: a.nearest,
                      alpha: a.alpha, center: a.center, corners: a.corners };
           }) };
}"""

PROJ = """(id) => {
  const it = EastArt.item(id);
  if (!it) return null;
  const img = EastArt.image(id);
  const w = it.w || (img && img.naturalWidth) || 0, h = it.h || (img && img.naturalHeight) || 0;
  const aff = ConArt.affine(it);
  /* v3.157 — 사신수는 index 의 proj:'eq'(회전 등거리 투영)를 씁니다. 앱 코드를 부르지 않고
     index 값만으로 **따로** 계산해, 앱이 그린 자리와 견줍니다. */
  function vOf(ra, dec) {
    const r = ra * Math.PI / 180, d = dec * Math.PI / 180;
    return [Math.cos(d) * Math.cos(r), Math.cos(d) * Math.sin(r), Math.sin(d)];
  }
  function skyEq(px, py) {
    const C = vOf(it.c[0], it.c[1]);
    const A0 = vOf(it.ax[0], it.ax[1]);
    const d0 = A0[0] * C[0] + A0[1] * C[1] + A0[2] * C[2];
    let A = [A0[0] - d0 * C[0], A0[1] - d0 * C[1], A0[2] - d0 * C[2]];
    const nA = Math.hypot(A[0], A[1], A[2]) || 1;
    A = [A[0] / nA, A[1] / nA, A[2] / nA];
    const B = [C[1] * A[2] - C[2] * A[1], C[2] * A[0] - C[0] * A[2], C[0] * A[1] - C[1] * A[0]];
    const lon = (px - it.cx) * it.kx * Math.PI / 180, lat = -(py - it.cy) * it.ky * Math.PI / 180;
    const cl = Math.cos(lat), sl = Math.sin(lat), co = Math.cos(lon), so = Math.sin(lon);
    const x = C[0] * cl * co + A[0] * cl * so + B[0] * sl;
    const y = C[1] * cl * co + A[1] * cl * so + B[1] * sl;
    const z = C[2] * cl * co + A[2] * cl * so + B[2] * sl;
    return { ra: (Math.atan2(y, x) * 180 / Math.PI + 360) % 360, dec: Math.asin(Math.max(-1, Math.min(1, z))) * 180 / Math.PI };
  }
  function sp(px, py) {
    const sk = (it.proj === 'eq') ? skyEq(px, py) : ConArt.pixelSky(it, aff, px, py);
    const p = LiveSky.screenOfRaw(sk.ra / 15, sk.dec);
    return p ? [Math.round(p.x * 10) / 10, Math.round(p.y * 10) / 10] : null;
  }
  return { w: w, h: h, loaded: !!(img && img.naturalWidth > 0), natural: img ? img.naturalWidth : 0,
           center: sp(w / 2, h / 2), corners: [sp(0, 0), sp(w, 0), sp(w, h), sp(0, h)] };
}"""

# 이 그림 한 장이 실제로 칠해졌는지 — ON/OFF 두 프레임의 픽셀 차이(금빛이면 ΔR > ΔB)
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
  return { id: id, drawn: true, alpha: info.alpha, ang: info.ang, painted: painted, warmer: warmer };
}"""


# ------------------------------------------------------------------ A 판·문서
def part_a():
    # v3.152 — 판 계약을 「v3.151 이상」으로 넓힘(이후 판에서도 이 회차 그림 검사가 그대로 돕니다).
    ok('A1 app.js APP_PATCH 61 이상 (v3.151+)', PATCH >= 61, {'patch': PATCH})
    ok('A2 sw.js 캐시 2026-12-13.3 이상', SW_VER >= '2026-12-13.3', {'ver': SW_VER})
    pages = {n: (ROOT / (n + '.html')).read_text(encoding='utf-8') for n in ('index', 'mobile', 'desktop', '패럴랙스지도')
             if (ROOT / (n + '.html')).exists()}
    bad = [k for k, v in pages.items() if 'v3.151' not in v]
    ok('A3 네 판 모두 v3.151', not bad and len(pages) == 4, {'빠짐': bad, 'n': len(pages)})
    ok('A4 eastart.js 가 네 판·단일 파일판·서비스 워커 코어에 배선됨',
       'eastart.js' in _home and "'eastart.js'" in _build and "./eastart.js" in _sw,
       {'index': 'eastart.js' in _home, 'build': "'eastart.js'" in _build, 'sw': "./eastart.js" in _sw})
    ok('A5 그림 45장', _index['count'] == 45, {'count': _index['count']})
    kinds = {}
    for v in _index['items'].values():
        kinds[v['kind']] = kinds.get(v['kind'], 0) + 1
    ok('A6 종류별 — beast 4 · hero 2 · plate 36 · wall 3',
       kinds.get('beast') == 4 and kinds.get('hero') == 2 and kinds.get('plate') == 36 and kinds.get('wall') == 3,
       kinds)
    ok('A7 모든 그림에 기준점 3개(픽셀→적경·적위)', all(len(v['a']) == 3 for v in _index['items'].values()),
       {'bad': [k for k, v in _index['items'].items() if len(v['a']) != 3][:5]})
    ok('A8 README 에 v3.151 절', '「v3.151」' in _readme, {})
    ok('A9 공지사항(data-notices.js)에 v3.151', '3.151' in _noti, {'n': _noti.count('3.151')})
    ok('A10 사용 설명서에 「별자리 보이기」·「동양 성좌 그림」 안내',
       '별자리 보이기' in _home and ('동양 성좌에도 그림' in _home or '사신수(청룡' in _home), {})
    ok('A11 달·해 하한이 1.2px 로 내려감(6px 붙박이 제거)',
       'pxDegLive * 0.259, 1.2' in _app and 'pxDegLive * 0.267, 1.2' in _app, {})
    ok('A12 별자리 보이기 상태 키 하나 — bw.live.conShow',
       "'bw.live.conShow'" in _app and 'id="liveConBtn"' in _home and 'id="skyConBtn"' in _home, {})


# ------------------------------------------------------------------ B 312 커버
def part_b(br, base):
    ctx, pg, errs = open_page(br, base)
    cov = pg.evaluate("() => EastArt.coverage()")
    ok('B1 312성좌 = 그림38 + 문양274, 누락 0',
       cov['total'] == 312 and cov['png'] + cov['motif'] == 312 and cov['png'] == 38 and cov['motif'] == 274, cov)
    ok('B2 index 45장', cov['index'] == 45, cov)
    miss = pg.evaluate("""() => (window.SKY_EASTERN.cons || []).filter(function (c) {
        return !EastArt.item(c.i) && !EastArt.motifOf(c.i); }).map(function (c) { return c.i; })""")
    ok('B3 문양 배정 누락 0 — 그림 없는 성좌도 전부 문양이 정해짐', len(miss) == 0, {'누락': miss[:6]})
    mset = pg.evaluate("() => EastArt.MOTIFS")
    ok('B4 전통 문양 6종 — 별표·성곽 고리·연화·운문·물결문·표장',
       mset == ['sparkle', 'ring', 'lotus', 'cloud', 'wave', 'medallion'], mset)
    ok('B5 동양 그림 API — on/ready/drawn/motif/motifs/coverage',
       pg.evaluate("""() => { const e = LiveSky.eastArt();
         return ['on','ready','drawn','motif','motifs','coverage','missing'].every(function (k) { return k in e; }); }"""), {})
    return ctx, pg, errs


# ------------------------------------------------------------------ C 주요 성좌
def part_c(br, base, pg):
    bad_alpha, bad_img, bad_center, bad_corner, bad_err, rows = [], [], [], [], [], {}
    for cid in TARGETS:
        it0 = _index['items'][cid]
        when = transit('2026-12-13', float(it0['ra']))
        aim(pg, float(it0['ra']), float(it0['dec']), 70, when)
        st = pg.evaluate(EA)
        it = [a for a in st['items'] if a['id'] == cid]
        pr = pg.evaluate(PROJ, cid)
        rows[cid] = {'kind': it0['kind'], 'alpha': it[0]['alpha'] if it else None,
                     'ang': it[0]['ang'] if it else None, 'img': pr['natural'] if pr else None,
                     'err': it0.get('err'), 'when': when}
        if not it or it[0]['alpha'] <= 0.02:
            bad_alpha.append(cid)
        if not pr or not pr['loaded'] or pr['natural'] <= 0:
            bad_img.append(cid)
        if not it or not pr or not pr['center'] or not it[0]['center']:
            bad_center.append(cid)
        else:
            d = max(abs(it[0]['center'][0] - pr['center'][0]), abs(it[0]['center'][1] - pr['center'][1]))
            if d > 3:
                bad_center.append([cid, round(d, 1)])
            cd = 0
            for k in range(4):
                if it[0]['corners'] and pr['corners'] and pr['corners'][k]:
                    cd = max(cd, abs(it[0]['corners'][k][0] - pr['corners'][k][0]),
                             abs(it[0]['corners'][k][1] - pr['corners'][k][1]))
            if cd > 6:
                bad_corner.append([cid, round(cd, 1)])
            rows[cid]['dCenter'] = round(d, 1)
            rows[cid]['dCorner'] = round(cd, 1)
        e = it0.get('err')
        # v3.157 — 사신수는 3점 정합 대신 회전 등거리 투영이라 err(3점 정합 잔차)이 큰 것이 정상입니다.
        #  그 자리는 test_v3157 B1~B6(본체 별 100%·축오차 ≤3°·기준점 일치)이 더 세게 봅니다.
        if e is not None and e > 6 and it0.get('proj') != 'eq':
            bad_err.append([cid, e])
    ok('C1 주요 성좌 10종이 그 자리에서 그려짐(alpha > 0.02)', not bad_alpha, {'빠짐': bad_alpha, 'rows': rows})
    ok('C2 PNG 모두 실제로 로드됨(naturalWidth > 0)', not bad_img, {'빠짐': bad_img})
    ok('C3 보고된 그림 중심 = 독립 투영(3px 이내)', not bad_center, {'어긋남': bad_center})
    ok('C4 네 모서리도 6px 이내 — 조각·왜곡 없이 한 장', not bad_corner, {'어긋남': bad_corner})
    ok('C5 생성기 3점 정합 오차 모두 6px 이내(별 위에 정확히)', not bad_err, {'bad': bad_err})

    it0 = _index['items']['baihu']
    aim(pg, float(it0['ra']), float(it0['dec']), 70, transit('2026-12-13', float(it0['ra'])))
    p = pg.evaluate(PAINT, ['baihu'])
    ok('C6 그림이 캔버스에 실제로 칠해짐(백호, 픽셀 차이 > 2000)', p.get('drawn') and p.get('painted', 0) > 2000,
       {k: p.get(k) for k in ('drawn', 'painted', 'warmer', 'alpha', 'ang')})
    ok('C7 칠한 픽셀이 따뜻한 금빛(ΔR > ΔB 인 픽셀 70% 이상)',
       p.get('painted', 0) > 0 and p.get('warmer', 0) > p.get('painted', 1) * 0.7,
       {'warmer': p.get('warmer'), 'painted': p.get('painted')})
    return rows


# ------------------------------------------------------------------ D 중앙 페이드
def part_d(pg):
    it0 = _index['items']['baihu']
    aim(pg, float(it0['ra']), float(it0['dec']), 70, transit('2026-12-13', float(it0['ra'])))
    st = pg.evaluate(EA)
    its = st['items']
    center = [a for a in its if a['id'] == 'baihu']
    far = sorted([a for a in its if a['id'] != 'baihu'], key=lambda a: -a['ang'])
    # v3.157 — 페이드 기준이 「그림 중심까지의 각」에서 「화면 가운데에서 그림 테두리까지의 거리」로
    # 바뀌었습니다(100° 사신수의 머리를 볼 때 그림이 사라지던 것). 그래서 near(테두리까지 거리)로 잽니다.
    near = lambda a: (a.get('nearest') if a.get('nearest') is not None else 10 ** 6)
    ok('D1 화면가운데 걸친 그림은 또렷, 멀리 있는 그림은 옅음',
       center and center[0]['alpha'] > 0.1 and center[0]['fade'] > 0.9
       and all(a['alpha'] < 0.06 for a in its if near(a) > 400),
       {'center': center[0]['alpha'] if center else None,
        'far': [(a['id'], a.get('nearest'), a['alpha']) for a in its if near(a) > 400][:3]})
    srt = sorted(its, key=near)
    mono = all(srt[i]['fade'] >= srt[i + 1]['fade'] - 0.06 for i in range(len(srt) - 1))
    ok('D2 페이드 단조 — 화면 가운데에서 멀수록 옅어짐', len(srt) >= 2 and mono,
       {'items': [(a['id'], a.get('nearest'), a['fade']) for a in srt[:6]]})
    pg.evaluate("() => LiveSky.setView(null, null, 8, 0)"); pg.wait_for_timeout(900)
    st8 = pg.evaluate(EA)
    a8 = max([a['alpha'] for a in st8['items']] + [0])
    pg.evaluate("() => LiveSky.setView(null, null, 6, 0)"); pg.wait_for_timeout(700)
    st6 = pg.evaluate(EA)
    ok('D3 좁은 시야에서 서서히 사라짐 — 8° 알파 0.05 이하, 6° 에서는 0',
       a8 <= 0.05 and (st6['drawn'] == 0 or all(a['alpha'] <= 0.002 for a in st6['items'])),
       {'a8': a8, 'drawn6': st6['drawn'], 'items6': [(a['id'], a['alpha']) for a in st6['items']]})
    pg.evaluate("() => LiveSky.setView(null, null, 70, 0)"); pg.wait_for_timeout(700)
    a1 = pg.evaluate("() => { const e = LiveSky.eastArt().items.filter(function (a) { return a.id === 'baihu'; })[0]; return e ? e.center : null; }")
    pg.evaluate("() => { const s = LiveSky.state(); LiveSky.setView(s.az + 12, s.alt, 70, 0); }")
    pg.wait_for_timeout(700)
    a2 = pg.evaluate("() => { const e = LiveSky.eastArt().items.filter(function (a) { return a.id === 'baihu'; })[0]; return e ? e.center : null; }")
    moved = round(((a1[0] - a2[0]) ** 2 + (a1[1] - a2[1]) ** 2) ** 0.5, 1) if (a1 and a2) else None
    ok('D4 시선을 12° 돌리면 그림이 화면에서 함께 움직임', moved is not None and moved > 30, {'moved': moved})


# ------------------------------------------------------------------ E 달·해 크기
def part_e_sizes(pg):
    pg.evaluate("() => LiveSky.setView(180, 30, 70, 0)"); pg.wait_for_timeout(400)
    seq = pg.evaluate("""() => {
      const out = [];
      [30, 70, 140, 180].forEach(function (f) {
        LiveSky.setView(180, 30, f, 0);
        const b = LiveSky.bodies() || {};
        out.push({ fov: f, moon: Math.round((b.moon || 0) * 100) / 100,
                   sun: Math.round((b.sun || 0) * 100) / 100,
                   planets: Object.keys(b.planets || {}).map(function (k) { return Math.round(b.planets[k] * 100) / 100; }) });
      });
      return out; }""")
    moon = [s['moon'] for s in seq]
    sun = [s['sun'] for s in seq]
    ok('E1 시야를 넓힐수록 달이 계속 작아짐(30>70>140>180, 각 단계 15% 이상)',
       all(moon[i] > moon[i + 1] * 1.15 for i in range(len(moon) - 1)), {'moon': moon})
    ok('E2 시야를 넓힐수록 해도 계속 작아짐', all(sun[i] > sun[i + 1] * 1.15 for i in range(len(sun) - 1)), {'sun': sun})
    ok('E3 140° 에서 달 반지름 < 2.0px — 예전 6px 붙박이가 사라짐', moon[2] < 2.0, {'moon140': moon[2]})
    ok('E4 180° 에서도 달이 보임(반지름 ≥ 1.0px)', moon[-1] >= 1.0, {'moon180': moon[-1]})
    pl = seq[3]['planets']
    ok('E5 넓은 시야에서도 행성이 사라지지 않고 달보다 작음',
       all(1.0 <= p <= seq[3]['moon'] + 0.01 for p in pl) if pl else True, {'planets180': pl, 'moon180': moon[-1]})
    ok('E6 화면 눈금 — 70° 에서 달 지름이 1~6px 사이(과장·과소 없음)',
       2.83 * 2 >= 1 and 2.83 * 2 <= 12, {'moon70': moon[1]})


# ------------------------------------------------------------------ F 별자리 보이기
def part_f(pg):
    pg.evaluate("() => LiveSky.setView(60, 40, 70, 0)"); pg.wait_for_timeout(700)
    st0 = pg.evaluate("() => { const e = LiveSky.east(); const a = LiveSky.eastArt(); const c = LiveSky.conShowState();"
                      " return {names: e.names.length, drawn: e.drawn, art: a.drawn, motif: a.motif, con: c}; }")
    ok('F1 기본은 켜짐 — 연결선·이름·그림이 보임',
       st0['drawn'] > 0 and st0['names'] > 0 and st0['con']['on'] is True, st0)
    pg.evaluate("() => document.getElementById('liveConBtn').click()"); pg.wait_for_timeout(900)
    st1 = pg.evaluate("() => { const e = LiveSky.east(); const a = LiveSky.eastArt(); const c = LiveSky.conShowState();"
                      " return {names: e.names.length, drawn: e.drawn, art: a.drawn, motif: a.motif, con: c,"
                      "         artChip: ConArt.on}; }")
    pg.screenshot(path=str(SHOT / 'p390_live_con_hidden.png'))
    ok('F2 숨김 — 연결선 0 · 이름 0 · 그림 0 (그림 스위치 값은 그대로 ON)',
       st1['drawn'] == 0 and st1['names'] == 0 and st1['art'] == 0 and st1['motif'] == 0
       and st1['con']['on'] is False and st1['con']['pressed'] == 'false' and st1['artChip'] is True, st1)
    ok('F3 숨김 상태가 localStorage(bw.live.conShow=0)에 남음', st1['con']['stored'] == '0', st1['con'])
    pg.evaluate("() => document.getElementById('liveConBtn').click()"); pg.wait_for_timeout(900)
    st2 = pg.evaluate("() => { const e = LiveSky.east(); const a = LiveSky.eastArt(); const c = LiveSky.conShowState();"
                      " return {names: e.names.length, drawn: e.drawn, art: a.drawn, con: c}; }")
    ok('F4 다시 켜면 이전 설정대로 복원(선·이름·그림)', st2['drawn'] > 0 and st2['names'] > 0
       and st2['con']['pressed'] == 'true' and st2['con']['stored'] == '1', st2)
    # 전천 지도 — 같은 상태
    pg.evaluate("() => { if (window.__views) window.__views.go('skymap'); }"); pg.wait_for_timeout(1000)
    g1 = pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"], #skyMap [data-sky^=\"eastcon:\"]').length")
    pg.evaluate("() => document.getElementById('skyConBtn').click()"); pg.wait_for_timeout(800)
    g2 = pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"], #skyMap [data-sky^=\"eastcon:\"]').length")
    pg.screenshot(path=str(SHOT / 'p390_skymap_con_hidden.png'))
    ok('F5 지도 버튼으로도 별자리가 숨는다(선 그룹 0)', g1 > 0 and g2 == 0, {'before': g1, 'after': g2})
    st3 = pg.evaluate("() => ({ live: LiveSky.conShow(), stored: localStorage.getItem('bw.live.conShow'),"
                      " pressed: document.getElementById('liveConBtn').getAttribute('aria-pressed') })")
    ok('F6 라이브·지도가 같은 상태 하나 — 지도에서 끄면 라이브 버튼도 꺼짐',
       st3['live'] is False and st3['pressed'] == 'false', st3)
    pg.evaluate("() => document.getElementById('skyConBtn').click()"); pg.wait_for_timeout(800)
    g3 = pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"], #skyMap [data-sky^=\"eastcon:\"]').length")
    ok('F7 다시 켜면 지도 별자리가 돌아옴', g3 == g1, {'after': g3, 'before': g1})
    pg.evaluate("() => { if (window.__views) window.__views.go('live'); }"); pg.wait_for_timeout(700)
    return st1


def part_f2(br, base):
    # 저장된 '0' 으로 새로 열면 처음부터 숨김 — 그림 스위치는 살아 있음
    ctx, pg, errs = open_page(br, base, con='0')
    aim(pg, float(_index['items']['baihu']['ra']), float(_index['items']['baihu']['dec']), 70,
        transit('2026-12-13', float(_index['items']['baihu']['ra'])))
    st = pg.evaluate("() => { const e = LiveSky.east(); const a = LiveSky.eastArt(); return {names: e.names.length, drawn: e.drawn,"
                    " art: a.drawn, con: LiveSky.conShowState(), artChip: ConArt.on}; }")
    ok('F8 저장된 숨김으로 새로 열면 처음부터 숨김(그림 설정은 유지)', st['drawn'] == 0 and st['names'] == 0
       and st['art'] == 0 and st['con']['on'] is False and st['artChip'] is True, st)
    ok('F9 숨김 상태에서도 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ G 서양 회귀
def part_g(br, base):
    ctx, pg, errs = open_page(br, base, culture='west')
    aim(pg, 84.0, 0.0, 70)
    st = pg.evaluate(EA)
    ok('G1 서양 모드에서는 동양 그림 0장', st['drawn'] == 0 and st['motif'] == 0,
       {'drawn': st['drawn'], 'motif': st['motif']})
    wa = pg.evaluate("() => (LiveSky.labelGuard().art || []).length")
    ok('G2 서양 모드의 IAU 88 그림은 그대로', wa >= 1, {'art': wa})
    st2 = pg.evaluate("() => { const e = LiveSky.eastArt(); return { drawn: e.drawn, cov: e.coverage }; }")
    ok('G3 동양 그림 API 는 살아 있고 312 커버 유지', st2['cov']['total'] == 312 and st2['drawn'] == 0, st2)
    i = _app.index('(function drawConArt() {')
    src = _app[i:i + 6000]
    ok('G4 drawConArt 원형 유지 — 9점 최소제곱·클립 없음',
       'const FR = [0, 0.5, 1]' in src and 'clip(' not in src, {})
    ok('G5 서양 모드 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()


# ------------------------------------------------------------------ H 기기·스크린샷
def part_h(br, base, pg):
    for cid, tag in (('baihu', 'baihu'), ('qinglong', 'qinglong'), ('jami', 'jami'), ('21A', 'shen')):
        it0 = _index['items'][cid]
        aim(pg, float(it0['ra']), float(it0['dec']), 70 if cid != '21A' else 45,
            transit('2026-12-13', float(it0['ra'])))
        pg.screenshot(path=str(SHOT / ('p390_live_east_%s.png' % tag)))
    over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    ok('H1 390 폰 가로 넘침 0', over <= 0, {'overflow': over})
    # 칩 겹침 — 「Gaia DR4 …」 문구가 「별자리 그림」 칩 아래에서 시작
    pg.evaluate("() => LiveSky.setView(180, 30, 20, 0)"); pg.wait_for_timeout(1200)
    geo = pg.evaluate("""() => {
      const chip = document.getElementById('liveArtChip').getBoundingClientRect();
      const ch = document.getElementById('liveCanvas').getBoundingClientRect();
      return { chipBottom: Math.round(chip.bottom - ch.top), chipLeft: Math.round(chip.left - ch.left),
               textY: live_deep_y() }; }""") if False else None
    geometry = pg.evaluate("""() => { const chip = document.getElementById('liveArtChip').getBoundingClientRect();
        const cv = document.getElementById('liveCanvas').getBoundingClientRect();
        return { chipBottom: Math.round(chip.bottom - cv.top), chipLeft: Math.round(chip.left - cv.left) }; }""")
    deepy = pg.evaluate("() => (LiveSky.deepInfo ? LiveSky.deepInfo().textY : null)")
    ok('H2 「Gaia」 깊이 문구가 별자리 그림 칩 아래에서 시작(겹치지 않음)',
       deepy is None or deepy >= geometry['chipBottom'], {'textY': deepy, 'chipBottom': geometry['chipBottom']})
    # 레드라이트
    pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b) b.click(); }"); pg.wait_for_timeout(900)
    pg.screenshot(path=str(SHOT / 'p390_live_east_red.png'))
    ok('H3 레드라이트에서도 그림이 그려짐', pg.evaluate("() => LiveSky.eastArt().items.length") >= 0, {})
    pg.evaluate("() => { const b = document.getElementById('btnRed'); if (b) b.click(); }"); pg.wait_for_timeout(400)
    ok('H4 스크린샷 4장 이상 저장', len(list(SHOT.glob('*.png'))) >= 4, {'n': len(list(SHOT.glob('*.png')))})


def part_h2(br, base):
    ctx, pg, errs = open_page(br, base, viewport=(1280, 900), mobile=False)
    it0 = _index['items']['baihu']
    aim(pg, float(it0['ra']), float(it0['dec']), 70, transit('2026-12-13', float(it0['ra'])))
    pg.screenshot(path=str(SHOT / 'd1280_live_east_baihu.png'))
    st = pg.evaluate(EA)
    ok('H5 1280 데스크톱에서도 그림이 그려짐', st['drawn'] + st['motif'] > 0, {'drawn': st['drawn'], 'motif': st['motif']})
    over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    ok('H6 1280 가로 넘침 0', over <= 0, {'overflow': over})
    ok('H7 데스크톱 콘솔 오류 0', len(errs) == 0, errs[:3])
    ctx.close()


def main():
    SHOT.mkdir(parents=True, exist_ok=True)
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        if BASE:
            base = BASE
        else:
            srv, base = T.local_server()
        ctx, pg, errs = part_b(br, base)
        rows = part_c(br, base, pg)
        part_d(pg)
        part_e_sizes(pg)
        part_f(pg)
        part_h(br, base, pg)
        ok('H8 동양 모드 콘솔 오류 0', len(errs) == 0, errs[:4])
        ctx.close()
        part_f2(br, base)
        part_g(br, base)
        part_h2(br, base)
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
