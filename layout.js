/* =========================================================================
   layout.js — 모바일판(mobile.html) / 데스크톱판(desktop.html) 전용 동작
   · 지금 보고 있는 판을 표시하고, 한 번에 다른 판으로 옮겨 줍니다.
   · 직접 고른 판은 localStorage('ob-layout')에 기억되어 index.html이 그 판으로 보냅니다.
   ========================================================================= */
(function () {
  var html = document.documentElement;
  var mode = html.getAttribute('data-layout');
  if (mode !== 'mobile' && mode !== 'desktop') return;

  var META = {
    mobile: { label: '모바일판', icon: '📱', other: 'desktop', otherLabel: '데스크톱판', otherIcon: '🖥️' },
    desktop: { label: '데스크톱판', icon: '🖥️', other: 'mobile', otherLabel: '모바일판', otherIcon: '📱' }
  };
  var me = META[mode], them = META[me.other];

  function remember(page) {
    try { localStorage.setItem('ob-layout', page); } catch (e) { /* 사생활 보호 모드 등 */ }
  }
  function link(page) {
    return page + '.html' + (location.hash || '');
  }
  function go(page) {
    remember(page);
    location.href = link(page);
  }

  /* 1) 헤더에 판 전환 버튼 ------------------------------------------------ */
  var tools = document.querySelector('.header-tools');
  if (tools && !document.getElementById('btnVersion')) {
    var wrap = document.querySelector('.more-wrap');
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'icon-btn ver-btn';
    b.id = 'btnVersion';
    b.title = them.label + '으로 보기';
    b.setAttribute('aria-label', them.label + '으로 보기');
    var ico = me.other === 'desktop'
      ? '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="2.8" y="4" width="18.4" height="12.4" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M8.5 20h7M12 16.4V20" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
      : '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="7" y="2.4" width="10" height="19.2" rx="2.6" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M10.6 18.4h2.8" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';
    b.innerHTML = ico + '<span class="tool-label">' + them.label.replace('판', '') + '</span>';
    b.addEventListener('click', function () { go(me.other); });
    if (wrap && wrap.parentNode === tools) tools.insertBefore(b, wrap);
    else tools.appendChild(b);
  }

  /* 2) ☰ 더보기 메뉴 맨 위에 '화면 버전' -------------------------------- */
  var menu = document.getElementById('moreMenu');
  if (menu && !menu.querySelector('.more-version')) {
    var g = document.createElement('div');
    g.className = 'more-group more-version';
    g.setAttribute('role', 'group');
    g.setAttribute('aria-label', '화면 버전');
    /* v3.150 — 더보기 메뉴를 줄이면서, 판 고르기는 **한 줄 칩 셋**으로 접었습니다.
       (기능은 그대로: 누르면 그 판으로 이동 · 「현재」 표시 · 자동 선택은 저장값 지우기) */
    g.innerHTML =
      '<p class="more-title"><span aria-hidden="true">🖥️</span> 화면</p>' +
      '<div class="mv-row" role="group" aria-label="판 고르기">' +
      '<a href="' + link('mobile') + '" class="mv-chip' + (mode === 'mobile' ? ' is-now' : '') + '" role="menuitem" data-ver="mobile">' +
      '  <span aria-hidden="true">📱</span> 모바일' + (mode === 'mobile' ? '<span class="ver-now">현재</span>' : '') + '</a>' +
      '<a href="' + link('desktop') + '" class="mv-chip' + (mode === 'desktop' ? ' is-now' : '') + '" role="menuitem" data-ver="desktop">' +
      '  <span aria-hidden="true">🖥️</span> 데스크톱' + (mode === 'desktop' ? '<span class="ver-now">현재</span>' : '') + '</a>' +
      '<a href="index.html?view=auto" class="mv-chip" role="menuitem" data-ver="auto">' +
      '  <span aria-hidden="true">🔄</span> 자동</a>' +
      '</div>';
    /* v3.96 — 📘 사용 설명서(.more-group-lead)가 있으면 그 **바로 아래**에 둡니다.
       설명서를 메뉴 맨 위 첫 항목으로 두려는 것이니, 판 선택이 그 위를 막지 않게 합니다. */
    /* v3.150 — 판 고르기는 자주 쓰는 길이 아니므로 목차 아래쪽(앱 설치 앞)에 둡니다. */
    var pwa = menu.querySelector('.more-pwa');
    var dev = menu.querySelector('.more-account');
    if (pwa && pwa.parentNode === menu) menu.insertBefore(g, pwa);
    else if (dev && dev.parentNode === menu) menu.insertBefore(g, dev.nextSibling);
    else menu.appendChild(g);

    g.addEventListener('click', function (ev) {
      var a = ev.target.closest('[data-ver]');
      if (!a) return;
      if (a.getAttribute('data-ver') === 'auto') {
        try { localStorage.removeItem('ob-layout'); } catch (e) {}
      } else {
        remember(a.getAttribute('data-ver'));
      }
      a.href = a.getAttribute('data-ver') === 'auto'
        ? 'index.html?view=auto' + (location.hash || '')
        : link(a.getAttribute('data-ver'));
    });
  }

  /* 3) 푸터에 판 전환 ------------------------------------------------------ */
  var footer = document.querySelector('.footer-inner');
  if (footer && !footer.querySelector('.footer-version')) {
    var fv = document.createElement('div');
    fv.className = 'footer-version';
    fv.innerHTML =
      '<span class="fv-label">화면 버전</span>' +
      '<a href="' + link('mobile') + '"' + (mode === 'mobile' ? ' aria-current="page"' : '') + '>📱 모바일판</a>' +
      '<a href="' + link('desktop') + '"' + (mode === 'desktop' ? ' aria-current="page"' : '') + '>🖥️ 데스크톱판</a>' +
      '<a href="index.html?view=auto">🔄 자동 선택</a>';
    var note = footer.querySelector('.footer-note');
    footer.insertBefore(fv, note || null);
    fv.addEventListener('click', function (ev) {
      var a = ev.target.closest('a');
      if (!a || /view=auto/.test(a.getAttribute('href') || '')) return;
      var page = /mobile\.html/.test(a.getAttribute('href')) ? 'mobile' : 'desktop';
      remember(page);
      a.href = link(page);
    });
  }

  /* 4) 플로팅 독 — 아이콘만 남기는 데스크톱판에서도 이름이 보이게 ---------- */
  var dock = document.getElementById('spaceDock');
  if (dock) {
    Array.prototype.forEach.call(dock.querySelectorAll('.sd-btn'), function (btn) {
      var label = btn.getAttribute('aria-label') || '';
      if (label && !btn.title) btn.title = label;
    });
  }

  /* 7) 모바일 상단 바 제거 — 화면·공유 기능을 ☰ 더보기로 옴깁니다 ------- */
  if (mode === 'mobile' && menu && !menu.querySelector('.more-screen')) {
    var btnMoreM = document.getElementById('btnMore');
    var moreTabM = document.getElementById('tabMore');
    var scr = document.createElement('div');
    scr.className = 'more-screen';
    scr.setAttribute('role', 'group');
    scr.setAttribute('aria-label', '화면과 공유');
    /* v3.150 — 폰에서는 위쪽 머리말이 없어 레드라이트·글자 크기·공유가 여기에만 있습니다.
       세 줄을 차지하던 것을 **한 줄 버튼 넷**으로 접었습니다. */
    scr.innerHTML =
      '<div class="mq-row" role="group" aria-label="화면과 공유">' +
      '  <button type="button" class="mq-btn" data-trigger="btnRed" role="menuitemcheckbox" aria-checked="false" title="레드라이트 모드">' +
      '    <span aria-hidden="true">🔴</span> <b class="ms-red">레드</b></button>' +
      '  <button type="button" class="mq-btn" data-trigger="fsDown" aria-label="글자 작게" title="글자 작게">A−</button>' +
      '  <button type="button" class="mq-btn" data-trigger="fsUp" aria-label="글자 크게" title="글자 크게">A+</button>' +
      '  <button type="button" class="mq-btn" data-trigger="btnShareTop" role="menuitem" title="PARALLAX 공유 — QR 코드 · 링크 복사 · 공유 시트">' +
      '    <span aria-hidden="true">🔗</span> 공유</button>' +
      '</div>';
    /* 판 고르기(「화면」 묶음)가 있으면 그 안에 한 줄로 붙입니다 — 묶음을 하나로 줄입니다. */
    var vg = menu.querySelector('.more-version');
    if (vg) vg.appendChild(scr);
    else menu.insertBefore(scr, menu.children[1] || null);

    var syncRed = function () {
      var on = document.body.classList.contains('red');
      var lb = scr.querySelector('.ms-red');
      if (lb) lb.textContent = on ? '레드 ON' : '레드';
      var item = scr.querySelector('[data-trigger="btnRed"]');
      if (item) {
        item.setAttribute('aria-checked', on ? 'true' : 'false');
        item.classList.toggle('is-on', on);
        item.title = on ? '레드라이트 모드 끄기' : '레드라이트 모드 켜기';
      }
    };
    scr.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-trigger]');
      if (!b) return;
      var id = b.getAttribute('data-trigger');
      /* v3.167 — 남현님 아이폰 실기기 제보(2026-12-15 13:01): 이 버튼을 눌러도 아무 일도 보이지 않았습니다.
         전에는 숨은 머리말 「공유」(#btnShareTop)를 대신 눌러 **오늘 밤 플랜 글 복사**만 했는데,
         ① 아이폰 홈 화면 앱(PWA)에서는 클립보드 쓰기가 막혀 복사가 되지 않고
         ② 되더라도 안내 토스트가 하단 탭 바에 붙어 있어 무엇이 일어났는지 보이지 않았습니다.
         이제 위쪽 「🔗 패럴랙스 공유하기」와 **같은 공유 카드**(QR · 링크 복사 · 공유 시트)를 엽니다 —
         누르면 바로 화면에 창이 뜨므로 홈 화면 앱에서도 확실히 반응합니다. */
      if (id === 'btnShareTop' && window.OneulBam && window.OneulBam.shareCard) {
        if (btnMoreM) btnMoreM.setAttribute('aria-expanded', 'false');
        menu.hidden = true;
        if (moreTabM) moreTabM.setAttribute('aria-expanded', 'false');
        window.OneulBam.shareCard();
        syncRed();
        return;
      }
      var target = document.getElementById(id);
      if (target) target.click();
      if (id === 'btnRed' || id === 'btnShareTop') {
        if (btnMoreM) btnMoreM.setAttribute('aria-expanded', 'false');
        menu.hidden = true;
        if (moreTabM) moreTabM.setAttribute('aria-expanded', 'false');
      }
      syncRed();
    });
    syncRed();
    // 저장된 레드라이트 상태는 app.js가 화면 초기화 때 적용하므로, 로드가 끝난 뒤와
    // 레드 버튼을 누를 때마다 메뉴 문구를 실제 상태에 맞춥니다.
    window.addEventListener('load', function () { setTimeout(syncRed, 80); });
    document.addEventListener('click', function (ev) {
      if (ev.target && ev.target.closest && ev.target.closest('#btnRed')) setTimeout(syncRed, 0);
    }, true);
  }

  /* 8) 라이브 하늘 무대 높이 보정 ----------------------------------------
     무대 위에 첫 방문 지역 안내(높이가 글자 크기·줄바꿈에 따라 달라짐)가 떠 있으면
     그만큼 무대가 아래로 밀려 하단 ⚙ 조작·🎯 방향 맞추기 줄이 탭 바 뒤로 들어갑니다.
     무대가 실제로 시작하는 위치를 재어 CSS 변수 --live-top 으로 넘기면,
     layout-mobile.css 가 '화면 높이 - 탭 바 - 여유 - --live-top' 으로 높이를 잡아
     조작 버튼이 늘 탭 바 위로 올라옵니다.
     v3.161 — 데스크톱에서도 같은 값을 재어 씁니다. 1280×800 같은 노트북 화면에서
     무대가 68vh(542px)까지 커지며 아래로 83px 넘쳐, 확대/축소 열과 시간 도크를 보려면
     스크롤해야 했습니다. layout-desktop.css 가 '화면 높이 - --live-top - 여유'로
     높이를 제한해 하늘·조작·확대 열이 한 화면에 들어옵니다. */
  if (mode === 'mobile' || mode === 'desktop') {
    var syncLiveTop = function () {
      var stage = document.getElementById('liveStage');
      var sec = document.querySelector('main > section[data-view="live"]');
      if (!stage || !sec || sec.hidden) return;   // 다른 화면을 보는 중에는 잴 수 없습니다
      var top = Math.max(0, Math.round(stage.getBoundingClientRect().top + window.pageYOffset));
      document.documentElement.style.setProperty('--live-top', top + 'px');
    };
    var fv = document.getElementById('firstVisit');
    if (fv && window.MutationObserver) {
      new MutationObserver(syncLiveTop).observe(fv, { attributes: true, attributeFilter: ['hidden'] });
    }
    var fvWrap = document.querySelector('.first-visit-wrap');
    if (fvWrap && window.ResizeObserver) {
      try { new ResizeObserver(syncLiveTop).observe(fvWrap); } catch (e) { }
    }
    window.addEventListener('resize', function () {
      // 화면 전환(views.js)도 resize 를 쏩니다. 화면이 자리 잡는 동안 값이 조금씩 달라지므로
      // 즉시 → 다음 프레임 → 0.25초 뒤 한 번 더 재어 마지막 값을 씁니다.
      syncLiveTop();
      window.requestAnimationFrame(syncLiveTop);
      setTimeout(syncLiveTop, 250);
    });
    window.addEventListener('orientationchange', function () { setTimeout(syncLiveTop, 200); });
    window.addEventListener('load', function () { syncLiveTop(); setTimeout(syncLiveTop, 900); });
    /* 글자 크기(A− A+)를 바꾸면 히어로 높이가 달라집니다 — 그때도 다시 잽니다. */
    var fsb = document.querySelectorAll('[data-fontsize], #btnFsMinus, #btnFsPlus, #btnFsReset');
    Array.prototype.forEach.call(fsb, function (b2) {
      b2.addEventListener('click', function () { setTimeout(syncLiveTop, 60); setTimeout(syncLiveTop, 400); });
    });
    syncLiveTop();
  }

  /* 9) 가로로 넘치는 칩·탭 줄 — 끝 페이드 마감 ------------------------------
     좁은 화면에서 다음 칩이 글자 중간에서 뚝 끊겨 보이던 자리들을, 넘치는 줄에만
     오른쪽 끝 페이드를 붙여 「옆으로 더 있다」로 읽히게 합니다(styles.css).
     스크롤 위치에 따라 좌·우 페이드를 따로 켜고, 끝에 닿으면 그쪽은 꺼집니다. */
  (function () {
    /* v3.163 — 끝맺음이 없던 줄을 더했습니다: 밤하늘 달력의 날짜 줄(#ddayRailCal — 폰 1,308px·
       태블릿 960px 넘침), 도감 탭(.cat-tabs — 768 에서 128px 넘침), 데이터 표(.table-scroll). */
    var SEL = '#quickActions, #ddayRail, #ddayRailCal, .chip-row, .hub-tabs-in, .cat-tabs,\n      .learn-tabs, .lab-tabs, .tier-tabs, .site-regions, .main-nav, .ws-chips, .ltc-chips,\n      .table-scroll, .fov-presets, .ms-bar, .more-core';
    var rows = [];
    function refresh(el) {
      if (!el) return;
      var over = el.scrollWidth - el.clientWidth;
      var fade = over > 2;
      /* 페이드 폭은 남은 거리에 맞춰 줄입니다 — 10px 만 남았는데 26px 를 지우면
         아직 보이는 마지막 칩까지 흐려집니다. */
      var l = Math.max(0, Math.min(26, Math.round(el.scrollLeft)));
      var r = Math.max(0, Math.min(26, Math.round(over - el.scrollLeft)));
      el.style.setProperty('--fade-l', l + 'px');
      el.style.setProperty('--fade-r', r + 'px');
      if (el.classList.contains('is-hscroll') !== fade) el.classList.toggle('is-hscroll', fade);
      el.classList.toggle('is-faded-l', fade && l > 1);
      el.classList.toggle('is-faded-r', fade && r > 1);
    }
    function collect() {
      var list = document.querySelectorAll(SEL);
      Array.prototype.forEach.call(list, function (el) {
        if (el.getAttribute('data-edge') !== '1') {
          el.setAttribute('data-edge', '1');
          el.addEventListener('scroll', function () { refresh(el); }, { passive: true });
          if (window.MutationObserver) {
            try { new MutationObserver(function () { refresh(el); }).observe(el, { childList: true }); } catch (e) { }
          }
          if (window.ResizeObserver) {
            try { new ResizeObserver(function () { refresh(el); }).observe(el); } catch (e) { }
          }
        }
        refresh(el);
      });
      rows = Array.prototype.slice.call(list);
    }
    function collectSoon() {
      collect();
      window.requestAnimationFrame(collect);
      setTimeout(collect, 260);
      setTimeout(collect, 900);
    }
    window.addEventListener('load', collectSoon);
    window.addEventListener('resize', function () { setTimeout(collect, 80); });
    window.addEventListener('orientationchange', function () { setTimeout(collect, 220); });
    window.addEventListener('hashchange', function () { setTimeout(collect, 150); });
    document.addEventListener('parallax:view', function () { setTimeout(collect, 150); });
    if (document.readyState === 'complete') collectSoon(); else collect();
  })();

  /* 5) 인쇄할 때는 지금 판 이름을 남깁니다 -------------------------------- */
  document.body.setAttribute('data-version', me.label);

  /* 6) 하단 탭 바 — ☰ 더보기 연결 + 현재 섹션 강조 ------------------------- */
  var tabBar = document.getElementById('tabBar');
  if (tabBar) {
    var moreTab = document.getElementById('tabMore');
    var btnMore = document.getElementById('btnMore');
    if (moreTab && btnMore) {
      moreTab.addEventListener('click', function () { btnMore.click(); });
      // 메뉴가 열리고 닫힐 때 탭의 aria-expanded 도 함께 맞춥니다
      var syncMore = function () {
        moreTab.setAttribute('aria-expanded', btnMore.getAttribute('aria-expanded') === 'true' ? 'true' : 'false');
      };
      if (window.MutationObserver) {
        new MutationObserver(syncMore).observe(btnMore, { attributes: true, attributeFilter: ['aria-expanded'] });
      }
      syncMore();
    }
    var nav = document.getElementById('mainNav');
    var items = Array.prototype.slice.call(tabBar.querySelectorAll('[data-nav]'));
    var syncTabs = function () {
      var act = nav ? nav.querySelector('.nav-link.is-active') : null;
      var key = act ? act.getAttribute('data-nav') : null;
      items.forEach(function (it) { it.classList.toggle('is-active', it.getAttribute('data-nav') === key); });
      if (moreTab) moreTab.setAttribute('aria-expanded', btnMore && btnMore.getAttribute('aria-expanded') === 'true' ? 'true' : 'false');
    };
    if (nav && window.MutationObserver) {
      new MutationObserver(syncTabs).observe(nav, { subtree: true, attributes: true, attributeFilter: ['class'] });
    }
    window.addEventListener('hashchange', function () { setTimeout(syncTabs, 60); });
    syncTabs();
  }
})();
