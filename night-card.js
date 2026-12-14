/* =========================================================================
   night-card.js — 🖼 「오늘 밤 카드」 (v3.145 → v3.147)
   · 「오늘 밤」 화면의 10초 요약을 **그대로 담은 그림 카드**(1080×1350 PNG)를
     이 기기에서만 그립니다 — 외부 API·CDN·폰트 내려받기 없이 오프라인에서도 됩니다.
   · 재료는 app.js 의 OneulBam.nightCardData() 하나입니다. 화면에 적힌 점수·달·어둠·구름·
     맨눈 추천 3이 그림에서도 같은 값이 되도록, 숫자를 여기서 다시 계산하지 않습니다.
   · v3.147 — 「밤의 띠」: 17시 → 다음 날 07시를 한 줄로 그려 그 밤의 어둠·달·시간별 지수를
     한눈에 보여 줍니다(화면의 밤 타임라인·시간별 차트와 같은 값). 달은 위상 그림으로,
     구역 색은 낮 → 박명 → 완전한 어둠의 다섯 단계입니다.
   · v3.159 — 아이폰 「이미지로 저장」이 갤러리(사진 앱)에 들어가게:
     손에 든 기기(아이폰·아이패드·안드로이드)에서는 「이미지로 저장」이 **공유 창**을 열고,
     공유 창의 「이미지 저장」이 사진 앱 저장입니다(웹에서 사진 앱에 넣는 표준 길).
     공유 창은 누른 손짓 안에서만 열리므로 PNG 를 미리 한 벌 만들어 두고, 만든 그림은
     미리보기 위에 같은 크기의 <img> 로도 얹어 **길게 눌러 「사진에 추가」** 로도 저장됩니다.
     안 되는 기기에서는 예전처럼 <a download> 로 내려받습니다.
   · v3.160 — 버튼 이름은 어느 기기에서나 「이미지로 저장」 그대로(남현님 요청).
     손에 든 기기에서 누르면 예전처럼 공유 창이 열리고, 그 길은 아래 안내문이 설명합니다.
   · 레드라이트 모드에서는 붉은 팔레트로 그립니다(밤에 눈부시지 않게).
   ========================================================================= */
