/* =========================================================================
   PARALLAX — 천문 계산 엔진 (astro.js)
   근거:
   · 태양 위치: NOAA Solar Calculator 방식(저정밀, 오차 약 ±0.01°)
   · 달·행성 위치: Paul Schlyter, "Computing planetary positions" (저정밀, 행성 오차 약 1~2′)
   · 좌표 변환·항성시: Meeus, Astronomical Algorithms 표준식
   · 일출·일몰·박명·월출·월몰: 고도를 2분 간격으로 표본화해 해(根)를 보간
   정밀도: 시각 ±1~2분, 위치 ±0.1~0.3°. 계획용 근사값이며 정밀 관측 계획에는
   Stellarium / KASI 자료를 함께 쓰세요.
   ========================================================================= */
window.Astro = (function () {
  'use strict';

  const RAD = Math.PI / 180;
  const DEG = 180 / Math.PI;
  const J2000 = 2451545.0;
  const AU_KM = 149597870.7;

  /* ------------------------------------------------------------- 유틸 */
  function mod(x, m) { return ((x % m) + m) % m; }
  function sinD(x) { return Math.sin(x * RAD); }
  function cosD(x) { return Math.cos(x * RAD); }
  function tanD(x) { return Math.tan(x * RAD); }

  function jdFromDate(date) { return date.getTime() / 86400000 + 2440587.5; }
  function dateFromJd(jd) { return new Date((jd - 2440587.5) * 86400000); }

  /** 'YYYY-MM-DD' + 'HH:MM' (KST) → Date(UTC 기준 절대시각) */
  function localToDate(dateStr, timeStr) {
    const [y, m, d] = dateStr.split('-').map(Number);
    let hh = 0, mm = 0;
    if (timeStr) { const p = timeStr.split(':').map(Number); hh = p[0] || 0; mm = p[1] || 0; }
    return new Date(Date.UTC(y, m - 1, d, hh, mm) - 9 * 3600000);
  }
  /** 그 날짜(KST)의 0시 */
  function localMidnight(dateStr) { return localToDate(dateStr, '00:00'); }
  function localNoon(dateStr) { return localToDate(dateStr, '12:00'); }

  function fmtClock(jd) {
    if (jd == null || isNaN(jd)) return '—';
    const d = dateFromJd(jd);
    const kst = new Date(d.getTime() + 9 * 3600000);
    // 분 단위로 반올림 (JD 부동소수 오차로 18:59:59가 18:59로 보이는 것 방지)
    const total = Math.round(kst.getUTCHours() * 60 + kst.getUTCMinutes() + kst.getUTCSeconds() / 60);
    const hh = String(Math.floor(total / 60) % 24).padStart(2, '0');
    const mm = String(total % 60).padStart(2, '0');
    return hh + ':' + mm;
  }
  function fmtDateShort(jd) {
    if (jd == null || isNaN(jd)) return '';
    const d = dateFromJd(jd);
    const kst = new Date(d.getTime() + 9 * 3600000);
    return (kst.getUTCMonth() + 1) + '/' + kst.getUTCDate();
  }
  function fmtDateKorean(jd) {
    const d = dateFromJd(jd);
    const kst = new Date(d.getTime() + 9 * 3600000);
    return (kst.getUTCMonth() + 1) + '월 ' + kst.getUTCDate() + '일';
  }

  /* ------------------------------------------------------------- 태양 */
  function sunPos(jd) {
    const n = jd - J2000;
    const L = mod(280.460 + 0.9856474 * n, 360);
    const g = mod(357.528 + 0.9856003 * n, 360) * RAD;
    const lambda = (L + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * RAD;
    const eps = (23.439 - 0.0000004 * n) * RAD;
    const ra = Math.atan2(Math.cos(eps) * Math.sin(lambda), Math.cos(lambda));
    const dec = Math.asin(Math.sin(eps) * Math.sin(lambda));
    const dist = 1.00014 - 0.01671 * Math.cos(g) - 0.00014 * Math.cos(2 * g);
    return {
      raH: mod(ra * DEG, 360) / 15,
      decD: dec * DEG,
      distAU: dist,
      lambdaD: mod(lambda * DEG, 360)
    };
  }

  /* --------------------------------------------------------------- 달 */
  function moonPos(jd) {
    const d = jd - 2451543.5;
    const N = 125.1228 - 0.0529538083 * d;
    const inc = 5.1454;
    const w = 318.0634 + 0.1643573223 * d;
    const a = 60.2666;
    const e = 0.054900;
    const M = mod(115.3654 + 13.0649929509 * d, 360);

    // 케플러 방정식
    let E = M + e * DEG * Math.sin(M * RAD) * (1 + e * Math.cos(M * RAD));
    for (let k = 0; k < 6; k++) {
      E = E - (E - e * DEG * Math.sin(E * RAD) - M) / (1 - e * Math.cos(E * RAD));
    }
    const xv = a * (Math.cos(E * RAD) - e);
    const yv = a * Math.sqrt(1 - e * e) * Math.sin(E * RAD);
    const r0 = Math.sqrt(xv * xv + yv * yv);
    const v = Math.atan2(yv, xv) * DEG;

    // 궤도면 → 황도 좌표 (표준 회전)
    const vw = (v + w) * RAD;
    const cosVW = Math.cos(vw), sinVW = Math.sin(vw);
    const cosN = cosD(N), sinN = sinD(N), cosI = cosD(inc);
    const xh = cosN * cosVW - sinN * sinVW * cosI;
    const yh = sinN * cosVW + cosN * sinVW * cosI;
    const zh = sinVW * sinD(inc);
    let lon = Math.atan2(yh, xh) * DEG;
    let lat = Math.asin(zh) * DEG;
    let r = r0;

    // 태양 평균 요소
    const Ls = mod(280.460 + 0.9856474 * d, 360);
    const Ms = mod(357.528 + 0.9856003 * d, 360);
    const Lm = mod(N + w + M, 360);
    const D = mod(Lm - Ls, 360);
    const F = mod(Lm - N, 360);
    const Mm = M;

    // 주요 섭동항
    lon += -1.274 * sinD(Mm - 2 * D)
         + 0.658 * sinD(2 * D)
         - 0.186 * sinD(Ms)
         - 0.059 * sinD(2 * Mm - 2 * D)
         - 0.057 * sinD(Mm - 2 * D + Ms)
         + 0.053 * sinD(Mm + 2 * D)
         + 0.046 * sinD(2 * D - Ms)
         + 0.041 * sinD(Mm - Ms)
         - 0.035 * sinD(D)
         - 0.031 * sinD(Mm + Ms)
         - 0.015 * sinD(2 * F - 2 * D)
         + 0.011 * sinD(Mm - 4 * D);
    lat += -0.173 * sinD(F - 2 * D)
         - 0.055 * sinD(Mm - F - 2 * D)
         - 0.046 * sinD(Mm + F - 2 * D)
         + 0.033 * sinD(F + 2 * D)
         + 0.017 * sinD(2 * Mm + F);
    r += -0.58 * cosD(Mm - 2 * D)
       - 0.46 * cosD(2 * D);

    // 황도 → 적도
    const eps = (23.4393 - 3.563e-7 * d) * RAD;
    const xe = r * cosD(lat) * cosD(lon);
    const ye = r * cosD(lat) * sinD(lon);
    const ze = r * sinD(lat);
    const xe2 = xe;
    const ye2 = ye * Math.cos(eps) - ze * Math.sin(eps);
    const ze2 = ye * Math.sin(eps) + ze * Math.cos(eps);
    const ra = Math.atan2(ye2, xe2) * DEG;
    const dec = Math.atan2(ze2, Math.sqrt(xe2 * xe2 + ye2 * ye2)) * DEG;

    return {
      raH: mod(ra, 360) / 15,
      decD: dec,
      distKm: r * 6378.14,
      lambdaD: mod(lon, 360),
      betaD: lat
    };
  }

  /* ------------------------------------------------------------- 행성 */
  // Schlyter 궤도 요소 (d = JD - 2451543.5 기준)
  const PLANET_ELEMENTS = {
    mercury: { N: [48.3313, 3.24587e-5], i: [7.0047, 5.0e-8], w: [29.1241, 1.01444e-5], a: [0.387098, 0], e: [0.205635, 5.59e-10], M: [168.6562, 4.0923344368] },
    venus:   { N: [76.6799, 2.46590e-5], i: [3.3946, 2.75e-8],  w: [54.8910, 1.38374e-5], a: [0.723330, 0], e: [0.006773, -1.302e-9], M: [48.0052, 1.6021302244] },
    mars:    { N: [49.5574, 2.11081e-5], i: [1.8497, -1.78e-8], w: [286.5016, 2.92961e-5], a: [1.523688, 0], e: [0.093405, 2.516e-9], M: [18.6021, 0.5240207766] },
    jupiter: { N: [100.4542, 2.76854e-5], i: [1.3030, -1.557e-7], w: [273.8777, 1.64505e-5], a: [5.20256, 0], e: [0.048498, 4.469e-9], M: [19.8950, 0.0830853001] },
    saturn:  { N: [113.6634, 2.38980e-5], i: [2.4886, -1.081e-7], w: [339.3939, 2.97661e-5], a: [9.55475, 0], e: [0.055546, -9.499e-9], M: [316.9670, 0.0334442282] },
    uranus:  { N: [74.0005, 1.3978e-5], i: [0.7733, 1.9e-8],   w: [96.6612, 3.0565e-5], a: [19.18171, -1.55e-8], e: [0.047318, 7.45e-9], M: [142.5905, 0.011725806] },
    neptune: { N: [131.7806, 3.0173e-5], i: [1.7700, -2.55e-7], w: [272.8461, -6.027e-6], a: [30.05826, 3.313e-8], e: [0.008606, 2.15e-9], M: [260.2471, 0.005995147] }
  };
  const PLANET_DIAM_KM = { mercury: 4879, venus: 12104, mars: 6792, jupiter: 142984, saturn: 120536, uranus: 51118, neptune: 49528 };
  const PLANET_KR = { mercury: '수성', venus: '금성', mars: '화성', jupiter: '목성', saturn: '토성', uranus: '천왕성', neptune: '해왕성' };

  function planetPos(key, jd) {
    const d = jd - 2451543.5;
    const el = PLANET_ELEMENTS[key];
    const N = mod(el.N[0] + el.N[1] * d, 360);
    const inc = el.i[0] + el.i[1] * d;
    const w = mod(el.w[0] + el.w[1] * d, 360);
    const a = el.a[0] + el.a[1] * d;
    const e = el.e[0] + el.e[1] * d;
    const M = mod(el.M[0] + el.M[1] * d, 360);

    let E = M + e * DEG * Math.sin(M * RAD) * (1 + e * Math.cos(M * RAD));
    for (let k = 0; k < 8; k++) {
      E = E - (E - e * DEG * Math.sin(E * RAD) - M) / (1 - e * Math.cos(E * RAD));
    }
    const xv = a * (Math.cos(E * RAD) - e);
    const yv = a * Math.sqrt(1 - e * e) * Math.sin(E * RAD);
    const v = Math.atan2(yv, xv) * DEG;
    const r = Math.sqrt(xv * xv + yv * yv);

    // 황도 직교좌표 (태양 중심)
    let xh = r * (cosD(N) * cosD(v + w) - sinD(N) * sinD(v + w) * cosD(inc));
    let yh = r * (sinD(N) * cosD(v + w) + cosD(N) * sinD(v + w) * cosD(inc));
    let zh = r * (sinD(v + w) * sinD(inc));

    // 목성·토성·천왕성 섭동 (간략)
    const Mj = mod(19.8950 + 0.0830853001 * d, 360);
    const Ms = mod(316.9670 + 0.0334442282 * d, 360);
    const Mu = mod(142.5905 + 0.011725806 * d, 360);
    let lon = Math.atan2(yh, xh) * DEG;
    let lat = Math.atan2(zh, Math.sqrt(xh * xh + yh * yh)) * DEG;

    if (key === 'jupiter') {
      lon += -0.332 * sinD(2 * Mj - 5 * Ms - 67.6) - 0.056 * sinD(2 * Mj - 2 * Ms + 21)
           + 0.042 * sinD(3 * Mj - 5 * Ms + 21) - 0.036 * sinD(Mj - 2 * Ms)
           + 0.022 * cosD(Mj - Ms) + 0.023 * sinD(2 * Mj - 3 * Ms + 52)
           - 0.016 * sinD(Mj - 5 * Ms - 69);
    } else if (key === 'saturn') {
      lon += 0.812 * sinD(2 * Mj - 5 * Ms - 67.6) - 0.229 * cosD(2 * Mj - 4 * Ms - 2)
           + 0.119 * sinD(Mj - 2 * Ms - 3) + 0.046 * sinD(2 * Mj - 6 * Ms - 69)
           + 0.014 * sinD(Mj - 3 * Ms + 32);
      lat += -0.020 * cosD(2 * Mj - 4 * Ms - 2) + 0.018 * sinD(2 * Mj - 6 * Ms - 49);
    } else if (key === 'uranus') {
      lon += 0.040 * sinD(Ms - 2 * Mu + 6) + 0.035 * sinD(Ms - 3 * Mu + 33) - 0.015 * sinD(Mj - Mu + 20);
    }
    if (key === 'jupiter' || key === 'saturn' || key === 'uranus') {
      xh = r * cosD(lat) * cosD(lon);
      yh = r * cosD(lat) * sinD(lon);
      zh = r * sinD(lat);
    }

    // 태양 위치(지구에서 본) → 지구 중심 행성 좌표
    const sun = sunPos(jd);
    const xs = sun.distAU * cosD(sun.lambdaD);
    const ys = sun.distAU * sinD(sun.lambdaD);
    const xg = xh + xs;
    const yg = yh + ys;
    const zg = zh;

    const eps = (23.4393 - 3.563e-7 * d) * RAD;
    const xe = xg;
    const ye = yg * Math.cos(eps) - zg * Math.sin(eps);
    const ze = yg * Math.sin(eps) + zg * Math.cos(eps);
    const ra = mod(Math.atan2(ye, xe) * DEG, 360);
    const dec = Math.atan2(ze, Math.sqrt(xe * xe + ye * ye)) * DEG;
    const delta = Math.sqrt(xg * xg + yg * yg + zg * zg);

    // 이각·위상각
    const dot = xg * xs + yg * ys + zg * 0;
    const elong = Math.acos(Math.max(-1, Math.min(1, dot / (delta * sun.distAU)))) * DEG;
    const cosPh = (r * r + delta * delta - sun.distAU * sun.distAU) / (2 * r * delta);
    const phase = Math.acos(Math.max(-1, Math.min(1, cosPh))) * DEG;

    // 겉보기 등급 (Meeus 계열 근사식)
    let mag;
    const base = 5 * Math.log10(r * delta);
    switch (key) {
      case 'mercury': mag = -0.42 + base + 0.0380 * phase - 0.000273 * phase * phase + 0.000002 * phase * phase * phase; break;
      case 'venus':   mag = -4.40 + base + 0.0009 * phase + 0.000239 * phase * phase - 0.00000065 * phase * phase * phase; break;
      case 'mars':    mag = -1.52 + base + 0.016 * phase; break;
      case 'jupiter': mag = -9.40 + base + 0.005 * phase; break;
      case 'saturn': {
        // 고리 벌어짐 B: 2025년 고리면 통과, 2032년 최대 → 주기 29.46년
        const years = 2000.0 + (jd - 2451545.0) / 365.25;
        const B = 27.0 * Math.sin(2 * Math.PI * (years - 2025.75) / 29.4571);
        mag = -8.88 + base - 2.60 * Math.abs(Math.sin(B * RAD)) + 1.25 * Math.pow(Math.sin(B * RAD), 2);
        break;
      }
      case 'uranus':  mag = -7.19 + base; break;
      case 'neptune': mag = -6.87 + base; break;
      default: mag = 0;
    }

    return {
      key, name: PLANET_KR[key], raH: ra / 15, decD: dec,
      rAU: r, distAU: delta, elongD: elong, phaseD: phase,
      mag: Math.round(mag * 10) / 10,
      illum: (1 + Math.cos(phase * RAD)) / 2,
      diamArcsec: (PLANET_DIAM_KM[key] / (delta * AU_KM)) * 206264.8
    };
  }

  /* ------------------------------- 왜소행성·소행성·혜성·주요 위성 (v3.261)
     JPL Small-Body Database / Horizons 궤도 요소(epoch JD 2461399.5 = 2026-12-25 TDB).
     · kind 'orbit': 왜소행성·소행성 — H·G 절대등급 모델로 겉보기 등급 계산
     · kind 'comet': 혜성 — M1 + 5 log10(Δ) + K1 log10(r)
     · kind 'moon':  모행성의 위치를 그대로 쓰고 밝기·지름만 이 표에서(모행성에서 최대 수십 분 이내)
     기존 행성(planetPos)과 같은 저정밀 케플러 근사이며, 위치 오차도 행성과 같은 수준입니다.
     (2026-12-25 JPL Horizons 관측 적경·적위와 대조: 세레스·베스타·베누·67P·핼리 0.1° 안팎,
      명왕성·에리스·하우메아·마케마케 0.03° 안쪽 — 행성 계산과 같은 좌표계·정밀도) */
  const MINOR_BODIES = {
    ceres:    { kind: 'orbit', name: '세레스',   epoch: 2461399.5, a: 2.7666324808, e: 0.0798961497, i: 10.5861946, om: 80.2473262, w: 73.0689993, ma: 317.2883651, n: 0.2141789903, H: 3.34, G: 0.12, diamKm: 939.4 },
    pluto:    { kind: 'orbit', name: '명왕성',   epoch: 2461399.5, a: 39.7189164, e: 0.2495072, i: 17.0890647, om: 110.2577958, w: 115.1722908, ma: 52.8333852, n: 0.0039373483, H: -0.55, G: 0.15, diamKm: 2376.6 },
    eris:     { kind: 'orbit', name: '에리스',   epoch: 2461399.5, a: 67.8781930, e: 0.4392810, i: 43.9776079, om: 35.9846489, w: 150.8692212, ma: 212.0556457, n: 0.0017624170, H: -1.26, G: 0.15, diamKm: 2326 },
    haumea:   { kind: 'orbit', name: '하우메아', epoch: 2461399.5, a: 43.1109525, e: 0.1933153, i: 28.2084842, om: 121.7854138, w: 240.4661888, ma: 224.1241396, n: 0.0034819478, H: 0.14, G: 0.15, diamKm: 1740 },
    makemake: { kind: 'orbit', name: '마케마케', epoch: 2461399.5, a: 45.6202388, e: 0.1576112, i: 29.0226212, om: 79.3246114, w: 297.0471638, ma: 170.6242340, n: 0.0031986600, H: -0.25, G: 0.15, diamKm: 1430 },
    vesta:    { kind: 'orbit', name: '베스타',   epoch: 2461399.5, a: 2.3610381, e: 0.0902704, i: 7.1439022, om: 103.6990313, w: 151.3859547, ma: 135.3325131, n: 0.2716749621, H: 3.25, G: 0.32, diamKm: 522.8 },
    bennu:    { kind: 'orbit', name: '베누',     epoch: 2461399.5, a: 1.1259305, e: 0.2036570, i: 6.0329948, om: 1.9651194, w: 66.4030776, ma: 236.6315123, n: 0.8249671, H: 20.21, G: -0.031, diamKm: 0.49 },
    '67p':    { kind: 'comet', name: '67P/추류모프-게라시멘코', epoch: 2461399.5, a: 3.4589777, e: 0.6494332, i: 3.8658577, om: 36.2826722, w: 22.2415255, ma: 287.7494419, n: 0.1532083479, M1: 12.9, K1: 7.5, diamKm: 4.3 },
    halley:   { kind: 'comet', name: '1P/핼리 혜성', epoch: 2461399.5, a: 17.8598378, e: 0.9680431, i: 162.2003960, om: 59.1941547, w: 112.0955162, ma: 194.9755598, n: 0.0130583350, M1: 5.5, K1: 8.0, diamKm: 11 },
    io:       { kind: 'moon', parent: 'jupiter', name: '이오', mag: 5.0, diamKm: 3643 },
    europa:   { kind: 'moon', parent: 'jupiter', name: '유로파', mag: 5.3, diamKm: 3122 },
    ganymede: { kind: 'moon', parent: 'jupiter', name: '가니메데', mag: 4.6, diamKm: 5268 },
    callisto: { kind: 'moon', parent: 'jupiter', name: '칼리스토', mag: 5.7, diamKm: 4821 },
    titan:    { kind: 'moon', parent: 'saturn', name: '타이탄', mag: 8.4, diamKm: 5150 },
    enceladus:{ kind: 'moon', parent: 'saturn', name: '엔셀라두스', mag: 11.7, diamKm: 504 },
    mimas:    { kind: 'moon', parent: 'saturn', name: '미마스', mag: 12.9, diamKm: 396 },
    triton:   { kind: 'moon', parent: 'neptune', name: '트리톤', mag: 13.5, diamKm: 2707 },
    phobos:   { kind: 'moon', parent: 'mars', name: '포보스', mag: 11.3, diamKm: 22.5 },
    deimos:   { kind: 'moon', parent: 'mars', name: '데이모스', mag: 12.4, diamKm: 12.4 },
    'quaoar': { kind: 'orbit', name: '콰오아', H: 2.41, G: 0.15, diamKm: 1110, epoch: 2461399.5, a: 43.17534215, e: 0.0347782906, i: 7.991822835, om: 188.8811007, w: 162.1602991, ma: 294.5546896, n: 0.0034741646 },
    'sedna': { kind: 'orbit', name: '세드나', H: 1.5, G: 0.15, diamKm: 1000, epoch: 2461399.5, a: 537.2361278, e: 0.8582484689, i: 11.92484298, om: 144.5237227, w: 311.1808959, ma: 358.5816681, n: 7.9151e-05 },
    'gonggong': { kind: 'orbit', name: '공궁', H: 1.82, G: 0.15, diamKm: 1230, epoch: 2461399.5, a: 66.85746583, e: 0.5050962354, i: 30.92138439, om: 336.8372448, w: 206.6326233, ma: 111.9063216, n: 0.0018029314 },
    'orcus': { kind: 'orbit', name: '오르쿠스', H: 2.13, G: 0.15, diamKm: 910, epoch: 2461399.5, a: 39.40830244, e: 0.2196338738, i: 20.55848341, om: 268.431791, w: 73.40056728, ma: 190.0923752, n: 0.0039840289 },
    'pallas': { kind: 'orbit', name: '팔라스', H: 4.12, G: 0.11, diamKm: 513, epoch: 2461399.5, a: 2.769120364, e: 0.2307230806, i: 34.93496219, om: 172.8882063, w: 311.0089513, ma: 296.7677515, n: 0.2138904153 },
    'juno': { kind: 'orbit', name: '주노', H: 5.19, G: 0.32, diamKm: 246.6, epoch: 2461399.5, a: 2.670820029, e: 0.2556138995, i: 12.98754489, om: 169.8087198, w: 247.9059358, ma: 307.6474771, n: 0.2258068629 },
    'hygiea': { kind: 'orbit', name: '히기에이아', H: 5.65, G: 0.15, diamKm: 433, epoch: 2461399.5, a: 3.149650395, e: 0.1057098115, i: 3.823663085, om: 283.06935, w: 312.7218819, ma: 286.7421889, n: 0.1763236421 },
    'psyche': { kind: 'orbit', name: '프시케', H: 6.2, G: 0.2, diamKm: 226, epoch: 2461399.5, a: 2.925607665, e: 0.135810374, i: 3.1023772, om: 149.9550617, w: 230.0946027, ma: 118.819455, n: 0.1969608664 },
    'itokawa': { kind: 'orbit', name: '이토카와', H: 19.26, G: 0.15, diamKm: 0.33, epoch: 2461399.5, a: 1.324151624, e: 0.2800932978, i: 1.620925506, om: 69.07434188, w: 162.8285551, ma: 299.3931362, n: 0.646840937 },
    'ryugu': { kind: 'orbit', name: '류구', H: 19.55, G: 0.15, diamKm: 0.9, epoch: 2461399.5, a: 1.19091717, e: 0.1910312285, i: 5.866340287, om: 251.2882235, w: 211.613227, ma: 213.2560041, n: 0.7583710376 },
    'didymos': { kind: 'orbit', name: '디디모스', H: 18.11, G: 0.15, diamKm: 0.78, epoch: 2461399.5, a: 1.642686216, e: 0.3830778326, i: 3.413775839, om: 72.98449683, w: 319.5785064, ma: 354.0179102, n: 0.4681361234 },
    '2p': { kind: 'comet', name: '2P/엔케 혜성', M1: 16.0, K1: 4.5, diamKm: 4.8, epoch: 2461399.5, a: 2.217763478, e: 0.8473319629, i: 11.34782259, om: 334.0194949, w: 187.2889555, ma: 345.9064003, n: 0.2984222723 },
    '81p': { kind: 'comet', name: '81P/와일드 2', M1: 9.8, K1: 12.5, diamKm: 4.0, epoch: 2461399.5, a: 3.449774471, e: 0.538247833, i: 3.238988822, om: 136.1130163, w: 41.56352802, ma: 225.950056, n: 0.1538218456 },
    'miranda': { kind: 'moon', parent: 'uranus', name: '미란다', mag: 16.6, diamKm: 471.6 },
    'ariel': { kind: 'moon', parent: 'uranus', name: '아리엘', mag: 14.4, diamKm: 1157.8 },
    'umbriel': { kind: 'moon', parent: 'uranus', name: '움브리엘', mag: 14.9, diamKm: 1169.4 },
    'titania': { kind: 'moon', parent: 'uranus', name: '티타니아', mag: 13.9, diamKm: 1577.8 },
    'oberon': { kind: 'moon', parent: 'uranus', name: '오베론', mag: 14.1, diamKm: 1522.8 },
    'rhea': { kind: 'moon', parent: 'saturn', name: '레아', mag: 9.7, diamKm: 1527.0 },
    'iapetus': { kind: 'moon', parent: 'saturn', name: '이아페투스', mag: 10.2, diamKm: 1469.0 },
    'dione': { kind: 'moon', parent: 'saturn', name: '디오네', mag: 10.4, diamKm: 1123.0 },
    'tethys': { kind: 'moon', parent: 'saturn', name: '테티스', mag: 10.2, diamKm: 1062.0 },
    'charon': { kind: 'moon', parent: 'pluto', name: '카론', mag: 16.8, diamKm: 1214.0 },

    /* v3.263 — 도감 대량 확충과 함께 추가한 태양계 천체 52종 (Horizons 2026-12-25 요소 · SBDB 조회 · 위성 16) */
    'varuna': { kind: 'orbit', name: '바루나', epoch: 2461399.5, a: 43.20833413, e: 0.05089245622, i: 17.14443022, om: 97.22490458, w: 273.1990341, ma: 116.591245, n: 0.003470186291, H: 3.79, G: 0.15, diamKm: 900 },
    'ixion': { kind: 'orbit', name: '익시온', epoch: 2461399.5, a: 39.35332309, e: 0.2430318481, i: 19.65419739, om: 71.06757755, w: 300.5354881, ma: 295.7950775, n: 0.00399238079, H: 3.47, G: 0.15, diamKm: 620 },
    'salacia': { kind: 'orbit', name: '살라시아', epoch: 2461399.5, a: 42.00640886, e: 0.1057135111, i: 23.92740272, om: 280.2378758, w: 308.6357449, ma: 135.728674, n: 0.003620184805, H: 4.12, G: 0.15, diamKm: 846 },
    '2002ms4': { kind: 'orbit', name: '2002 MS4', epoch: 2461399.5, a: 41.59287067, e: 0.1476965967, i: 17.69630845, om: 216.0975213, w: 215.648233, ma: 230.8318157, n: 0.003674309456, H: 3.64, G: 0.15, diamKm: 934 },
    'varda': { kind: 'orbit', name: '바르다', epoch: 2461399.5, a: 45.57998141, e: 0.1416834563, i: 21.51180642, om: 184.0390027, w: 184.6155969, ma: 278.1257943, n: 0.003202896156, H: 3.46, G: 0.15, diamKm: 749 },
    'chaos': { kind: 'orbit', name: '카오스', epoch: 2461399.5, a: 46.06010602, e: 0.109819534, i: 12.02991819, om: 49.95934254, w: 57.39362607, ma: 350.9564399, n: 0.003152947025, H: 4.64, G: 0.15, diamKm: 600 },
    '2002aw197': { kind: 'orbit', name: '2002 AW197', epoch: 2461399.5, a: 47.42351067, e: 0.1296010862, i: 24.3413739, om: 297.3723319, w: 293.8478504, ma: 305.2621574, n: 0.003017960301, H: 3.44, G: 0.15, diamKm: 768 },
    '2003az84': { kind: 'orbit', name: '2003 AZ84', epoch: 2461399.5, a: 39.67421408, e: 0.1752652855, i: 13.55224631, om: 251.9288648, w: 13.82209844, ma: 245.0728926, n: 0.003944042401, H: 3.71, G: 0.15, diamKm: 772 },
    'ceto': { kind: 'orbit', name: '케토', epoch: 2461399.5, a: 101.2451715, e: 0.824685541, i: 22.28450935, om: 171.8716841, w: 319.7118418, ma: 13.20314789, n: 0.000967481331, H: 6.47, G: 0.15, diamKm: 281 },
    '2014uz224': { kind: 'orbit', name: 'DeeDee', epoch: 2461399.5, a: 109.5454627, e: 0.6493299074, i: 26.77604813, om: 131.2220581, w: 28.87219272, ma: 323.8159434, n: 0.0008596318198, H: 3.48, G: 0.15, diamKm: 635 },
    '2002tc302': { kind: 'orbit', name: '2002 TC302', epoch: 2461399.5, a: 55.69887785, e: 0.2985559011, i: 35.04386933, om: 23.86951007, w: 86.42788736, ma: 332.3670339, n: 0.002371015568, H: 3.91, G: 0.15, diamKm: 584 },
    'davida': { kind: 'orbit', name: '다비다', epoch: 2461399.5, a: 3.161237813, e: 0.1892802712, i: 15.94976723, om: 107.5516517, w: 336.4815269, ma: 105.3921394, n: 0.1753550678, H: 6.42, G: 0.16, diamKm: 270.327 },
    'interamnia': { kind: 'orbit', name: '인테람니아', epoch: 2461399.5, a: 3.057299893, e: 0.1549445156, i: 17.31470673, om: 280.168907, w: 94.00887393, ma: 257.8905165, n: 0.1843728684, H: 6.34, G: -0.02, diamKm: 306.313 },
    'europa52': { kind: 'orbit', name: '에우로파', epoch: 2461399.5, a: 3.095771619, e: 0.1130314851, i: 7.481864956, om: 128.5717795, w: 342.5484907, ma: 25.14153327, n: 0.1809467147, H: 6.65, G: 0.18, diamKm: 303.918 },
    'sylvia': { kind: 'orbit', name: '실비아', epoch: 2461399.5, a: 3.494311706, e: 0.09446862739, i: 10.81667663, om: 72.71127476, w: 268.4352479, ma: 152.6742901, n: 0.1508903998, H: 6.93, G: 0.15, diamKm: 253.051 },
    'eunomia': { kind: 'orbit', name: '유노미아', epoch: 2461399.5, a: 2.642089484, e: 0.1877091247, i: 11.76143024, om: 292.8803951, w: 98.43602561, ma: 205.3975709, n: 0.229500053, H: 5.42, G: 0.23, diamKm: 231.689 },
    'eros': { kind: 'orbit', name: '에로스', epoch: 2461399.5, a: 1.458290482, e: 0.2228412328, i: 10.82858464, om: 304.2678494, w: 178.9302581, ma: 173.8778125, n: 0.5596777113, H: 10.4, G: 0.46, diamKm: 16.84 },
    'gaspra': { kind: 'orbit', name: '가스프라', epoch: 2461399.5, a: 2.209353303, e: 0.1740027401, i: 4.104841752, om: 252.9504567, w: 129.9580368, ma: 172.7283704, n: 0.3001278645, H: 11.49, G: 0.15, diamKm: 12.2 },
    'ida': { kind: 'orbit', name: '이다', epoch: 2461399.5, a: 2.861474347, e: 0.04623334683, i: 1.129995398, om: 323.5326862, w: 112.3287414, ma: 91.04189315, n: 0.2036194635, H: 10.06, G: 0.15, diamKm: 32 },
    'mathilde': { kind: 'orbit', name: '마틸데', epoch: 2461399.5, a: 2.647235208, e: 0.2643624662, i: 6.740298747, om: 179.4904391, w: 157.5406474, ma: 319.1024665, n: 0.2288312213, H: 10.35, G: 0.15, diamKm: 52.8 },
    'lutetia': { kind: 'orbit', name: '루테티아', epoch: 2461399.5, a: 2.434568007, e: 0.1647728999, i: 3.064328529, om: 80.83760238, w: 249.8491247, ma: 350.4328646, n: 0.2594604744, H: 7.48, G: 0.11, diamKm: 98 },
    'apophis': { kind: 'orbit', name: '아포피스', epoch: 2461399.5, a: 0.922317307, e: 0.1911694709, i: 3.341116582, om: 203.8920005, w: 126.6824214, ma: 36.75303548, n: 1.11271396, H: 19.09, G: 0.15, diamKm: 0.34 },
    'ganymed': { kind: 'orbit', name: '가니메드', epoch: 2461399.5, a: 2.663379723, e: 0.5338532285, i: 26.70163225, om: 215.3567775, w: 132.5258564, ma: 188.1195469, n: 0.2267537303, H: 9.17, G: 0.3, diamKm: 37.675 },
    'toutatis': { kind: 'orbit', name: '투타티스', epoch: 2461399.5, a: 2.543143887, e: 0.624527584, i: 0.4480837105, om: 125.3610595, w: 277.8628511, ma: 173.8957364, n: 0.2430231663, H: 15.29, G: 0.1, diamKm: 5.4 },
    'phaethon': { kind: 'orbit', name: '파에톤', epoch: 2461399.5, a: 1.271391689, e: 0.8896688627, i: 22.31078954, om: 265.0927008, w: 322.3028159, ma: 78.29704963, n: 0.6875195018, H: 14.38, G: 0.15, diamKm: 6.25 },
    'florence': { kind: 'orbit', name: '플로렌스', epoch: 2461399.5, a: 1.769039296, e: 0.4232100816, i: 22.14260422, om: 336.0377368, w: 27.86740463, ma: 335.4365989, n: 0.4188879367, H: 14.08, G: 0.15, diamKm: 4.9 },
    'steins': { kind: 'orbit', name: '슈타인스', epoch: 2461399.5, a: 2.363349799, e: 0.146849089, i: 9.924351514, om: 55.29325265, w: 251.4104153, ma: 329.4207522, n: 0.2712764319, H: 13.13, G: 0.15, diamKm: 5.16 },
    'iris': { kind: 'orbit', name: '이리스', epoch: 2461399.5, a: 2.385564518, e: 0.2302875518, i: 5.518704381, om: 259.4820937, w: 145.3808084, ma: 168.5620267, n: 0.2674960195, H: 5.7, G: 0.15, diamKm: 199.83 },
    'hebe': { kind: 'orbit', name: '헤베', epoch: 2461399.5, a: 2.426854981, e: 0.2025313744, i: 14.73755255, om: 138.6103897, w: 239.8489752, ma: 96.47540462, n: 0.260698382, H: 5.62, G: 0.24, diamKm: 185.18 },
    'thisbe': { kind: 'orbit', name: '티스베', epoch: 2461399.5, a: 2.76613381, e: 0.1657424608, i: 5.226269325, om: 276.3171246, w: 36.97489266, ma: 286.9998368, n: 0.2142369103, H: 7.24, G: 0.14, diamKm: 232 },
    'neowise': { kind: 'comet', name: '네오와이즈 혜성', epoch: 2461399.5, a: 409.1301477, e: 0.9992879112, i: 128.9301753, om: 60.97259011, w: 37.20422272, ma: 0.281479025, n: 0.0001191000242, M1: 12.1, K1: 12.25, diamKm: 0 },
    'halebopp': { kind: 'comet', name: '헤일-밥 혜성', epoch: 2461399.5, a: 181.4545978, e: 0.9948828072, i: 89.72073647, om: 281.8357289, w: 130.7525625, ma: 4.380265674, n: 0.0004032293245, M1: 4.8, K1: 4, diamKm: 60 },
    /* v3.264 — 9P 는 SBDB 요소가 2016-05-01(JD 2457480.5)에 멈춰 10년 전파 오차가 14°였다.
       JPL Horizons 최신 레코드 90000192 의 2026-12-25(JD 2461399.5) 요소로 교체 → 대조 분리 0.10°. */
    '9p': { kind: 'comet', name: '템펠 1 혜성', epoch: 2461399.5, a: 3.3060499108, e: 0.464376368, i: 10.45950294, om: 66.68358606, w: 184.6571012, ma: 292.2692122, n: 0.1639607761, M1: 12.9, K1: 9, diamKm: 6 },
    '19p': { kind: 'comet', name: '보렐리 혜성', epoch: 2459286.5, a: 3.606961348, e: 0.6379051675, i: 29.3174226, om: 74.29810325, w: 351.8632568, ma: 313.1295528, n: 0.1438771549, M1: 9.9, K1: 14, diamKm: 4.8 },
    '103p': { kind: 'comet', name: '하틀리 2 혜성', epoch: 2457152.5, a: 3.475652486, e: 0.6935978583, i: 13.59946823, om: 219.742174, w: 181.3218453, ma: 251.7821726, n: 0.1521071235, M1: 16, K1: 4.5, diamKm: 1.6 },
    '46p': { kind: 'comet', name: '비르타넨 혜성', epoch: 2458465.5, a: 3.092661875, e: 0.6587550055, i: 11.74754876, om: 82.15763392, w: 356.3410719, ma: 0.01247351001, n: 0.1812197025, M1: 16.6, K1: 4.75, diamKm: 1.2 },
    'amalthea': { kind: 'moon', parent: 'jupiter', name: '아말테아', mag: 14.1, diamKm: 166.9 },
    'thebe': { kind: 'moon', parent: 'jupiter', name: '테베', mag: 16, diamKm: 116 },
    'janus': { kind: 'moon', parent: 'saturn', name: '야누스', mag: 14.4, diamKm: 178 },
    'epimetheus': { kind: 'moon', parent: 'saturn', name: '에피메테우스', mag: 15.6, diamKm: 116 },
    'phoebe': { kind: 'moon', parent: 'saturn', name: '피비', mag: 16.4, diamKm: 213 },
    'hyperion': { kind: 'moon', parent: 'saturn', name: '히페리온', mag: 14.1, diamKm: 270 },
    'pandora': { kind: 'moon', parent: 'saturn', name: '판도라', mag: 16.4, diamKm: 81.4 },
    'prometheus': { kind: 'moon', parent: 'saturn', name: '프로메테우스', mag: 15.8, diamKm: 86.2 },
    'proteus': { kind: 'moon', parent: 'neptune', name: '프로테우스', mag: 19.5, diamKm: 420 },
    'nereid': { kind: 'moon', parent: 'neptune', name: '네레이드', mag: 18.7, diamKm: 340 },
    'puck': { kind: 'moon', parent: 'uranus', name: '퍽', mag: 19.5, diamKm: 162 },
    'nix': { kind: 'moon', parent: 'pluto', name: '닉스', mag: 23.4, diamKm: 49.8 },
    'hydra': { kind: 'moon', parent: 'pluto', name: '히드라', mag: 23.3, diamKm: 50.9 },
    'kerberos': { kind: 'moon', parent: 'pluto', name: '케르베로스', mag: 26.1, diamKm: 19 },
    'styx': { kind: 'moon', parent: 'pluto', name: '스틱스', mag: 27, diamKm: 16 },
    'dimorphos': { kind: 'moon', parent: 'didymos', name: '디모르포스', mag: 22.5, diamKm: 0.151 },
  };

  function isMinor(key) { return Object.prototype.hasOwnProperty.call(MINOR_BODIES, key); }

  function minorPos(key, jd) {
    const b = MINOR_BODIES[key];
    if (!b) return null;
    if (b.kind === 'moon') {
      /* v3.262 — 카론처럼 모행성(명왕성)이 MINOR_BODIES 안에 있는 경우에도 따라갑니다. */
      const p = isMinor(b.parent) ? minorPos(b.parent, jd) : planetPos(b.parent, jd);
      return {
        key: key, name: b.name, raH: p.raH, decD: p.decD, mag: b.mag,
        rAU: p.rAU, distAU: p.distAU, elongD: p.elongD, phaseD: p.phaseD, illum: p.illum,
        diamArcsec: b.diamKm ? (b.diamKm / (p.distAU * AU_KM)) * 206264.8 : null
      };
    }
    const M = mod(b.ma + b.n * (jd - b.epoch), 360);
    let E;
    if (b.e < 0.8) {
      E = M + b.e * DEG * Math.sin(M * RAD) * (1 + b.e * Math.cos(M * RAD));
      for (let k = 0; k < 8; k++) {
        E = E - (E - b.e * DEG * Math.sin(E * RAD) - M) / (1 - b.e * Math.cos(E * RAD));
      }
    } else {
      /* v3.263 — e→1 장주기 혜성(네오와이즈 e=0.99929)은 뉴턴 초기값이 발산해 이분법 60회로 풉니다. */
      let lo = 0, hi = Math.PI * 2, mr = M * RAD;
      for (let k = 0; k < 60; k++) { const mid = (lo + hi) / 2; if (mid - b.e * Math.sin(mid) - mr > 0) hi = mid; else lo = mid; }
      E = ((lo + hi) / 2) / RAD;
    }
    const xv = b.a * (Math.cos(E * RAD) - b.e);
    const yv = b.a * Math.sqrt(1 - b.e * b.e) * Math.sin(E * RAD);
    const v = Math.atan2(yv, xv) * DEG;
    const r = Math.sqrt(xv * xv + yv * yv);
    const xh = r * (cosD(b.om) * cosD(v + b.w) - sinD(b.om) * sinD(v + b.w) * cosD(b.i));
    const yh = r * (sinD(b.om) * cosD(v + b.w) + cosD(b.om) * sinD(v + b.w) * cosD(b.i));
    const zh = r * (sinD(v + b.w) * sinD(b.i));
    const sun = sunPos(jd);
    const xs = sun.distAU * cosD(sun.lambdaD);
    const ys = sun.distAU * sinD(sun.lambdaD);
    const xg = xh + xs, yg = yh + ys, zg = zh;
    const eps = (23.4393 - 3.563e-7 * (jd - 2451543.5)) * RAD;
    const xe = xg, ye = yg * Math.cos(eps) - zg * Math.sin(eps), ze = yg * Math.sin(eps) + zg * Math.cos(eps);
    const ra = mod(Math.atan2(ye, xe) * DEG, 360);
    const dec = Math.atan2(ze, Math.sqrt(xe * xe + ye * ye)) * DEG;
    const delta = Math.sqrt(xg * xg + yg * yg + zg * zg);
    const dot = xg * xs + yg * ys;
    const elong = Math.acos(Math.max(-1, Math.min(1, dot / (delta * sun.distAU)))) * DEG;
    const cosPh = (r * r + delta * delta - sun.distAU * sun.distAU) / (2 * r * delta);
    const phase = Math.acos(Math.max(-1, Math.min(1, cosPh))) * DEG;
    let mag;
    if (b.kind === 'comet') {
      mag = b.M1 + 5 * Math.log10(delta) + b.K1 * Math.log10(r);
    } else {
      const G = (b.G == null ? 0.15 : b.G);
      const t = Math.tan(phase * RAD / 2);
      const p1 = Math.exp(-3.33 * Math.pow(t, 0.63));
      const p2 = Math.exp(-1.87 * Math.pow(t, 1.22));
      mag = b.H + 5 * Math.log10(r * delta) - 2.5 * Math.log10((1 - G) * p1 + G * p2);
    }
    return {
      key: key, name: b.name, raH: ra / 15, decD: dec,
      rAU: r, distAU: delta, elongD: elong, phaseD: phase,
      mag: Math.round(mag * 10) / 10,
      illum: (1 + Math.cos(phase * RAD)) / 2,
      diamArcsec: b.diamKm ? (b.diamKm / (delta * AU_KM)) * 206264.8 : null
    };
  }

  function allPlanets(jd) {
    return Object.keys(PLANET_ELEMENTS).map(function (k) { return planetPos(k, jd); });
  }

  /* --------------------------------------------------- 항성시 · 좌표 변환 */
  function gmstHours(jd) {
    const n = jd - J2000;
    return mod(18.697374558 + 24.06570982441908 * n, 24);
  }
  function lstHours(jd, lonDeg) {
    return mod(gmstHours(jd) + lonDeg / 15, 24);
  }

  function equatorialToHorizontal(raH, decD, latDeg, lonDeg, jd) {
    const H = mod(lstHours(jd, lonDeg) - raH, 24) * 15 * RAD;
    const dec = decD * RAD;
    const lat = latDeg * RAD;
    const sinAlt = Math.sin(dec) * Math.sin(lat) + Math.cos(dec) * Math.cos(lat) * Math.cos(H);
    const alt = Math.asin(Math.max(-1, Math.min(1, sinAlt))) * DEG;
    let az = Math.acos(Math.max(-1, Math.min(1,
      (Math.sin(dec) - Math.sin(alt * RAD) * Math.sin(lat)) / (Math.cos(alt * RAD) * Math.cos(lat))
    ))) * DEG;
    if (Math.sin(H) > 0) az = 360 - az;
    return { alt: alt, az: az };
  }

  /* ----------------------------------------------------------- 달 위상 */
  const SYNODIC = 29.530588853;
  function elongDeg(jd) { return mod(moonPos(jd).lambdaD - sunPos(jd).lambdaD, 360); }

  /* v3.167 — 월령(달 나이)은 「황경차 ÷ 360 × 평균 삭망월」로 세면 달의 각속도가 근지점·원지점에서
     달라져 최대 0.85일 어긋납니다(2026-12-19 9.25 ↔ 실제 10.09일 · 2026-12-15 5.42 ↔ 6.09일).
     직전 삭(황경차 0°) 시각을 실제로 찾아 그때부터 흐른 시간을 셉니다(달력·카드가 같은 값). */
  function ageSinceNewMoon(jd) {
    const approx = mod(moonPos(jd).lambdaD - sunPos(jd).lambdaD, 360) / 360 * SYNODIC;
    let a = jd - approx - 1.5, b = jd - approx + 1.5;   // a: 삭 이전(황경차 360° 근처) · b: 삭 이후
    if (!(elongDeg(a) > 180 && elongDeg(b) < 180)) return approx;   // 예상 밖이면 평균값으로
    for (let k = 0; k < 22; k++) {
      const m = (a + b) / 2;
      if (elongDeg(m) > 180) a = m; else b = m;
    }
    return jd - (a + b) / 2;
  }

  function moonPhase(jd) {
    const sun = sunPos(jd);
    const moon = moonPos(jd);
    // 황경차
    let phase = mod(moon.lambdaD - sun.lambdaD, 360) / 360; // 0=삭, 0.5=망
    const age = ageSinceNewMoon(jd);
    const illum = (1 - Math.cos(phase * 2 * Math.PI)) / 2;
    // 달-지구 거리에 따른 밝기 보정(간단)
    let name;
    if (age < 1.0 || age > 28.5) name = '삭 (신월)';
    else if (age < 6.4) name = '초승달';
    else if (age < 8.4) name = '상현달';
    else if (age < 13.8) name = '차오르는 달';
    else if (age < 15.8) name = '보름달 (망)';
    else if (age < 21.1) name = '기우는 달';
    else if (age < 23.1) name = '하현달';
    else name = '그믐달';
    return {
      phase: phase,          // 0~1 (0 삭, 0.25 상현, 0.5 망, 0.75 하현)
      age: age,              // 직전 삭에서 흐른 실제 일수 (v3.167)
      illum: illum,
      name: name,
      waxing: phase < 0.5,
      distanceKm: moon.distKm,
      raH: moon.raH,
      decD: moon.decD
    };
  }

  /* ------------------------------------------ 고도 교차점(일출·일몰 등) 탐색 */
  function altitudeOf(body, jd, lat, lon) {
    if (body === 'sun') { const s = sunPos(jd); return equatorialToHorizontal(s.raH, s.decD, lat, lon, jd).alt; }
    if (body === 'moon') { const m = moonPos(jd); return equatorialToHorizontal(m.raH, m.decD, lat, lon, jd).alt; }
    const p = isMinor(body) ? minorPos(body, jd) : planetPos(body, jd);
    return equatorialToHorizontal(p.raH, p.decD, lat, lon, jd).alt;
  }

  /**
   * nightWindow: 로컬 정오부터 24시간 표본화.
   * 반환: 각 임계 고도(h0)의 상승/하강 교차 시각
   */
  function scanDay(lat, lon, dateStr, coarse) {
    const start = jdFromDate(localNoon(dateStr));
    const stepMin = coarse ? 8 : 2;   // coarse: 30일 스캔용(빠름, 박명 ±4분 오차)
    const step = stepMin / 1440;
    const n = Math.ceil(1 / step);
    const samples = [];
    for (let k = 0; k <= n; k++) {
      const jd = start + k * step;
      samples.push({
        jd: jd,
        sun: altitudeOf('sun', jd, lat, lon),
        moon: altitudeOf('moon', jd, lat, lon)
      });
    }
    function crossings(key, h0) {
      const out = [];
      for (let k = 1; k < samples.length; k++) {
        const a = samples[k - 1][key] - h0;
        const b = samples[k][key] - h0;
        if (a === 0 || (a < 0 && b >= 0) || (a > 0 && b <= 0)) {
          const f = a / (a - b);
          out.push({ jd: samples[k - 1].jd + f * step, dir: b > a ? 'rise' : 'set' });
        }
      }
      return out;
    }
    const sunEvents = {
      rise: crossings('sun', -0.833)[0] || null,
      set: crossings('sun', -0.833)[0] || null
    };
    const sunCross = crossings('sun', -0.833);
    const riseC = sunCross.filter(function (c) { return c.dir === 'rise'; });
    const setC = sunCross.filter(function (c) { return c.dir === 'set'; });
    // 정오 이후 첫 하강 = 오늘 일몰, 다음 상승 = 내일 일출
    const sunset = setC.length ? setC[setC.length - 1] : null;
    const sunrise = riseC.length ? riseC[0] : null;

    function duskDawn(h0) {
      const c = crossings('sun', h0);
      const sets = c.filter(function (x) { return x.dir === 'set'; });
      const rises = c.filter(function (x) { return x.dir === 'rise'; });
      return { dusk: sets.length ? sets[sets.length - 1].jd : null, dawn: rises.length ? rises[0].jd : null };
    }
    const civil = duskDawn(-6);
    const nautical = duskDawn(-12);
    const astro = duskDawn(-18);
    // ---- 달 출몰: "오늘 밤" 기준으로 정리 ----
    // 해 질 때 달이 떠 있으면 직전 월출 + 이후 월몰, 아니면 이후 월출 + 그 뒤 월몰
    let moonRise = null, moonSet = null, moonUpAtSunset = false;
    if (sunset) {
      const base = sunset.jd;
      const stepM = 2 / 1440;
      const upAtBase = altitudeOf('moon', base, lat, lon) > 0;
      moonUpAtSunset = upAtBase;
      // 앞으로 최대 30시간
      let prev = altitudeOf('moon', base, lat, lon);
      let riseAfter = null, setAfter = null;
      for (let k = 1; k <= 900; k++) {
        const jd2 = base + k * stepM;
        const h = altitudeOf('moon', jd2, lat, lon);
        if (prev < 0 && h >= 0 && !riseAfter) riseAfter = jd2;
        if (prev >= 0 && h < 0 && !setAfter) setAfter = jd2;
        if (riseAfter && setAfter) break;
        prev = h;
      }
      // 뒤로 최대 20시간 (이미 떠 있을 때 직전 월출)
      let riseBefore = null;
      let prevBack = altitudeOf('moon', base, lat, lon);
      if (upAtBase) {
        for (let k = 1; k <= 600; k++) {
          const jd0 = base - k * stepM;
          const h0 = altitudeOf('moon', jd0, lat, lon);
          if (h0 < 0 && prevBack >= 0) { riseBefore = base - (k - 1) * stepM; break; }
          prevBack = h0;
        }
      }
      moonRise = upAtBase ? (riseBefore || riseAfter) : riseAfter;
      moonSet = setAfter;
    }

    // ---- 이 밤(일몰 → 일출)에 달이 한 번도 뜨지 않는 밤 / 밤새 떠 있는 밤 ----
    // 신월 무렵에는 일몰 뒤 첫 월출이 다음 날 일출 뒤라서, moonRise/moonSet 이
    // 「그날 밤」의 시각이 아니라 다음 날 낮의 시각이 됩니다. 화면이 그것을
    // 밤의 월출·월몰로 읽지 않도록 따로 표시합니다(v3.109).
    const sunRiseJd = sunrise ? sunrise.jd : null;
    const moonlessNight = !!sunset && !moonUpAtSunset && !!moonRise && !!sunRiseJd && moonRise > sunRiseJd;
    const moonUpAllNight = !!sunset && moonUpAtSunset && !!sunRiseJd && (!moonSet || moonSet > sunRiseJd);

    return {
      start: start,
      end: start + 1,
      sunset: sunset ? sunset.jd : null,
      sunrise: sunrise ? sunrise.jd : null,
      civil: civil, nautical: nautical, astro: astro,
      moonRise: moonRise,
      moonSet: moonSet,
      moonUpAtSunset: moonUpAtSunset,
      moonlessNight: moonlessNight,
      moonUpAllNight: moonUpAllNight,
      samples: samples
    };
  }

  /** 특정 적경/적위 천체의 밤 사이 최대 고도·남중·출몰 */
  function objectNight(raH, decD, lat, lon, dateStr) {
    const start = jdFromDate(localNoon(dateStr));
    const step = 4 / 1440;
    const n = Math.round(1.25 / step);   // 30시간: 아침 행성의 몰 시각까지 포함
    let maxAlt = -99, maxJd = start, minAlt = 99, minJd = start;
    let prev = null, riseJd = null, setJd = null;
    for (let k = 0; k <= n; k++) {
      const jd = start + k * step;
      const h = equatorialToHorizontal(raH, decD, lat, lon, jd).alt;
      if (h > maxAlt) { maxAlt = h; maxJd = jd; }
      if (h < minAlt) { minAlt = h; minJd = jd; }
      if (prev !== null) {
        if (prev < 0 && h >= 0 && riseJd === null) riseJd = jd;
        if (prev >= 0 && h < 0 && riseJd !== null && setJd === null) setJd = jd;
      }
      prev = h;
    }
    return {
      maxAlt: maxAlt, maxJd: maxJd, minAlt: minAlt,
      riseJd: riseJd, setJd: setJd,
      circumpolar: minAlt > 0,
      neverUp: maxAlt < 0
    };
  }

  /**
   * nightSpan: 한 밤(일몰 → 일출) 사이 고도가 minAlt 이상인 가장 긴 구간 (v3.119)
   *   body 가 있으면 그 천체(달·행성)의 그 시각 실제 위치로, 없으면 고정 적경/적위로 셉니다.
   *   - 5분 간격 표본이라 시각은 1분 단위로 반올림해도 어긋나지 않습니다.
   *   - 밤 전체가 조건을 채우면 covered 1, 한 번도 못 채우면 startJd=null.
   */
  function nightSpan(body, raH, decD, lat, lon, sunsetJd, sunriseJd, minAlt) {
    if (sunsetJd == null || sunriseJd == null || !(sunriseJd > sunsetJd)) return null;
    const step = 5 / 1440;
    const n = Math.max(1, Math.round((sunriseJd - sunsetJd) / step));
    let bestA = null, bestB = null;
    let curA = null;
    let peakAlt = -99, peakJd = sunsetJd;
    for (let k = 0; k <= n; k++) {
      const jd = sunsetJd + k * step;
      const alt = body
        ? altitudeOf(body, jd, lat, lon)
        : equatorialToHorizontal(raH, decD, lat, lon, jd).alt;
      if (alt > peakAlt) { peakAlt = alt; peakJd = jd; }
      if (alt >= minAlt) {
        if (curA == null) curA = jd;
      } else if (curA != null) {
        const b = sunsetJd + (k - 1) * step;
        if (bestA == null || (b - curA) > (bestB - bestA)) { bestA = curA; bestB = b; }
        curA = null;
      }
    }
    if (curA != null) {
      const b = sunsetJd + n * step;
      if (bestA == null || (b - curA) > (bestB - bestA)) { bestA = curA; bestB = b; }
    }
    return {
      startJd: bestA, endJd: bestB,
      peakAlt: peakAlt, peakJd: peakJd,
      covered: bestA == null ? 0 : (bestB - bestA) / (sunriseJd - sunsetJd)
    };
  }

  /**
   * moonUpHours(lat, lon, aJd, bJd) — [a, b] 사이 달이 지평선 위에 있던 시간(시간 단위)
   *   · 5분 표본으로 보고, 지평선을 가로지르는 칸은 두 표본 사이를 직선으로 메워 셉니다(±1분).
   *   · v3.135 — 관측 지수의 달 항목이 「22:00 한 시각의 달」이 아니라 **그 밤 전체의 달빛**을
   *     반영하도록 하는 근거 값입니다. 47% 달이라도 00:36에 떠서 밤 절반만 밝히면 절반만 셉니다.
   */
  function moonUpHours(lat, lon, aJd, bJd, stepMin) {
    if (aJd == null || bJd == null || !(bJd > aJd)) return 0;
    const step = (stepMin || 5) / 1440;
    const n = Math.max(1, Math.round((bJd - aJd) / step));
    let up = 0;
    let ha = altitudeOf('moon', aJd, lat, lon);
    for (let k = 0; k < n; k++) {
      const hb = altitudeOf('moon', aJd + (k + 1) * step, lat, lon);
      const ua = ha > 0, ub = hb > 0;
      if (ua && ub) up += step;
      else if (ua !== ub) {
        const f = (ha === hb) ? 0.5 : (0 - ha) / (hb - ha);   // 이 칸 안에서 지평선을 지나는 위치(0~1)
        up += step * (ua ? (1 - f) : f);
      }
      ha = hb;
    }
    return up * 24;
  }

  /* --------------------------------------------------- 관측 가능성 지수 */
  function observingScore(moonIllum, bortle, darkHours, cloud, rain, moonlessH) {
    // 달 영향(0~1), 광공해(0~1), 어두운 시간(0~1)
    // v3.135 — 달빛은 그 밤 어두운 시간 중 **달이 지평선 위에 있던 비율**만큼만 셉니다.
    //   (moonlessH 를 주지 않으면 예전처럼 밤새 달이 떠 있다고 봅니다 — 다른 호출부와 호환)
    let moonUpFrac = 1;
    if (moonlessH != null && darkHours > 0) {
      moonUpFrac = Math.max(0, Math.min(1, 1 - moonlessH / darkHours));
    }
    const effMoon = Math.max(0, Math.min(1, moonIllum)) * moonUpFrac;
    const moonFactor = 1 - Math.pow(effMoon, 1.3) * 0.72;
    const bortleFactor = 1 - (Math.max(1, bortle) - 1) / 9 * 0.85;
    const timeFactor = Math.min(1, darkHours / 6);
    const cloudFactor = cloud == null ? 1 : (1 - cloud / 100 * 0.8);
    // 비·눈: 한 시간 최고 강수량(mmMax)과 평균 강수확률로 감점합니다.
    let rainFactor = 1;
    if (rain) {
      const mm = Math.max(0, Number(rain.mmMax) || 0);
      const prob = Number(rain.prob) || 0;
      if (prob >= 30) rainFactor *= 1 - Math.min(0.6, (prob - 30) / 70 * 0.6); // 30%→1.0, 100%→0.4
      if (mm > 0) rainFactor *= 1 - Math.min(0.75, mm * 0.25);                 // 0.2mm→0.95, 3mm→0.25
      rainFactor = Math.max(0.06, rainFactor);
    }
    const score = Math.round(100 * moonFactor * (0.62 + 0.38 * bortleFactor) * (0.7 + 0.3 * timeFactor) * cloudFactor * rainFactor);
    return Math.max(0, Math.min(100, score));
  }

  /* ------------------------------------------------------------- 공개 API */
  return {
    RAD: RAD, DEG: DEG,
    jdFromDate: jdFromDate, dateFromJd: dateFromJd,
    localToDate: localToDate, localMidnight: localMidnight, localNoon: localNoon,
    fmtClock: fmtClock, fmtDateShort: fmtDateShort, fmtDateKorean: fmtDateKorean,
    sunPos: sunPos, moonPos: moonPos, planetPos: planetPos, allPlanets: allPlanets,
    minorPos: minorPos, isMinor: isMinor, MINOR_BODIES: MINOR_BODIES,
    PLANET_KR: PLANET_KR,
    gmstHours: gmstHours, lstHours: lstHours,
    equatorialToHorizontal: equatorialToHorizontal,
    moonPhase: moonPhase,
    altitudeOf: altitudeOf, scanDay: scanDay, objectNight: objectNight, nightSpan: nightSpan,
    moonUpHours: moonUpHours,
    observingScore: observingScore,
    mod: mod
  };
})();
