/* =========================================================================
   notices.js — 📢 공지사항 · 업데이트 기록 (v3.129)
   -------------------------------------------------------------------------
   사이트가 처음 열린 2026-11-26부터 지금까지의 업데이트를 **버전별로** 보여 줍니다.
   자료는 `data-notices.js` (README.md 의 업데이트 절에서 tools/make_notices.py 가 만듭니다).

   · 최신이 맨 위, 최신 카드에 「최신」 배지
   · 카드를 누르면 그 판에서 무엇이 달라졌는지 불릿으로 펼쳐집니다(한 번에 하나만).
   · 검색(버전 · 날짜 · 낱말)과 거르개(전체 / 최근 7일 / v3.100 이후 / 초기)로 좁힙니다.
   · 레드라이트 모드는 사이트 공통 색변수를 그대로 씁니다.
   ========================================================================= */
window.SkyNotices = (function () {
  'use strict';

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  var ST = { filter: 'all', q: '', open: null, built: false };

  function data() {
    var d = window.PARALLAX_NOTICES || { items: [] };
    return d.items || [];
  }

  function verNum(v) {
    var p = String(v || '').split('.');
    return (parseInt(p[0], 10) || 0) * 1000 + (parseInt(p[1], 10) || 0);
  }

  function label(it) {
    if (it.v) return 'v' + it.v;
    if (it.n) return '업데이트 ' + it.n;
    return '초기';
  }

  function dateText(d) {
    if (!d) return '';
    return d.slice(0, 4) + '.' + d.slice(5, 7) + '.' + d.slice(8, 10);
  }

  function todayStr() {
    var d = new Date(Date.now() + 9 * 3600 * 1000);
    return d.toISOString().slice(0, 10);
  }

  function shiftDays(str, n) {
    var t = Date.parse(str + 'T00:00:00Z');
    return new Date(t + n * 86400000).toISOString().slice(0, 10);
  }

  var FILTERS = [
    { id: 'all', name: '전체' },
    { id: 'recent', name: '최근 7일' },
    { id: 'v100', name: 'v3.100 이후' },
    { id: 'early', name: '초기 (11월)' }
  ];

  function pass(it, newest) {
    var q = ST.q.trim().toLowerCase();
    if (ST.filter === 'recent') {
      var from = shiftDays(todayStr(), -6);
      if (it.date < from) return false;
    } else if (ST.filter === 'v100') {
      if (!it.v || verNum(it.v) < verNum('3.100')) return false;
    } else if (ST.filter === 'early') {
      if (it.date > '2026-11-29') return false;
    }
    if (!q) return true;
    var hay = [label(it), it.v, it.n, it.date, dateText(it.date), it.title]
      .concat(it.points || []).join(' ').toLowerCase();
    return hay.indexOf(q) >= 0;
  }

  function cardHtml(it, isNewest, i) {
    var open = ST.open === i;
    var pts = it.points || [];
    /* 검색 중에는 왜 걸렸는지 보이도록 요점을 접지 않고 다 보여 줍니다. */
    var shown = (open || ST.q.trim()) ? pts : pts.slice(0, 2);
    var more = pts.length > 2;
    /* v3.212 — 펼침 버튼·카드와 요점 목록을 aria-controls 로 잇습니다. */
    var ptsId = 'ntPts-' + i;
    /* v3.239 — 카드 <article role="button" tabindex="0"> 는 role 이 허용되지 않고(axe aria-allowed-role)
       안쪽 「자세히」 버튼과 겹쳐 중첩 조작 요소(nested-interactive)로 잡혔습니다.
       카드는 누를 수 있는 상자로 두고, 제목이 진짜 <button class="nt-open"> 이며 ::after 로 카드 전체를 덮습니다. */
    return '<article class="nt-card' + (isNewest ? ' is-latest' : '') + (open ? ' is-open' : '') +
      '" data-i="' + i + '">' +
      '<div class="nt-card-head">' +
      '<span class="nt-ver">' + esc(label(it)) + '</span>' +
      (isNewest ? '<span class="nt-badge">최신</span>' : '') +
      '<time class="nt-date" datetime="' + esc(it.date) + '">' + esc(dateText(it.date)) + '</time>' +
      '</div>' +
      '<h3 class="nt-title"><button class="nt-open" type="button" aria-expanded="' + open + '" aria-controls="' + ptsId + '">' + esc(it.title) + '</button></h3>' +
      (shown.length ? '<ul class="nt-pts" id="' + ptsId + '">' + shown.map(function (p) {
        return '<li>' + esc(p) + '</li>';
      }).join('') + '</ul>' : '') +
      (more || pts.length > 2 ? '<button class="nt-more" type="button" aria-expanded="' + open + '" aria-controls="' + ptsId + '">' +
        (open ? '접기' : '자세히 (' + pts.length + ')') + '</button>' : '') +
      '</article>';
  }

  function render() {
    var box = $('#ntList');
    if (!box) return;
    var items = data();
    var newest = 0;
    var rows = [];
    items.forEach(function (it, i) {
      if (pass(it, i === 0)) rows.push({ it: it, i: i });
    });
    $('#ntStats').innerHTML = rows.length === items.length
      ? '<b>' + items.length + '</b>번의 업데이트 · ' + esc(dateText(items[items.length - 1].date)) +
        '~' + esc(dateText(items[0].date)) + ' · 지금 <b>' + esc(label(items[0])) + '</b>'
      : '<b>' + rows.length + '</b>건 / 전체 ' + items.length + '건';
    if (!rows.length) {
      box.innerHTML = '<p class="nt-empty">찾는 기록이 없습니다 — 다른 낱말이나 거르개로 찾아보세요.</p>';
      return;
    }
    box.innerHTML = rows.map(function (r) { return cardHtml(r.it, r.i === newest, r.i); }).join('');
    $$('#ntList .nt-card').forEach(function (card) {
      var i = Number(card.getAttribute('data-i'));
      var openBtn = card.querySelector('.nt-more');
      function toggle() {
        /* v3.212 — 다시 그리면 초점이 BODY 로 떨어지던 것 → 누른 자리(버튼이면 같은 버튼,
           카드면 카드)에 초점을 되돌려 키보드 사용자가 자리를 잃지 않게 합니다. */
        var had = document.activeElement;
        var wasIn = !!(had && (had === card || card.contains(had)));
        var wasBtn = !!(had && had.classList && had.classList.contains('nt-more'));
        ST.open = ST.open === i ? null : i;
        render();
        var again = $('#ntList .nt-card[data-i="' + i + '"]');
        if (again) {
          if (wasIn) {
            var target = (wasBtn && again.querySelector('.nt-more')) || again;
            if (target === again) target = again.querySelector('.nt-open') || again;   // v3.239 — 카드 대신 제목 버튼
            try { target.focus({ preventScroll: true }); } catch (e1) { try { target.focus(); } catch (e2) { /* ignore */ } }
          }
          again.scrollIntoView({ block: 'nearest' });
        }
      }
      card.addEventListener('click', function (ev) {
        if (ev.target.closest && ev.target.closest('a')) return;
        toggle();
      });
      /* v3.239 — 카드는 role/tabindex 를 두지 않고, 제목(.nt-open)이 진짜 버튼으로 Enter·Space 를 받습니다. */
      if (openBtn) openBtn.addEventListener('click', function (ev) { ev.stopPropagation(); toggle(); });
    });
  }

  function wire() {
    if (ST.built) return;
    ST.built = true;
    var bar = $('#ntFilters');
    if (bar) {
      bar.innerHTML = FILTERS.map(function (f) {
        return '<button class="nt-chip' + (f.id === ST.filter ? ' is-on' : '') + '" type="button" data-nt="' +
          f.id + '" aria-pressed="' + (f.id === ST.filter) + '">' + f.name + '</button>';
      }).join('');
      bar.addEventListener('click', function (e) {
        var b = e.target.closest('[data-nt]');
        if (!b) return;
        ST.filter = b.getAttribute('data-nt');
        $$('#ntFilters .nt-chip').forEach(function (x) {
          var on = x === b;
          x.classList.toggle('is-on', on);
          x.setAttribute('aria-pressed', String(on));
        });
        render();
      });
    }
    var q = $('#ntQuery');
    if (q) {
      var t = 0;
      q.addEventListener('input', function () {
        clearTimeout(t);
        t = setTimeout(function () { ST.q = q.value || ''; render(); }, 140);
      });
    }
  }

  function open() {
    wire();
    render();
  }

  document.addEventListener('parallax:view', function (e) {
    if (e && e.detail && e.detail.name === 'notices') open();
  });
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      wire();
      if (location.hash.replace(/^#/, '') === 'notices' || location.hash === '#changelog') open();
    });
  } else {
    wire();
    if (location.hash.replace(/^#/, '') === 'notices' || location.hash === '#changelog') open();
  }

  return { open: open, render: render, state: ST };
})();