(function () {
  'use strict';

  var W = 1080, H = 1350, PAD = 84;
  var FONT = '"Pretendard","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,-apple-system,"Segoe UI",sans-serif';
  var last = null;          // 마지막으로 그린 {canvas, data, lines}
  var openState = false;
  var prevFocus = null;
  var M = null;             // 지금 그리는 카드의 글자 넘침 기록(검증용)

  function pal(red) {
    return red ? {
      bg0: '#1b0603', bg1: '#2a0a05', bg2: '#0e0200',
      ink: '#ffd9c6', sub: '#ff9d76', dim: '#c9704f',
      accent: '#ff6a3d', accent2: '#ffb08a', line: 'rgba(255,120,80,.22)',
      track: 'rgba(255,140,100,.18)',
      band: ['rgba(255,168,120,.26)', 'rgba(190,98,62,.40)', 'rgba(150,62,38,.58)',
        'rgba(112,34,18,.78)', 'rgba(68,16,6,.96)'],
      moon: 'rgba(255,196,150,.72)', lit: '#ffd9c6', disk: '#521e0f'
    } : {
      bg0: '#060a18', bg1: '#0b1330', bg2: '#04060f',
      ink: '#eaf1ff', sub: '#9fb0cf', dim: '#71809f',
      accent: '#7ee0c0', accent2: '#ffd479', line: 'rgba(255,255,255,.12)',
      track: 'rgba(255,255,255,.09)',
      band: ['rgba(198,210,236,.22)', 'rgba(112,140,200,.42)', 'rgba(70,98,166,.60)',
        'rgba(54,78,146,.82)', 'rgba(34,50,100,.95)'],
      moon: 'rgba(255,212,121,.72)', lit: '#f4f8ff', disk: '#26314f'
    };
  }
  /* 관측 지수 네 단계 색 — 화면의 .score-tier 와 같은 색 계열 */
  function tierColor(key, red) {
    if (red) return key === 't4' ? '#ffcbaa' : key === 't3' ? '#ffb794' : key === 't2' ? '#eda487' : '#b2918a';
    return key === 't4' ? '#7ee0c0' : key === 't3' ? '#8fb8ff' : key === 't2' ? '#ffd479' : '#8b96ab';
  }

  /* ------------------------------------------------ 배경(별·은하수 띠·광운) */
  function seedOf(str) {
    var h = 2166136261;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = (h * 16777619) >>> 0; }
    return h || 12345;
  }
  function rng(seed) {
    var s = seed % 2147483647;
    if (s <= 0) s += 2147483646;
    return function () { s = (s * 16807) % 2147483647; return s / 2147483647; };
  }
  function glow(ctx, x, y, r, color) {
    var g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, color);
    g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g;
    ctx.fillRect(x - r, y - r, r * 2, r * 2);
  }

  function paintBackground(ctx, P, seed, red) {
    var g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, P.bg0);
    g.addColorStop(0.55, P.bg1);
    g.addColorStop(1, P.bg2);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, W, H);

    glow(ctx, W * 0.84, H * 0.12, 640, red ? 'rgba(255,96,52,.16)' : 'rgba(86,138,255,.15)');
    glow(ctx, W * 0.10, H * 0.74, 720, red ? 'rgba(255,60,30,.10)' : 'rgba(126,96,224,.12)');

    /* 은하수 띠 — 아주 옅은 대각선 띠 하나(그림이 평면으로 보이지 않게) */
    ctx.save();
    ctx.translate(W * 0.5, H * 0.44);
    ctx.rotate(-0.44);
    var lg = ctx.createLinearGradient(0, -280, 0, 280);
    lg.addColorStop(0, 'rgba(255,255,255,0)');
    lg.addColorStop(0.5, red ? 'rgba(255,130,90,.09)' : 'rgba(198,218,255,.09)');
    lg.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = lg;
    ctx.fillRect(-960, -280, 1920, 560);
    ctx.restore();

    /* 별 — 날짜·지역으로 고정된 씨앗이라 같은 밤에는 같은 그림이 나옵니다 */
    var rnd = rng(seed);
    for (var i = 0; i < 260; i++) {
      var x = rnd() * W, y = rnd() * H;
      var r = 0.6 + rnd() * (rnd() > 0.92 ? 2.2 : 1.3);
      var a = 0.25 + rnd() * 0.6;
      ctx.beginPath();
      ctx.fillStyle = 'rgba(255,255,255,' + a.toFixed(3) + ')';
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
      if (r > 2.2) {
        ctx.beginPath();
        ctx.strokeStyle = 'rgba(255,255,255,.16)';
        ctx.lineWidth = 1;
        ctx.moveTo(x - r * 3, y); ctx.lineTo(x + r * 3, y);
        ctx.moveTo(x, y - r * 3); ctx.lineTo(x, y + r * 3);
        ctx.stroke();
      }
    }
  }

  /* ------------------------------------------------------------- 글자 도우미 */
  /** 그린 글자가 카드 밖으로 나갔는지 기록합니다(검사: 넘침 0). */
  function note(ctx, s, x, size, align) {
    if (!M) return;
    var w = ctx.measureText(String(s)).width;
    var left = align === 'center' ? x - w / 2 : (align === 'right' ? x - w : x);
    if (left < 4 || left + w > W - 4) {
      M.over++;
      if (M.items.length < 6) M.items.push({ s: String(s).slice(0, 40), left: Math.round(left), width: Math.round(w) });
    }
  }
  function txt(ctx, s, x, y, size, color, weight, align) {
    ctx.font = (weight || 500) + ' ' + size + 'px ' + FONT;
    ctx.fillStyle = color;
    ctx.textAlign = align || 'left';
    ctx.textBaseline = 'alphabetic';
    ctx.fillText(s, x, y);
    note(ctx, s, x, size, align);
    return s;
  }
  function spaced(ctx, s, x, y, size, color, gap, weight, align) {
    ctx.font = (weight || 700) + ' ' + size + 'px ' + FONT;
    ctx.fillStyle = color;
    ctx.textAlign = 'left';
    ctx.textBaseline = 'alphabetic';
    var widths = [], total = 0, i;
    for (i = 0; i < s.length; i++) { var w = ctx.measureText(s[i]).width; widths.push(w); total += w + gap; }
    total -= gap;
    var cx = align === 'center' ? x - total / 2 : (align === 'right' ? x - total : x);
    noteTotal(total, x, align);
    for (i = 0; i < s.length; i++) { ctx.fillText(s[i], cx, y); cx += widths[i] + gap; }
    return s;
  }
  function noteTotal(total, x, align) {
    if (!M) return;
    var left = align === 'center' ? x - total / 2 : (align === 'right' ? x - total : x);
    if (left < 4 || left + total > W - 4) M.over++;
  }
  function fit(ctx, s, maxW, size, weight) {
    ctx.font = (weight || 700) + ' ' + size + 'px ' + FONT;
    while (size > 22 && ctx.measureText(s).width > maxW) {
      size -= 2;
      ctx.font = (weight || 700) + ' ' + size + 'px ' + FONT;
    }
    return size;
  }
  function clip(ctx, s, maxW, size, weight) {
    ctx.font = (weight || 600) + ' ' + size + 'px ' + FONT;
    if (ctx.measureText(s).width <= maxW) return s;
    var out = s;
    while (out.length > 2 && ctx.measureText(out + '…').width > maxW) out = out.slice(0, -1);
    return out + '…';
  }

  /* ------------------------------------------------------------ 달 위상 그림 */
  /* illum(0~100)과 차오름/기움으로 그 밤 달의 실제 모양을 그립니다.
     · 밝은 반쪽(차오르면 오른쪽)을 칠하고, 경계(터미네이터)를 타원으로 깎거나 덧칠합니다.
       50%에서 타원 너비 0, 0%·100%에서 반지름 → 초승달부터 보름달까지 한 식으로 그려집니다. */
  function moonDisk(ctx, x, y, r, illum, waxing, P, red) {
    var k = Math.max(0, Math.min(1, (Number(illum) || 0) / 100));
    glow(ctx, x, y, r * 2.3, red ? 'rgba(255,150,100,.10)' : 'rgba(214,228,255,.10)');
    ctx.save();
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.clip();
    ctx.fillStyle = P.disk;                       /* 어두운 쪽 */
    ctx.fillRect(x - r, y - r, r * 2, r * 2);
    ctx.beginPath();                              /* 밝은 반쪽 */
    ctx.arc(x, y, r, -Math.PI / 2, Math.PI / 2, !waxing);
    ctx.closePath();
    ctx.fillStyle = P.lit;
    ctx.fill();
    var rx = Math.max(0.6, r * Math.abs(1 - 2 * k));
    ctx.beginPath();
    ctx.ellipse(x, y, rx, r, 0, 0, Math.PI * 2);
    ctx.fillStyle = k < 0.5 ? P.disk : P.lit;
    ctx.fill();
    ctx.restore();
    /* 테두리 — 어두운 쪽이 배경에 묻히지 않게 */
    ctx.beginPath();
    ctx.arc(x, y, r, 0, Math.PI * 2);
    ctx.strokeStyle = red ? 'rgba(255,170,130,.30)' : 'rgba(200,216,255,.26)';
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  /* ---------------------------------------------------------------- 밤의 띠 */
  function runsOf(arr, from, to, want) {
    var out = [], i = 0;
    while (i < arr.length) {
      if (!!arr[i] !== want) { i++; continue; }
      var j = i;
      while (j + 1 < arr.length && (!!arr[j + 1]) === want) j++;
      out.push([from + i * (to - from) / arr.length, from + (j + 1) * (to - from) / arr.length]);
      i = j + 1;
    }
    return out;
  }
  function levelRuns(arr, from, to) {
    var out = [], i = 0;
    while (i < arr.length) {
      var lv = arr[i], j = i;
      while (j + 1 < arr.length && arr[j + 1] === lv) j++;
      out.push([lv, from + i * (to - from) / arr.length, from + (j + 1) * (to - from) / arr.length]);
      i = j + 1;
    }
    return out;
  }
  function roundRect(ctx, x, y, w, h, r) {
    r = Math.min(r, w / 2, h / 2);
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  /**
   * 밤의 띠 — 17시 → 07시.
   * ① 띠 위 12px = 달이 지평선 위에 있던 시간(금색)
   * ② 띠 = 밝기 다섯 단계(낮·시민·항해·천문 박명·완전한 어둠)
   * ③ 띠 아래 = 한 시간 칸마다 그 시간의 관측 지수(막대 높이·색)
   * ④ 「가장 좋은 때」는 띠 아래 금색 줄, 고른 시각은 세로 점선
   * 돌려주는 값은 검증용 좌표입니다.
   */
  function drawBand(ctx, d, P, red, geo) {
    var b = d.band;
    var x0 = geo.x0, x1 = geo.x1, w = x1 - x0;
    var from = b.from, to = b.to, span = to - from;
    var yTop = 788, yBot = 848, moonH = 12, barTop = 858, barBot = 884;
    var X = function (abs) { return x0 + w * (abs - from) / span; };
    /* 바탕 */
    roundRect(ctx, x0, yTop, w, yBot - yTop, 14);
    ctx.fillStyle = P.track;
    ctx.fill();
    ctx.save();
    roundRect(ctx, x0, yTop, w, yBot - yTop, 14);
    ctx.clip();
    /* ② 밝기 단계 */
    var runs = levelRuns(b.levels, from, to);
    runs.forEach(function (r) {
      var l = r[0];
      ctx.fillStyle = P.band[Math.max(0, Math.min(4, l))];
      ctx.fillRect(X(r[1]), yTop, Math.max(1, X(r[2]) - X(r[1]) + 0.6), yBot - yTop);
    });
    /* ① 달 떠 있는 시간 */
    runsOf(b.moon, from, to, true).forEach(function (r) {
      ctx.fillStyle = P.moon;
      ctx.fillRect(X(r[0]), yTop, Math.max(1, X(r[1]) - X(r[0])), moonH + 2);
    });
    ctx.restore();
    /* 띠 테두리 */
    roundRect(ctx, x0 + 0.5, yTop + 0.5, w - 1, yBot - yTop - 1, 14);
    ctx.strokeStyle = P.line;
    ctx.lineWidth = 2;
    ctx.stroke();

    /* ③ 시간별 지수 막대 */
    var hourMarks = [];
    (b.hours || []).forEach(function (hr) {
      var cx = X(hr.abs + 0.5);
      var cw = w / span;
      var bw = Math.max(6, Math.min(26, cw * 0.56));
      var sc = (hr.score == null) ? null : Math.max(0, Math.min(100, hr.score));
      var hgt = (sc == null) ? 4 : 6 + 22 * sc / 100;
      ctx.fillStyle = sc == null ? (red ? 'rgba(255,150,110,.12)' : 'rgba(255,255,255,.07)')
        : tierColor(hr.tier || 't1', red);
      if (sc != null) ctx.globalAlpha = 0.92;
      roundRect(ctx, cx - bw / 2, barBot - hgt, bw, hgt, 3);
      ctx.fill();
      ctx.globalAlpha = 1;
      hourMarks.push({ abs: hr.abs, h: hr.h, x: Math.round(cx), score: sc, tier: hr.tier || null });
    });

    /* ④ 가장 좋은 때 — 띠 위에 금색 가로 줄과 양 끝 세로 눈금(그 시간대를 가리킴) */
    var best = d.best;
    if (best && !best.flat && typeof best.fromAbs === 'number' && typeof best.toAbs === 'number') {
      var bx0 = X(best.fromAbs), bx1 = X(best.toAbs + 1);
      ctx.fillStyle = red ? 'rgba(255,190,150,.9)' : 'rgba(255,212,121,.9)';
      roundRect(ctx, bx0 + 3, yTop - 12, Math.max(10, bx1 - bx0 - 6), 3, 1.5);
      ctx.fill();
      ctx.fillRect(bx0 + 3, yTop - 12, 2, 9);
      ctx.fillRect(bx1 - 5, yTop - 12, 2, 9);
    }

    /* 고른 시각(지금) — 세로 점선 */
    var mark = d.mark && d.mark.abs != null ? d.mark.abs : null;
    if (mark != null && mark >= from && mark <= to) {
      var mx = X(mark);
      ctx.save();
      ctx.setLineDash([6, 6]);
      ctx.strokeStyle = red ? 'rgba(255,214,186,.75)' : 'rgba(226,240,255,.72)';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(mx, yTop - 2);
      ctx.lineTo(mx, barBot + 2);
      ctx.stroke();
      ctx.restore();
      ctx.beginPath();
      ctx.moveTo(mx - 7, yTop - 12);
      ctx.lineTo(mx + 7, yTop - 12);
      ctx.lineTo(mx, yTop - 2);
      ctx.closePath();
      ctx.fillStyle = red ? 'rgba(255,214,186,.9)' : 'rgba(226,240,255,.9)';
      ctx.fill();
    }

    /* 시간 눈금 — 두 시간마다 */
    var labels = [];
    for (var a = 18; a <= 30; a += 2) {
      var lx = X(a + 0.5);
      var hh = a % 24;
      var s = (hh < 10 ? '0' : '') + hh + '시';
      txt(ctx, s, lx, 918, 22, P.dim, 600, 'center');
      labels.push({ abs: a, text: s, x: Math.round(lx) });
    }
    return { x0: x0, x1: x1, yTop: yTop, yBot: yBot, moonH: moonH, barTop: barTop, barBot: barBot,
      X: X, hours: hourMarks, labels: labels, mark: mark };
  }

  /* 카드에서 「밤의 띠」가 무엇인지 한 줄로 — 그림 안의 안내(검증: legend) */
  function drawLegend(ctx, P, red, geo, d) {
    var items = [
      { sw: 'dark', t: '완전한 어둠' },
      { sw: 'dusk', t: '박명' },
      { sw: 'moon', t: '달 떠 있음' },
      { sw: 'bar', t: '시간별 지수' }
    ];
    if (d.mark && d.mark.abs != null) items.push({ sw: 'mark', t: d.mark.label || '지금' });
    var x = PAD, y = 946, out = [];
    items.forEach(function (it) {
      ctx.fillStyle = it.sw === 'dark' ? P.band[4] : it.sw === 'dusk' ? P.band[2]
        : it.sw === 'moon' ? P.moon : it.sw === 'bar' ? (red ? '#ffb794' : '#8fb8ff')
          : (red ? 'rgba(255,214,186,.85)' : 'rgba(226,240,255,.8)');
      if (it.sw === 'mark') {
        ctx.beginPath();
        ctx.moveTo(x + 9, y - 12); ctx.lineTo(x + 15, y - 4); ctx.lineTo(x + 3, y - 4);
        ctx.closePath();
        ctx.fill();
      } else {
        roundRect(ctx, x, y - 12, 18, 10, 3);
        ctx.fill();
      }
      x += 26;
      var size = 22;
      txt(ctx, it.t, x, y - 2, size, P.dim, 500);
      ctx.font = '500 ' + size + 'px ' + FONT;
      x += ctx.measureText(it.t).width + 26;
      out.push(it.t);
    });
    return { items: out, right: Math.round(x) };
  }

  /* --------------------------------------------------------------- 카드 그리기 */
  function build(d, opts) {
    opts = opts || {};
    var red = !!opts.red;
    var P = pal(red);
    var cv = document.createElement('canvas');
    cv.width = W;
    cv.height = H;
    var ctx = cv.getContext('2d');
    var lines = [];
    M = { over: 0, items: [] };
    var pad = PAD;
    var x1 = W - pad;

    paintBackground(ctx, P, seedOf((d.dateStr || '') + '|' + (d.region || '') + '|' + (d.score == null ? '' : d.score)), red);

    /* 머리 — 왼쪽 상호, 오른쪽 날짜 */
    lines.push(spaced(ctx, 'PARALLAX', pad, 118, 30, P.accent, 7, 800));
    lines.push(txt(ctx, d.yearLabel + ' ' + d.dateLabel, x1, 118, 30, P.sub, 600, 'right'));
    ctx.strokeStyle = P.line;
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(pad, 150); ctx.lineTo(x1, 150); ctx.stroke();

    /* 지역 이름 + 기준 — 오른쪽에는 그 밤 달의 위상 그림 */
    var moonX = x1 - 46, moonY = 240, moonR = 42;
    moonDisk(ctx, moonX, moonY, moonR, d.moon.illum, d.moon.waxing, P, red);
    var regionMax = W - pad * 2 - 140;
    var regionSize = fit(ctx, d.region, regionMax, 92, 800);
    lines.push(txt(ctx, d.region, pad, 258, regionSize, P.ink, 800));
    var subBits = [d.placeKind || '', d.bortle ? 'Bortle ' + d.bortle : '', d.timeLabel].filter(Boolean);
    lines.push(txt(ctx, subBits.join(' · '), pad, 306, 28, P.sub, 500));
    lines.push(txt(ctx, d.moon.name + ' · ' + d.moon.illum + '%', x1, 306, 26, P.sub, 600, 'right'));

    /* 점수 고리 */
    var cx = pad + 140, cy = 560, r = 118;
    ctx.beginPath();
    ctx.strokeStyle = P.track;
    ctx.lineWidth = 18;
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
    var score = Math.max(0, Math.min(100, Number(d.score) || 0));
    var arcGrad = ctx.createLinearGradient(cx - r, cy - r, cx + r, cy + r);
    arcGrad.addColorStop(0, P.accent);
    arcGrad.addColorStop(1, P.accent2);
    ctx.beginPath();
    ctx.strokeStyle = arcGrad;
    ctx.lineCap = 'round';
    ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * score / 100);
    ctx.stroke();
    ctx.lineCap = 'butt';
    lines.push(txt(ctx, String(score), cx, cy + 32, 96, P.ink, 800, 'center'));
    lines.push(txt(ctx, d.tierName || '', cx, cy + r + 46, 30, P.sub, 700, 'center'));

    /* 오른쪽 값 줄 — 화면의 10초 요약과 같은 숫자 */
    var xr = pad + 320;
    var rows = [
      ['완전한 어둠', d.dark.from + ' → ' + d.dark.to + (d.dark.hours ? ' · ' + d.dark.hours : '')],
      ['가장 좋은 때', d.best
        ? (d.best.flat ? '밤새 비슷 (평균 ' + d.best.mean + '점)'
          : (d.best.single ? d.best.from + ' (평균 ' + d.best.mean + '점)'
            : d.best.from + '~' + d.best.to + ' (평균 ' + d.best.mean + '점)'))
        : '예보를 받지 못해 셈하지 못함'],
      ['구름', d.cloud == null ? '예보 없음' : d.cloud + '%' + (d.rain ? ' · 비 ' + d.rain : '') + ' (' + d.cloudBasis + ')']
    ];
    var ry = 440;
    rows.forEach(function (row) {
      lines.push(txt(ctx, row[0], xr, ry, 26, P.dim, 600));
      var val = clip(ctx, row[1], x1 - xr, 36, 700);
      lines.push(txt(ctx, val, xr, ry + 48, fit(ctx, val, x1 - xr, 36, 700), P.ink, 700));
      ry += 112;
    });

    /* 밤의 띠 — 이번 판의 새 그림 */
    var geo = { x0: pad, x1: x1 };
    lines.push(txt(ctx, '밤의 띠 · 17시 → 07시', pad, 768, 25, P.sub, 700));
    var bestNote = d.best
      ? (d.best.flat ? '밤새 비슷' : (d.best.single ? d.best.from + ' 무렵' : d.best.from + '~' + d.best.to))
      : '지수 없음';
    lines.push(txt(ctx, '가장 좋은 때 ' + bestNote, x1, 768, 24, P.accent2, 600, 'right'));
    var bandGeo = drawBand(ctx, d, P, red, geo);
    var legend = d.band ? drawLegend(ctx, P, red, geo, d) : { items: [] };

    /* 맨눈으로 보기 좋은 것 3 */
    var sy = 1000;
    lines.push(spaced(ctx, '맨눈으로 보기 좋은 것', pad, sy, 26, P.sub, 3, 700));
    ctx.strokeStyle = P.line;
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(pad, sy + 32); ctx.lineTo(x1, sy + 32); ctx.stroke();
    var top = (d.top3 || []).slice(0, 3);
    if (!top.length) {
      lines.push(txt(ctx, '이 시간대에 맨눈으로 볼 만한 대상이 없습니다.', pad, sy + 82, 32, P.sub, 500));
    } else {
      top.forEach(function (o, i) {
        var y = sy + 84 + i * 70;
        ctx.beginPath();
        ctx.fillStyle = red ? 'rgba(255,120,80,.16)' : 'rgba(126,224,192,.14)';
        ctx.arc(pad + 22, y - 11, 22, 0, Math.PI * 2);
        ctx.fill();
        txt(ctx, String(i + 1), pad + 22, y - 2, 24, P.accent, 800, 'center');
        var nameSize = fit(ctx, o.name, 320, 36, 700);
        lines.push(txt(ctx, o.name, pad + 60, y, nameSize, P.ink, 700));
        var nx = pad + 60 + ctx.measureText(o.name).width + 20;
        var why = clip(ctx, o.why || '', x1 - nx, 26, 500);
        if (why) lines.push(txt(ctx, why, nx, y, 26, P.sub, 500));
      });
    }

    /* 발치 */
    ctx.strokeStyle = P.line;
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(pad, 1246); ctx.lineTo(x1, 1246); ctx.stroke();
    lines.push(txt(ctx, 'parallax-kr.vercel.app', pad, 1292, 26, P.accent, 700));
    lines.push(txt(ctx, 'PARALLAX · 오늘 밤, 내 머리 위 하늘', x1, 1292, 24, P.dim, 500, 'right'));
    if (d.dark && d.dark.moonless) lines.push(txt(ctx, '달 없는 시간 ' + d.dark.moonless, pad, 1330, 22, P.dim, 500));

    var metrics = { over: M.over, items: M.items.slice() };
    M = null;
    return { canvas: cv, data: d, lines: lines, red: red, width: W, height: H,
      band: bandGeo, legend: legend, metrics: metrics };
  }

  function data() {
    try {
      return (window.OneulBam && OneulBam.nightCardData) ? OneulBam.nightCardData() : null;
    } catch (e) { return null; }
  }

  function fileName(d) {
    var s = String((d && d.region) || 'parallax').replace(/[\\/:*?"<>|\s.]+/g, '');
    return 'parallax-' + ((d && d.dateStr) || 'today') + '-' + s + '.png';
  }

  /* ------------------------------------------------------------------- 모달 */
  function el(id) { return document.getElementById(id); }

  function red() {
    return !!(document.body && document.body.classList.contains('red'));
  }

  /* 모달의 부제 — 그림과 같은 값을 한 줄로 설명합니다(카드가 무엇을 담았는지). */
  function subText(d) {
    if (!d) return '10초 요약을 1080×1350 그림 한 장으로. 이 기기에서 그려 인터넷 없이도 저장됩니다.';
    var bits = [d.region + ' · ' + d.dateLabel];
    if (d.score != null) bits.push('관측 지수 ' + d.score + '점');
    bits.push('밤의 띠');
    return bits.join(' · ');
  }

  function open() {
    var d = data();
    if (!d) return false;
    last = build(d, { red: red() });
    var cv = el('nightCardCanvas');
    if (cv) {
      cv.width = W; cv.height = H;
      var c2 = cv.getContext('2d');
      c2.clearRect(0, 0, W, H);
      c2.drawImage(last.canvas, 0, 0);
    }
    var modal = el('nightCardModal');
    if (!modal) return false;
    var sub = el('ncSub');
    if (sub) sub.textContent = subText(d);
    /* 지난 카드의 그림이 남지 않게 — 새 그림은 prepare() 가 얹습니다(v3.159) */
    var img = el('nightCardImg');
    if (img) { img.hidden = true; img.removeAttribute('src'); }
    syncActions();
    prevFocus = document.activeElement;
    modal.hidden = false;
    openState = true;
    document.body.style.overflow = 'hidden';
    var b = el('ncSave'); if (b && b.focus) { try { b.focus({ preventScroll: true }); } catch (e) { } }
    document.addEventListener('keydown', onKey, true);
    /* 공유할 PNG 는 창이 뜬 다음에 만들어 둡니다 — 창이 늦게 뜨지 않게.
       그 전에 「저장」을 누르면 save() 가 같은 손짓 안에서 만듭니다. */
    setTimeout(function () { if (openState && last) prepare(); }, 60);
    return true;
  }

  function close() {
    var modal = el('nightCardModal');
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    openState = false;
    document.body.style.overflow = '';
    document.removeEventListener('keydown', onKey, true);
    if (prevFocus && prevFocus.focus) { try { prevFocus.focus({ preventScroll: true }); } catch (e) { } }
  }

  function onKey(e) {
    if (e.key === 'Escape' && openState) { e.stopPropagation(); close(); }
  }

  /* ============================================================ v3.159 저장·공유
     아이폰 사파리(그리고 홈 화면 앱)는 <a download> 로 사진 앱에 넣지 못합니다 —
     파일 앱의 내려받기 폴더로 가거나, 홈 화면 앱에서는 아무 일도 일어나지 않습니다.
     사진 앱(갤러리)에 넣는 웹의 표준 길은 **공유 창**(navigator.share)이고, 공유 창의
     「이미지 저장」이 곧 사진 앱 저장입니다. 그래서 누르는 즉시 공유 창을 엽니다.

     · 공유 창은 사용자의 손짓(누름) 안에서만 열립니다. canvas.toBlob 은 다음 차례에 끝나
       손짓이 끊기므로, PNG 를 문자열→Blob→File 로 **동기**로 한 벌 만들어 둡니다.
       (창이 뜬 직후에 미리 만들고, 누를 때 아직 없으면 save() 가 같은 손짓 안에서 만듭니다.)
     · 같은 그림을 <img> 로 미리보기 위에 얹어 두어, 길게 눌러 iOS 기본 메뉴의
       「사진에 추가」로도 저장할 수 있습니다.
     · 공유가 막힌 기기·브라우저에서는 예전처럼 <a download> 로 내려받습니다.
     ============================================================ */
  var sayTimer = null;
  function say(msg) {
    var t = el('toast');
    if (!t) return;
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(sayTimer);
    sayTimer = setTimeout(function () { t.classList.remove('show'); }, 2800);
  }

  function isIOS() {
    var ua = navigator.userAgent || '';
    if (/iPad|iPhone|iPod/.test(ua)) return true;
    /* 아이패드 사파리는 맥으로 자신을 소개합니다 — 손가락이 여러 개면 아이패드 */
    return /Macintosh/.test(ua) && (navigator.maxTouchPoints || 0) > 1;
  }
  function isMobile() { return isIOS() || /Android/i.test(navigator.userAgent || ''); }
  function canCopy() {
    return !!(navigator.clipboard && navigator.clipboard.write && window.ClipboardItem);
  }
  function canShareWith(file) {
    try {
      return !!(file && navigator.share && navigator.canShare && navigator.canShare({ files: [file] }));
    } catch (e) { return false; }
  }
  /** 아직 File 이 없을 때(창을 여는 순간) 물어보는 용도 — 빈 PNG 한 장으로 가능 여부만 */
  function canShareAny() {
    try {
      if (!navigator.share || !navigator.canShare || !window.File) return false;
      var probe = new File([new Blob([''], { type: 'image/png' })], 'a.png', { type: 'image/png' });
      return !!navigator.canShare({ files: [probe] });
    } catch (e) { return false; }
  }

  function blobFromDataUrl(u) {
    var s = String(u || '');
    var comma = s.indexOf(',');
    if (comma < 0) return null;
    var bin = atob(s.slice(comma + 1));
    var n = bin.length, arr = new Uint8Array(n);
    for (var i = 0; i < n; i++) arr[i] = bin.charCodeAt(i);
    return new Blob([arr], { type: 'image/png' });
  }

  /** 그린 카드를 PNG 한 벌(dataURL·Blob·File)로 — 같은 그림을 두 번 인코딩하지 않습니다. */
  function prepare() {
    if (!last || !last.canvas) return null;
    if (last.file && last.file.size) return last.file;
    try {
      var url = last.canvas.toDataURL('image/png');
      var blob = blobFromDataUrl(url);
      if (!blob) return null;
      last.dataUrl = url;
      last.blob = blob;
      try { last.file = new File([blob], fileName(last.data), { type: 'image/png' }); }
      catch (e) { last.file = null; }
    } catch (e) { return null; }
    /* 길게 눌러 저장 — 미리보기 위에 같은 그림을 얹습니다 */
    var img = el('nightCardImg');
    if (img) {
      if (img.getAttribute('src') !== last.dataUrl) img.setAttribute('src', last.dataUrl);
      img.hidden = false;
    }
    return last.file || last.blob;
  }

  function fileOf() { return (last && last.file && last.file.size) ? last.file : null; }

  function done(name, bytes, how, extra) {
    var out = { name: name, bytes: bytes, how: how };
    if (extra) { for (var k in extra) { if (Object.prototype.hasOwnProperty.call(extra, k)) out[k] = extra[k]; } }
    if (last) last.save = out;
    return out;
  }

  function download(blob, name) {
    try {
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a');
      a.href = url;
      a.download = name;
      a.rel = 'noopener';
      document.body.appendChild(a);
      a.click();
      setTimeout(function () { URL.revokeObjectURL(url); if (a.parentNode) a.parentNode.removeChild(a); }, 5000);
      return true;
    } catch (e) { return false; }   /* 내려받기가 막힌 브라우저 — 아래 값으로도 확인할 수 있게 남깁니다 */
  }

  /** 「저장」 한 번 — 손에 든 기기는 공유 창(사진 앱 저장), 나머지는 내려받기. */
  function deliver(file, d, name, opts) {
    if (!opts.download && isMobile() && canShareWith(file)) {
      var p;
      try {
        p = navigator.share({ files: [file], title: 'PARALLAX · 오늘 밤 카드' });
      } catch (e) { p = null; }
      if (p && typeof p.then === 'function') {
        return p.then(function () {
          say('공유 창에서 「이미지 저장」을 고르면 사진 앱에 들어갑니다.');
          return done(name, file.size, 'share');
        }, function (err) {
          var code = (err && err.name) || 'error';
          if (code === 'AbortError') return done(name, file.size, 'share-cancel');   /* 사용자가 닫음 — 조용히 */
          /* 공유가 막히면(권한·정책·홈 화면 앱) 예전처럼 내려받기 + 길게 누르기 안내 */
          download(file, name);
          say('공유 창을 열지 못해 파일로 내려받았습니다 — 위 카드를 길게 눌러 「사진에 추가」를 눌러도 됩니다.');
          return done(name, file.size, 'download-fallback', { shareError: code });
        });
      }
    }
    download(file, name);
    say(isMobile()
      ? '위 카드를 길게 눌러 「사진에 추가」를 누르면 사진 앱에 저장됩니다.'
      : '내려받기 폴더에 PNG 로 저장했습니다.');
    return Promise.resolve(done(name, file.size, 'download'));
  }

  /**
   * 이미지로 저장.
   * 돌려주는 값은 예전 그대로 {name, bytes} 이고, 어떻게 저장했는지(how)를 덧붙입니다 —
   * 'share'(공유 창) · 'share-cancel'(사용자가 닫음) · 'download' · 'download-fallback'.
   */
  function save(opts) {
    opts = opts || {};
    var cv = last && last.canvas;
    if (!cv) return Promise.resolve(null);
    var d = last.data, name = fileName(d);
    var file = fileOf();
    if (!file) prepare();                 /* 같은 손짓 안에서 — 공유 창이 열리려면 여기서 끝내야 합니다 */
    file = fileOf();
    if (file) return deliver(file, d, name, opts);
    /* File 을 만들 수 없는 브라우저 — 예전처럼 비동기 toBlob 으로 내려받기 */
    return new Promise(function (resolve) {
      if (!cv.toBlob) return resolve(null);
      cv.toBlob(function (blob) {
        if (!blob) return resolve(null);
        last.blob = blob;
        download(blob, name);
        resolve(done(name, blob.size, 'download'));
      }, 'image/png');
    });
  }

  function share() {
    var file = fileOf();
    if (!file) prepare();
    file = fileOf();
    if (!file || !canShareWith(file)) return false;
    try {
      navigator.share({ files: [file], title: 'PARALLAX · 오늘 밤 하늘',
        text: '오늘 밤 하늘 — ' + last.data.region + ' ' + last.data.dateLabel }).catch(function () { });
    } catch (e) { return false; }
    return true;
  }

  /** 그림을 클립보드로 — 카카오톡·메시지에 바로 붙여넣기 */
  function copy() {
    var file = fileOf();
    if (!file) prepare();
    if (!last || !last.blob || !canCopy()) return Promise.resolve(false);
    var blob = last.blob;
    return new Promise(function (resolve) {
      var item;
      try { item = new ClipboardItem({ 'image/png': blob }); }
      catch (e) { return resolve(false); }
      navigator.clipboard.write([item]).then(function () {
        say('카드를 복사했습니다 — 카카오톡·메시지에 붙여넣으세요.');
        resolve(true);
      }, function () {
        say('이 브라우저에서는 그림 복사가 안 됩니다 — 「이미지로 저장」을 눌러 주세요.');
        resolve(false);
      });
    });
  }

  /* 버튼 이름은 어느 기기에서나 「이미지로 저장」 — 아이폰에서는 그 버튼이 공유 창을 열어
     사진 앱(갤러리) 저장으로 이어집니다(v3.160 에서 이름만 v3.159 이전으로 되돌림). */
  function syncActions() {
    var save = el('ncSave'), sh = el('ncShare'), cp = el('ncCopy'), hint = el('ncHint');
    var shareOk = canShareAny();
    var mobile = isMobile();
    if (save) save.textContent = '이미지로 저장';
    /* 아이폰은 「이미지로 저장」이 곧 공유라서, 같은 창을 여는 버튼을 둘 두지 않습니다. */
    if (sh) sh.hidden = !(shareOk && !(mobile && shareOk));
    if (cp) cp.hidden = !canCopy();
    if (hint) {
      if (mobile && shareOk) {
        hint.textContent = isIOS()
          ? '「이미지로 저장」을 누른 뒤 공유 창에서 「이미지 저장」을 고르면 사진 앱(갤러리)에 들어갑니다. 위 카드를 길게 눌러 「사진에 추가」를 눌러도 됩니다.'
          : '「이미지로 저장」을 누르면 공유 창이 열립니다 — 「이미지 저장」을 고르세요. 위 카드를 길게 눌러도 됩니다.';
      } else {
        hint.textContent = '「이미지로 저장」을 누르면 내려받기 폴더에 PNG 로 저장됩니다. 위 카드를 길게 눌러 저장할 수도 있습니다.';
      }
    }
  }

  /* --------------------------------------------------------------- 연결 */
  function wire() {
    var btn = el('btnNightCard');
    if (btn) btn.addEventListener('click', function () { open(); });
    var modal = el('nightCardModal');
    if (modal) {
      modal.addEventListener('click', function (e) {
        if (e.target.closest('[data-nc-close]')) close();
        if (e.target.closest('#ncSave')) save();
        if (e.target.closest('#ncShare')) share();
        if (e.target.closest('#ncCopy')) copy();
      });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wire);
  else wire();

  window.NightCard = {
    WIDTH: W, HEIGHT: H,
    build: build,
    data: data,
    open: open, close: close,
    save: save, share: share, copy: copy,
    prepare: prepare,
    canShare: canShareAny,
    isIOS: isIOS,
    fileName: fileName,
    subText: subText,
    isOpen: function () { return openState; },
    last: function () { return last; },
    lastLines: function () { return (last && last.lines) || []; }
  };
})();
