/* =========================================================================
   splash.js — PARALLAX 도입화면 (v3.157 · 2026-12-14 다시 그림)

   남현님 「인트로 화면도 좀 깔끔하고 멋지게 고쳐봐」로 다시 그렸습니다.
   · 깊이 있는 밤하늘 — 별을 3개 층(먼·중간·가까운)으로 나눠 아주 느리게 서로 다르게
     흔들립니다(연주시차의 결). 은하수는 보이는 띠가 아니라 **여러 겹의 옅은 빛무리**로
     이어 붙여 경계가 보이지 않게 했습니다.
   · 별자리 선은 얇게, 같은 모양을 **살짝 어긋난 두 겹**으로 그립니다 — 지구가 움직이며
     별이 배경에 대해 조금씩 옮겨 보이는 모습(PARALLAX = 연주시차)을 그대로 옮긴 그림입니다.
   · 글자는 위에서 떠오르며 흐림이 걷히고, 아래에 가는 금빛 선이 자랍니다.
   · 약 2.8초 뒤 스스로 사라지고(페이드아웃), 화면을 누르면 바로 건너뜁니다.
     처음 온 사람에게는 한 장짜리 환영 안내를 한 번만 보여 줍니다.
   · prefers-reduced-motion 이면 애니메이션 없이 한 장만 그립니다.
   외부 라이브러리 없이 canvas 2D 로만 그립니다.
   ========================================================================= */
