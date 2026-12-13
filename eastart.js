/* =========================================================================
   eastart.js — 🌏 동양(천상열차분야지도) 성좌 그림 (v3.151)

   · 그림 파일은 assets/data/eastart/{id}.png + index.json — tools/gen_eastart.py 가
     data-eastern.js 의 **실제 별 좌표**로 만듭니다.
       - 사신수(청룡·백호·주작·현무) · 견우 · 직녀 : 금빛 선화 일러스트
       - 28수 · 삼원 · 큰 성좌 : 「별 + 금선 + 한자 인장」 성도 판
   · index 아이템은 conart.js 와 **같은 모양**입니다 — w·h·a(기준점 3개 [px,py,적경,적위]).
     그래서 투영은 ConArt.affine / ConArt.pixelSky 를 그대로 씁니다(구면 접평면 3점 정합).
   · 켜고 끄는 스위치는 서양 별자리 그림과 **같은 하나**(ConArt.on · localStorage bw.live.conArt).
     동양 모드일 때는 이 그림이, 서양 모드일 때는 conart.js 그림이 나옵니다.
   · 나머지 성좌(그림 파일이 없는 267개)는 이 파일이 정한 문양(sparkle·ring·lotus·cloud·wave·medallion)을
     앱이 캔버스에 은은하게 그립니다 → 312성좌 전부 그림이 보입니다.
   ========================================================================= */