(function () {
  'use strict';

  var el = document.getElementById('bwSplash');
  if (!el) return;

  var canvas = document.getElementById('bwSplashCanvas');
  var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;

  var reduced = false;
  try {
    reduced = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  } catch (e) { reduced = false; }

  var KEY_WELCOME = 'bw.welcome.seen';
  function lsGet(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { window.localStorage.setItem(k, v); } catch (e) { } }

  /* ------------------------------------------------------------ 밤하늘 그림 */
  var W = 0, H = 0, dpr = 1, raf = 0, t0 = 0, leaving = false;

  /* 별 세 층 — depth 가 클수록 가까이 있어 조금 더 크게 흔들립니다 */
  var LAYERS = [
    { n: 118, r: [0.28, 0.72], a: [0.16, 0.42], d: 0.7 },
    { n: 62, r: [0.55, 1.05], a: [0.30, 0.66], d: 1.8 },
    { n: 16, r: [1.05, 1.85], a: [0.62, 0.95], d: 3.4 }
  ];
  var stars = [];

  /* 별자리 — 하나의 별자리 모양(은하수 아래를 가로지르는 곡선)과 그 「시차」 사본 */
  var NODES = [
    [0.115, 0.760], [0.205, 0.716], [0.300, 0.742], [0.398, 0.700],
    [0.492, 0.730], [0.588, 0.694], [0.682, 0.726], [0.776, 0.688], [0.872, 0.722]
  ];
  var LINKS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [3, 7]];
  var GHOST_DX = 0.013, GHOST_DY = -0.009;   // 시차 사본이 어긋난 정도(화면 비율)

  function seedStars() {
    stars = [];
    var s = 20261214;
    function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var L = 0; L < LAYERS.length; L++) {
      var cfg = LAYERS[L];
      for (var i = 0; i < cfg.n; i++) {
        stars.push({
          x: rnd(), y: rnd(),
          r: cfg.r[0] + rnd() * (cfg.r[1] - cfg.r[0]),
          a: cfg.a[0] + rnd() * (cfg.a[1] - cfg.a[0]),
          ph: rnd() * Math.PI * 2,
          sp: 0.5 + rnd() * 1.1,
          d: cfg.d * (0.7 + rnd() * 0.6),
          big: L === 2 && rnd() > 0.55,
          warm: rnd() > 0.72
        });
      }
    }
  }

  function resize() {
    if (!canvas || !ctx) return;
    var r = canvas.getBoundingClientRect();
    W = Math.max(280, Math.round(r.width || window.innerWidth));
    H = Math.max(320, Math.round(r.height || window.innerHeight));
    dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  /* 옅은 빛무리 한 덩이 — 은하수·성운을 경계 없이 잇는 데 씁니다 */
  function bloom(c, x, y, rx, ry, col, alpha) {
    var g = c.createRadialGradient(0, 0, 0, 0, 0, 1);
    g.addColorStop(0, 'rgba(' + col + ',' + alpha.toFixed(3) + ')');
    g.addColorStop(0.45, 'rgba(' + col + ',' + (alpha * 0.45).toFixed(3) + ')');
    g.addColorStop(1, 'rgba(' + col + ',0)');
    c.save();
    c.translate(x, y);
    c.scale(rx, ry);
    c.fillStyle = g;
    c.beginPath();
    c.arc(0, 0, 1, 0, Math.PI * 2);
    c.fill();
    c.restore();
  }

  function draw(ts) {
    if (!ctx) return;
    if (!t0) t0 = ts;
    var t = (ts - t0) / 1000;

    ctx.clearRect(0, 0, W, H);

    /* ① 하늘 바탕 — 위는 짙은 남색, 아래로 갈수록 어둡게 */
    var bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#0b1226');
    bg.addColorStop(0.46, '#0a1020');
    bg.addColorStop(1, '#05070e');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    /* ② 은하수 — 곡선을 따라 놓은 여섯 덩이 빛무리 (경계가 보이지 않게) */
    var drift = reduced ? 0 : Math.sin(t * 0.09) * 2.2;
    var band = [
      [-0.06, 0.96, '92,124,206', 0.13], [0.16, 0.80, '104,138,214', 0.12],
      [0.36, 0.62, '126,158,226', 0.115], [0.56, 0.46, '140,170,232', 0.11],
      [0.76, 0.30, '128,186,214', 0.10], [1.02, 0.16, '96,196,186', 0.085]
    ];
    for (var b = 0; b < band.length; b++) {
      bloom(ctx, band[b][0] * W + drift, band[b][1] * H - drift * 0.6,
            W * 0.62, H * 0.30, band[b][2], band[b][3]);
    }
    /* 은하수 곁의 아주 옅은 성운 두 점 — 색이 살짝 다릅니다 */
    bloom(ctx, W * 0.30, H * 0.34 + drift, W * 0.34, H * 0.16, '196,158,255', 0.055);
    bloom(ctx, W * 0.72, H * 0.62 - drift, W * 0.30, H * 0.15, '255,206,150', 0.045);

    /* ③ 별 — 층마다 다르게 아주 느리게 흔들립니다(연주시차의 결) */
    for (var i = 0; i < stars.length; i++) {
      var st = stars[i];
      var tw = reduced ? 1 : (0.78 + 0.22 * Math.sin(st.ph + t * st.sp));
      var px = W * (st.x + (reduced ? 0 : Math.sin(t * 0.16 + st.ph) * 0.0021 * st.d));
      var py = H * (st.y + (reduced ? 0 : Math.cos(t * 0.13 + st.ph * 1.3) * 0.0016 * st.d));
      var a = st.a * tw;
      var col = st.warm ? '255,238,208' : '232,240,255';
      ctx.beginPath();
      ctx.fillStyle = 'rgba(' + col + ',' + a.toFixed(3) + ')';
      ctx.arc(px, py, st.r, 0, Math.PI * 2);
      ctx.fill();
      if (st.big) {
        var gg = ctx.createRadialGradient(px, py, 0, px, py, st.r * 9);
        gg.addColorStop(0, 'rgba(' + col + ',' + (0.20 * tw).toFixed(3) + ')');
        gg.addColorStop(0.4, 'rgba(' + col + ',' + (0.07 * tw).toFixed(3) + ')');
        gg.addColorStop(1, 'rgba(' + col + ',0)');
        ctx.fillStyle = gg;
        ctx.beginPath(); ctx.arc(px, py, st.r * 9, 0, Math.PI * 2); ctx.fill();
        /* 밝은 별의 네 갈래 빛 — 아주 짧고 얇게 */
        ctx.strokeStyle = 'rgba(' + col + ',' + (0.30 * tw).toFixed(3) + ')';
        ctx.lineWidth = 0.7;
        var L = st.r * 7.5;
        ctx.beginPath();
        ctx.moveTo(px - L, py); ctx.lineTo(px + L, py);
        ctx.moveTo(px, py - L); ctx.lineTo(px, py + L);
        ctx.stroke();
      }
    }

    /* ④ 별자리 — 같은 모양 두 겹(시차) + 왼쪽에서 오른쪽으로 그려지는 선 */
    var prog = reduced ? 1 : Math.min(1, Math.max(0, (t - 0.25) / 1.25));
    prog = prog < 0.5 ? 2 * prog * prog : 1 - Math.pow(-2 * prog + 2, 2) / 2;   // easeInOutQuad
    var shown = prog * LINKS.length;
    var baseY = H * 0.760;
    /* 넓은 화면에서도 별자리가 화면 끝까지 늘어나지 않게 폭을 960px 로 제한합니다 */
    var cw = Math.min(W, 960), cx0 = (W - cw) / 2;

    function nodePos(k, ghost) {
      var nd = NODES[k];
      return [cx0 + nd[0] * cw + (ghost ? cw * GHOST_DX : 0),
              baseY + (nd[1] - 0.72) * H + (ghost ? H * GHOST_DY : 0)];
    }

    /* 시차 사본 — 먼저, 아주 옅게, 조금 늦게 */
    if (prog > 0.05) {
      var gp = Math.min(1, (prog - 0.05) / 0.95);
      ctx.lineWidth = 0.8;
      for (var k2 = 0; k2 < LINKS.length; k2++) {
        var seg2 = Math.min(1, Math.max(0, gp * LINKS.length - k2));
        if (seg2 <= 0) break;
        var a2 = nodePos(LINKS[k2][0], true), b2 = nodePos(LINKS[k2][1], true);
        ctx.strokeStyle = 'rgba(150,178,232,0.10)';
        ctx.beginPath();
        ctx.moveTo(a2[0], a2[1]);
        ctx.lineTo(a2[0] + (b2[0] - a2[0]) * seg2, a2[1] + (b2[1] - a2[1]) * seg2);
        ctx.stroke();
      }
    }
    /* 본선 — 가는 청백색 실선 */
    ctx.lineWidth = 0.95;
    ctx.strokeStyle = 'rgba(186,212,255,0.42)';
    for (var k = 0; k < LINKS.length; k++) {
      var seg = Math.min(1, Math.max(0, shown - k));
      if (seg <= 0) break;
      var p1 = nodePos(LINKS[k][0]), p2 = nodePos(LINKS[k][1]);
      ctx.beginPath();
      ctx.moveTo(p1[0], p1[1]);
      ctx.lineTo(p1[0] + (p2[0] - p1[0]) * seg, p1[1] + (p2[1] - p1[1]) * seg);
      ctx.stroke();
    }
    /* 별 — 차례로 켜지며 작은 빛무리를 남깁니다 */
    for (var n = 0; n < NODES.length; n++) {
      var appear = Math.min(1, Math.max(0, prog * (NODES.length + 1) - n));
      if (appear <= 0) continue;
      var nd2 = nodePos(n);
      var gr = ctx.createRadialGradient(nd2[0], nd2[1], 0, nd2[0], nd2[1], 11);
      gr.addColorStop(0, 'rgba(255,240,200,' + (0.40 * appear).toFixed(3) + ')');
      gr.addColorStop(0.5, 'rgba(255,226,170,' + (0.10 * appear).toFixed(3) + ')');
      gr.addColorStop(1, 'rgba(255,220,150,0)');
      ctx.fillStyle = gr;
      ctx.beginPath(); ctx.arc(nd2[0], nd2[1], 11, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = 'rgba(255,248,228,' + (0.96 * appear).toFixed(3) + ')';
      ctx.beginPath(); ctx.arc(nd2[0], nd2[1], 1.55, 0, Math.PI * 2); ctx.fill();
    }

    /* ⑤ 별똥별 한 줄 — 1.0~1.7초에 아주 얇게 스칩니다 */
    if (!reduced && t > 1.0 && t < 1.7) {
      var p = (t - 1.0) / 0.7;
      var sx = W * (0.80 - 0.26 * p), sy = H * (0.10 + 0.17 * p);
      var vx = -0.26 * W, vy = 0.17 * H, vl = Math.sqrt(vx * vx + vy * vy) || 1;
      var tail = Math.min(W, H) * 0.26;
      var lx = sx - (vx / vl) * tail, ly = sy - (vy / vl) * tail;
      var fade = Math.sin(Math.PI * p);
      var mg = ctx.createLinearGradient(sx, sy, lx, ly);
      mg.addColorStop(0, 'rgba(255,255,255,' + (0.85 * fade).toFixed(3) + ')');
      mg.addColorStop(0.28, 'rgba(214,232,255,' + (0.28 * fade).toFixed(3) + ')');
      mg.addColorStop(1, 'rgba(186,208,255,0)');
      ctx.strokeStyle = mg; ctx.lineWidth = 1.3; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(lx, ly); ctx.stroke();
      var hg = ctx.createRadialGradient(sx, sy, 0, sx, sy, 5.5);
      hg.addColorStop(0, 'rgba(255,255,255,' + (0.9 * fade).toFixed(3) + ')');
      hg.addColorStop(0.35, 'rgba(210,228,255,' + (0.30 * fade).toFixed(3) + ')');
      hg.addColorStop(1, 'rgba(170,200,255,0)');
      ctx.fillStyle = hg;
      ctx.beginPath(); ctx.arc(sx, sy, 5.5, 0, Math.PI * 2); ctx.fill();
    }

    if (!leaving) raf = window.requestAnimationFrame(draw);
  }

  if (canvas && ctx) {
    seedStars();
    resize();
    window.addEventListener('resize', function () { resize(); if (reduced) draw(1); });
    if (reduced) draw(1);
    else raf = window.requestAnimationFrame(draw);
  }

  /* --------------------------------------------------------- 사라지기 · 건너뛰기 */
  var finished = false, timer = 0;

  function leave() {
    if (finished) return;
    finished = true;
    leaving = true;
    if (raf) window.cancelAnimationFrame(raf);
    clearTimeout(timer);
    el.classList.add('is-out');
    el.setAttribute('aria-hidden', 'true');
    window.removeEventListener('keydown', onKey);
    el.removeEventListener('pointerdown', leave);
    el.removeEventListener('touchstart', leave);
    el.removeEventListener('wheel', leave);
    setTimeout(function () {
      if (el.parentNode) el.parentNode.removeChild(el);
      maybeWelcome();
    }, reduced ? 240 : 640);
  }

  function onKey(e) {
    if (e.key === 'Escape' || e.key === 'Enter' || e.key === ' ') leave();
  }

  /* 배너를 조금 더 여유 있게 보여 줍니다 — 로고가 다 떠오른 뒤 한 박자(약 2.8초).
     누르면 언제든 바로 닫힙니다(아래 pointerdown·touchstart·wheel). */
  timer = setTimeout(leave, reduced ? 1500 : 2800);
  el.addEventListener('pointerdown', leave);
  el.addEventListener('touchstart', leave, { passive: true });
  el.addEventListener('wheel', leave, { passive: true });
  window.addEventListener('keydown', onKey);

  /* ------------------------------------------------------------- 환영 안내 */
  function maybeWelcome() {
    if (lsGet(KEY_WELCOME)) return;
    if (document.getElementById('bwWelcome')) return;

    var d = document.createElement('div');
    d.id = 'bwWelcome';
    d.className = 'bww';
    d.setAttribute('role', 'dialog');
    d.setAttribute('aria-modal', 'true');
    d.setAttribute('aria-labelledby', 'bwwTitle');
    d.innerHTML =
      '<div class="bww-back" data-bww-close="1"></div>' +
      '<div class="bww-card">' +
      '  <button type="button" class="bww-x" data-bww-close="1" aria-label="닫기">×</button>' +
      '  <p class="bww-eyebrow">패럴랙스에 처음 오셨네요</p>' +
      '  <h2 id="bwwTitle">오늘 밤 하늘, 여기서 시작하세요</h2>' +
      '  <p class="bww-sub">지금 이 자리에서 보이는 하늘을 계산해 두었습니다.</p>' +
      '  <ul class="bww-list">' +
      '    <li><span aria-hidden="true">🌌</span><div><b>오늘 밤 10초 요약</b><small>관측 지수·달 밝기·지금 뜬 행성과 시간</small></div></li>' +
      '    <li><span aria-hidden="true">🔭</span><div><b>손끝으로 돌려 보는 라이브 하늘</b><small>별·행성·성운을 눌러 그 자리의 정보를 확인</small></div></li>' +
      '    <li><span aria-hidden="true">📚</span><div><b>도감과 천문 학습관</b><small>대표 10,212종부터 HYG 별 11만 6천까지 한 목록(13만 9천여 종) · 초등부터 대학까지 천문 수업</small></div></li>' +
      '  </ul>' +
      '  <div class="bww-actions"><button type="button" class="btn btn-primary" id="bwwGo">하늘 보러 가기</button></div>' +
      '</div>';
    document.body.appendChild(d);

    var go = document.getElementById('bwwGo');
    var closed = false;
    function close(goToday) {
      if (closed) return;
      closed = true;
      lsSet(KEY_WELCOME, '1');
      window.removeEventListener('keydown', onEsc);
      d.classList.add('is-out');
      setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 340);
      if (goToday) {
        // 화면 구조(뷰) 모드에서는 #today 가 숨겨져 있어 scrollIntoView 로는 아무 일도 일어나지 않습니다.
        if (window.__VIEWS_MODE__ && window.__views && window.__views.go) {
          window.__views.go('today');
        } else {
          var target = document.getElementById('today');
          if (target && target.scrollIntoView) target.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
        }
      }
    }
    function onEsc(e) { if (e.key === 'Escape') close(false); }

    d.addEventListener('click', function (e) {
      if (e.target.closest('[data-bww-close]')) { close(false); return; }
      if (e.target.closest('#bwwGo')) close(true);
    });
    window.addEventListener('keydown', onEsc);
    setTimeout(function () { if (go) { try { go.focus({ preventScroll: true }); } catch (e) { go.focus(); } } }, 120);
  }
})();