window.EastArt = (function () {
  'use strict';
  var BASE = 'assets/data/eastart/';
  var S = { index: null, loading: null, imgs: {}, tinted: {}, onReady: null, byId: null };

  function load() {
    if (S.index) return Promise.resolve(S.index);
    if (S.loading) return S.loading;
    S.loading = fetch(BASE + 'index.json').then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (d) {
      S.index = d && d.items ? d : { items: {} };
      return S.index;
    }).catch(function () {
      S.index = { items: {} };
      S.loading = null;
      return S.index;
    });
    return S.loading;
  }

  function item(id) { return (S.index && S.index.items && S.index.items[id]) || null; }

  function img(id) {
    var it = item(id);
    if (!it) return null;
    var cur = S.imgs[id];
    if (cur === 'error') return null;
    if (cur && cur.complete && cur.naturalWidth) return cur;
    if (!cur) {
      cur = new Image();
      cur.decoding = 'async';
      cur.onload = function () { if (S.onReady) S.onReady(); };
      cur.onerror = function () {
        /* 첫 요청이 다른 자산(별 타일)과 겹쳐 실패하면 한 번만 다시 받습니다. */
        if (!cur.__retry) { cur.__retry = 1; setTimeout(function () { try { cur.src = BASE + id + '.png?r=1'; } catch (e) { } }, 700); return; }
        S.imgs[id] = 'error';
      };
      cur.src = BASE + id + '.png';
      S.imgs[id] = cur;
    }
    return null;
  }

  /* 색을 입힌 사본 — 레드라이트에서는 따뜻한 붉은색으로. 한 번만 만듭니다. */
  function tinted(id, image, color) {
    var key = id + '|' + color;
    if (S.tinted[key]) return S.tinted[key];
    try {
      var cv = document.createElement('canvas');
      cv.width = image.naturalWidth; cv.height = image.naturalHeight;
      var c2 = cv.getContext('2d');
      c2.drawImage(image, 0, 0);
      c2.globalCompositeOperation = 'source-in';
      c2.fillStyle = color;
      c2.fillRect(0, 0, cv.width, cv.height);
      S.tinted[key] = cv;
      return cv;
    } catch (e) { return image; }
  }

  /* ---------------------------------------------------------- 투영 */
  /* 그림 픽셀 → 하늘 {ra, dec}.
     v3.157 — 사신수는 index 의 proj:'eq'(회전 등거리 투영)를 씁니다. 중심 C·축 A·
     픽셀당 도(kx·ky)·기준 픽셀(cx·cy)만 있으면 90°가 넘는 그림도 가장자리까지 정확합니다.
     (접평면 3점 정합은 90° 사신수에서 모서리가 30px 넘게 어긋납니다 — 실측.)
     성도 판·견우·직녀·삼원은 지금처럼 conart.js 의 3점 정합을 그대로 풉니다. */
  function vOf(ra, dec) {
    var r = ra * Math.PI / 180, d = dec * Math.PI / 180;
    return [Math.cos(d) * Math.cos(r), Math.cos(d) * Math.sin(r), Math.sin(d)];
  }
  function eqFrame(it) {
    if (it._eqf) return it._eqf;
    var C = vOf(it.c[0], it.c[1]), A = vOf(it.ax[0], it.ax[1]);
    var d = A[0] * C[0] + A[1] * C[1] + A[2] * C[2];      // A 를 C 에 수직으로
    A = [A[0] - d * C[0], A[1] - d * C[1], A[2] - d * C[2]];
    var n = Math.sqrt(A[0] * A[0] + A[1] * A[1] + A[2] * A[2]) || 1;
    A = [A[0] / n, A[1] / n, A[2] / n];
    var B = [C[1] * A[2] - C[2] * A[1], C[2] * A[0] - C[0] * A[2], C[0] * A[1] - C[1] * A[0]];
    it._eqf = { C: C, A: A, B: B };
    return it._eqf;
  }
  function skyAt(it, px, py) {
    if (it && it.proj === 'eq' && it.c && it.ax) {
      var f = eqFrame(it);
      var lon = (px - it.cx) * it.kx * Math.PI / 180;
      var lat = -(py - it.cy) * it.ky * Math.PI / 180;
      var cl = Math.cos(lat), sl = Math.sin(lat), co = Math.cos(lon), so = Math.sin(lon);
      var x = f.C[0] * cl * co + f.A[0] * cl * so + f.B[0] * sl;
      var y = f.C[1] * cl * co + f.A[1] * cl * so + f.B[1] * sl;
      var z = f.C[2] * cl * co + f.A[2] * cl * so + f.B[2] * sl;
      var nn = Math.sqrt(x * x + y * y + z * z) || 1;
      return { ra: (Math.atan2(y / nn, x / nn) * 180 / Math.PI + 360) % 360,
               dec: Math.asin(Math.max(-1, Math.min(1, z / nn))) * 180 / Math.PI };
    }
    if (!window.ConArt) return null;
    var aff = ConArt.affine(it);
    if (!aff) return null;
    return ConArt.pixelSky(it, aff, px, py);
  }

  /* 하늘(적경·적위) → 그림 픽셀 {x, y}. 없으면 null.
     v3.157 — 화면 가운데가 그림 사각형에서 얼마나 떨어졌는지(도)를 재는 데 씁니다.
     화면 투영이 아니라 **그림 좌표**에서 재기 때문에, 그림이 카메라 뒤로 넘어가도 값이 나옵니다. */
  function pixelOf(it, raDeg, decDeg) {
    var v = vOf(raDeg, decDeg);
    if (it && it.proj === 'eq' && it.c && it.ax) {
      var f = eqFrame(it);
      var lon = Math.atan2(v[0] * f.A[0] + v[1] * f.A[1] + v[2] * f.A[2],
                           v[0] * f.C[0] + v[1] * f.C[1] + v[2] * f.C[2]) * 180 / Math.PI;
      var lat = Math.asin(Math.max(-1, Math.min(1, v[0] * f.B[0] + v[1] * f.B[1] + v[2] * f.B[2]))) * 180 / Math.PI;
      return { x: it.cx + lon / it.kx, y: it.cy - lat / it.ky };
    }
    if (!window.ConArt) return null;
    var aff = ConArt.affine(it);
    if (!aff) return null;
    var d = v[0] * aff.C[0] + v[1] * aff.C[1] + v[2] * aff.C[2];
    if (d <= 1e-6) return null;
    var X = (v[0] * aff.E[0] + v[1] * aff.E[1] + v[2] * aff.E[2]) / d;
    var Y = (v[0] * aff.N[0] + v[1] * aff.N[1] + v[2] * aff.N[2]) / d;
    /* aff: X = x[0] + x[1]·(px−px0) + x[2]·(py−py0) → 역으로 풀기 */
    var a1 = aff.x[1], a2 = aff.x[2], b1 = aff.y[1], b2 = aff.y[2];
    var det = a1 * b2 - a2 * b1;
    if (Math.abs(det) < 1e-12) return null;
    var dx = X - aff.x[0], dy = Y - aff.y[0];
    return { x: aff.px0 + (dx * b2 - dy * a2) / det, y: aff.py0 + (dy * a1 - dx * b1) / det };
  }

  /* 그림 사각형까지의 거리(도) — 그림 안이면 0. 사신수 페이드를 이 값으로 정합니다. */
  function awayDeg(it, raDeg, decDeg) {
    var q = pixelOf(it, raDeg, decDeg);
    if (!q) return 1e6;
    var w = it.w || 1, h = it.h || 1;
    var kx = it.kx, ky = it.ky;
    if (it.proj !== 'eq' || !kx || !ky) {      // 3점 정합 그림 — 폭의 양 끝으로 픽셀당 각을 어림
      var p0 = skyAt(it, 0, h / 2), p1 = skyAt(it, w, h / 2);
      if (!p0 || !p1) return 1e6;
      var dl = Math.abs(((p1.ra - p0.ra + 540) % 360) - 180) * Math.cos(p0.dec * Math.PI / 180);
      kx = ky = dl / Math.max(1, w);
    }
    var dx = q.x < 0 ? -q.x : (q.x > w ? q.x - w : 0);
    var dy = q.y < 0 ? -q.y : (q.y > h ? q.y - h : 0);
    return Math.sqrt((dx * kx) * (dx * kx) + (dy * ky) * (dy * ky));
  }

  /* ---------------------------------------------------------- 문양 */
  /* 그림 파일이 없는 성좌의 은은한 전통 문양 — id 해시로 늘 같은 것이 나옵니다. */
  var MOTIFS = ['sparkle', 'ring', 'lotus', 'cloud', 'wave', 'medallion'];
  function motifOf(id) {
    var h = 0, s = String(id || '');
    for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 100003;
    /* 삼원은 성곽 고리로 고정 — 나머지는 해시로 골고루 */
    if (s === 'jami' || s === 'taemi' || s === 'cheonsi') return 'ring';
    return MOTIFS[h % MOTIFS.length];
  }

  var SPR = {};
  /* 그림 파일이 없는 성좌의 문양 — 모두 「한 가지 색 금선」으로 그린 전통 문양입니다.
     sparkle(별표) · ring(성곽 고리) · lotus(연화) · cloud(운문) · wave(물결문) · medallion(표장) */
  function sprite(motif, color) {
    var key = motif + '|' + color;
    if (SPR[key]) return SPR[key];
    /* v3.157 — 확대하면 문양을 화면 짧은 변의 55%까지 키우므로 그림도 그만큼 커집니다.
       128px 로 그리면 크게 쓸 때 뭉게져서 192px 로 그립니다(한 번만 그려 캐시). */
    var N = 192, cv = document.createElement('canvas');
    cv.width = N; cv.height = N;
    var c = cv.getContext('2d');
    c.strokeStyle = color; c.fillStyle = color;
    c.lineJoin = 'round'; c.lineCap = 'round';
    c.translate(N / 2, N / 2);
    c.scale(N / 128, N / 128);      // 좌표·선 두께는 128 기준 그대로, 해상도만 올림
    var R = 128 * 0.40;
    function circle(r, a, w) {
      c.globalAlpha = a; c.lineWidth = w;
      c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.stroke();
    }
    function rect(r, a, w) {
      c.globalAlpha = a; c.lineWidth = w;
      c.beginPath(); c.rect(-r, -r, r * 2, r * 2); c.stroke();
    }
    function spiral(cx, cy, rad, turns, a, w) {
      c.globalAlpha = a; c.lineWidth = w;
      c.beginPath();
      var n = 34;
      for (var i = 0; i <= n; i++) {
        var t = i / n, ang = turns * Math.PI * 2 * t, rr = rad * (1 - 0.78 * t);
        var x = cx + Math.cos(ang) * rr, y = cy + Math.sin(ang) * rr;
        if (i === 0) c.moveTo(x, y); else c.lineTo(x, y);
      }
      c.stroke();
    }

    if (motif === 'sparkle') {
      /* 별표 — 천상열차분야지도식 여덟 갈래 별 + 얇은 고리 (별 하나짜리 성좌의 표장) */
      circle(R, 0.30, 1);
      c.globalAlpha = 0.95; c.lineWidth = 1.9;
      for (var q2 = 0; q2 < 4; q2++) {
        var aq2 = Math.PI / 4 * q2;
        c.beginPath();
        c.moveTo(-Math.cos(aq2) * R * 0.72, -Math.sin(aq2) * R * 0.72);
        c.lineTo(Math.cos(aq2) * R * 0.72, Math.sin(aq2) * R * 0.72);
        c.stroke();
      }
      c.globalAlpha = 0.6; c.lineWidth = 1.2;
      for (var q3 = 0; q3 < 4; q3++) {
        var aq3 = Math.PI / 4 * q3 + Math.PI / 8;
        c.beginPath();
        c.moveTo(-Math.cos(aq3) * R * 0.40, -Math.sin(aq3) * R * 0.40);
        c.lineTo(Math.cos(aq3) * R * 0.40, Math.sin(aq3) * R * 0.40);
        c.stroke();
      }
      c.globalAlpha = 0.9; c.beginPath(); c.arc(0, 0, R * 0.12, 0, Math.PI * 2); c.fill();
    } else if (motif === 'ring') {
      /* 성곽 고리 — 두 겹 원 + 열두 눈금 (삼원) */
      circle(R, 0.88, 1.9); circle(R * 0.86, 0.4, 1);
      c.globalAlpha = 0.72; c.lineWidth = 1.3;
      for (var t = 0; t < 12; t++) {
        var at = Math.PI * 2 / 12 * t;
        c.beginPath();
        c.moveTo(Math.cos(at) * R * 0.88, Math.sin(at) * R * 0.88);
        c.lineTo(Math.cos(at) * R * 1.04, Math.sin(at) * R * 1.04);
        c.stroke();
      }
    } else if (motif === 'lotus') {
      /* 연화 — 여덟 잎 + 가운데 점 */
      c.globalAlpha = 0.8; c.lineWidth = 1.3;
      for (var i2 = 0; i2 < 8; i2++) {
        var a2 = Math.PI * 2 / 8 * i2 - Math.PI / 2;
        c.save(); c.rotate(a2);
        c.beginPath(); c.ellipse(0, -R * 0.56, R * 0.17, R * 0.40, 0, 0, Math.PI * 2); c.stroke();
        c.restore();
      }
      c.globalAlpha = 0.5; c.beginPath(); c.arc(0, 0, R * 0.12, 0, Math.PI * 2); c.fill();
    } else if (motif === 'cloud') {
      /* 운문 — 나선 세 개를 나란히, 아래에 물결 한 줄 */
      spiral(-R * 0.50, -R * 0.06, R * 0.34, 1.35, 0.85, 1.5);
      spiral(R * 0.50, -R * 0.06, R * 0.34, 1.35, 0.85, 1.5);
      spiral(0, -R * 0.42, R * 0.30, 1.2, 0.7, 1.3);
      c.globalAlpha = 0.5; c.lineWidth = 1.2;
      c.beginPath();
      for (var w = 0; w <= 20; w++) {
        var xx = -R + (2 * R) * (w / 20), yy = R * 0.62 + Math.sin(w / 20 * Math.PI * 2) * R * 0.10;
        if (w === 0) c.moveTo(xx, yy); else c.lineTo(xx, yy);
      }
      c.stroke();
    } else if (motif === 'wave') {
      /* 물결문 — 세 줄 물결 */
      for (var wv = -1; wv <= 1; wv++) {
        c.globalAlpha = wv === 0 ? 0.85 : 0.45; c.lineWidth = wv === 0 ? 1.5 : 1.1;
        c.beginPath();
        for (var wi = 0; wi <= 26; wi++) {
          var wx = -R + (2 * R) * (wi / 26);
          var wy = wv * R * 0.42 + Math.sin(wi / 26 * Math.PI * 2) * R * 0.16;
          if (wi === 0) c.moveTo(wx, wy); else c.lineTo(wx, wy);
        }
        c.stroke();
      }
    } else {
      /* 표장(성좌 문장) — 고리 + 네 잎 + 가운데 점 */
      circle(R, 0.85, 1.7); circle(R * 0.82, 0.35, 1);
      c.globalAlpha = 0.7; c.lineWidth = 1.2;
      for (var md = 0; md < 4; md++) {
        var am = Math.PI / 2 * md;
        c.save(); c.rotate(am);
        c.beginPath(); c.ellipse(0, -R * 0.52, R * 0.15, R * 0.30, 0, 0, Math.PI * 2); c.stroke();
        c.restore();
      }
      c.globalAlpha = 0.55; c.beginPath(); c.arc(0, 0, R * 0.10, 0, Math.PI * 2); c.fill();
    }
    SPR[key] = cv;
    return cv;
  }

  return {
    load: load,
    ready: function () { return !!S.index; },
    item: item,
    ids: function () { return S.index ? Object.keys(S.index.items) : []; },
    image: img,
    skyAt: skyAt,
    pixelOf: pixelOf,
    awayDeg: awayDeg,
    tinted: tinted,
    motifOf: motifOf,
    MOTIFS: MOTIFS,
    sprite: sprite,
    /* 검증용 — 312성좌가 모두 (판 그림) 또는 (문양)으로 덮이는지 셉니다. */
    coverage: function () {
      var E = window.SKY_EASTERN || {};
      var cons = E.cons || [];
      var png = 0, motif = 0;
      for (var i = 0; i < cons.length; i++) {
        if (item(cons[i].i)) png++; else motif++;
      }
      return { total: cons.length, png: png, motif: motif, index: S.index ? Object.keys(S.index.items).length : 0 };
    }
  };
})();
