/* =========================================================================
   views.js — 앱형 화면 구조 (2026-11 · v3.150 통합 허브)
   · 라이브 하늘을 기본 화면으로, 나머지 기능은 각각 독립된 화면(view)으로 전환
   · v3.150 — 19개 화면을 11개로 묶었습니다.
       핵심 4   : #today #skymap #live #catalog
       통합 허브: #plan(일정·명소·준비) #board(게시판·내가 찍은 하늘)
                  #learn(학습관·가이드·용어·원리·기록관) #news(뉴스·자료관·공지)
       단독     : #lab #manual #mypage
     예전 해시(#calendar #sites #mysky #guide #glossary #science #records
     #spacearchive #notices …)는 그대로 살아 있고, 누르면 그 허브의 알맞은
     서브탭이 자동으로 열립니다. window.__views.go('mysky') 도 같은 길로 갑니다.
   · 화면을 벗어나면 라이브 하늘 캔버스·센서 루프를 멈추고, 돌아오면 재개
   ========================================================================= */
(function () {
  /* ── 11개 화면 ─────────────────────────────────────────────────────────── */
  var VIEWS = ['live', 'today', 'skymap', 'catalog', 'plan', 'board', 'learn', 'news', 'lab', 'manual', 'mypage'];
  var CORE = ['today', 'skymap', 'live', 'catalog'];
  var META = {
    live: ['🧭', '라이브 하늘', '지금 이 방향의 하늘'],
    today: ['🌙', '오늘 밤', '관측 지수 · 구름 · 행성'],
    skymap: ['🗺', '전천 지도', '하늘 전체 한 장'],
    catalog: ['🔭', '도감', '천체 13만 6천 · 별자리 88'],
    plan: ['🗓️', '관측 계획', '일정 · 명소 34곳 · 준비/기록'],
    board: ['💬', '커뮤니티', '공유 게시판 · 내가 찍은 하늘'],
    learn: ['🎓', '천문 학습관', '실험실 · 가이드 · 용어 · 원리'],
    news: ['📰', '우주 소식 · 자료', '뉴스 · 우주 자료관 · 공지'],
    lab: ['🧮', '촬영 · 광학 계산기', '노출 · 화각 · 배율 · 한계등급'],
    manual: ['📘', '사용 설명서', '기능 안내 · 버튼 조작 사전'],
    mypage: ['👤', '마이페이지', '내 계정 · 즐겨찾기 · 내 활동']
  };
  /* 통합 허브 — 화면 하나에 서브탭 여러 개 */
  var HUBS = {
    plan: ['calendar', 'sites', 'plan'],
    board: ['board', 'mysky'],
    learn: ['learn', 'guide', 'glossary', 'science', 'records'],
    news: ['news', 'spacearchive', 'notices']
  };
  /* 해시 하나 → (허브 화면, 서브탭). 모든 예전 해시를 그대로 받습니다. */
  var TAB = {
    today: { v: 'today', t: 'today' }, live: { v: 'live', t: 'live' },
    skymap: { v: 'skymap', t: 'skymap' }, catalog: { v: 'catalog', t: 'catalog' },
    constellations: { v: 'catalog', t: 'catalog' },
    calendar: { v: 'plan', t: 'calendar' }, sites: { v: 'plan', t: 'sites' }, plan: { v: 'plan', t: 'plan' },
    plan_: { v: 'plan', t: 'plan' },
    board: { v: 'board', t: 'board' }, mysky: { v: 'board', t: 'mysky' },
    learn: { v: 'learn', t: 'learn' }, guide: { v: 'learn', t: 'guide' }, glossary: { v: 'learn', t: 'glossary' },
    science: { v: 'learn', t: 'science' }, records: { v: 'learn', t: 'records' },
    news: { v: 'news', t: 'news' }, spacearchive: { v: 'news', t: 'spacearchive' },
    notices: { v: 'news', t: 'notices' }, changelog: { v: 'news', t: 'notices' }, updates: { v: 'news', t: 'notices' },
    lab: { v: 'lab', t: 'lab' }, manual: { v: 'manual', t: 'manual' }, mypage: { v: 'mypage', t: 'mypage' }
  };
  /* v3.157 — 남현님 「앱 첫페이지를 오늘밤으로 해줘」: 해시 없이 들어오면 「오늘 밤」부터.
     (예전에는 라이브 하늘이 첫 화면이라, 앱을 처음 연 사람이 별을 보기 전에 빈 하늘을 만났습니다) */
  var DEFAULT = 'today';
  /* v3.213 — 화면(서브탭)마다 브라우저 탭 제목과 화면 낭독기 알림에 쓸 짧은 이름.
     전에는 어느 화면이든 <title> 이 「PARALLAX — 모바일판」 그대로였습니다. */
  var LABELS = {
    today: '오늘 밤', live: '라이브 하늘', skymap: '전천 지도', catalog: '천체 도감',
    calendar: '관측 일정', sites: '관측 명소', plan: '준비 · 기록',
    board: '공유 게시판', mysky: '내가 찍은 하늘',
    learn: '천문 학습관', guide: '초보자 가이드', glossary: '용어사전', science: '관측 원리', records: '우주 기록관',
    news: '천문 뉴스', spacearchive: '우주 자료관', notices: '공지사항',
    lab: '촬영 · 광학 계산기', manual: '사용 설명서', mypage: '마이페이지'
  };
  var baseTitle = null;   // 첫 화면에서 지금 판의 <title> 을 기억합니다(「PARALLAX」 앞부분만 재사용)
  var booted = false;     // 첫 show(화면 열기)는 알리지 않습니다

  function sections() {
    return Array.prototype.slice.call(document.querySelectorAll('main > section[data-view]'));
  }
  /* v3.252 — 화면 안 한 절(#skyCalPanel·#krMapPanel 등)을 가리키는 해시도 그 절이 들어 있는
     화면·서브탭으로 엽니다. 전에는 해시 표에 없어 첫 진입 때는 첫 화면(「오늘 밤」)으로 갔고,
     해시가 바뀔 때는 허브 이름('plan')으로 풀려 다른 서브탭(「준비 · 기록」)이 열렸습니다. */
  function anchorRoute(hashKey) {
    if (!hashKey) return null;
    var el = null;
    try { el = document.getElementById(hashKey); } catch (e0) { return null; }
    if (!el || el.hasAttribute('data-view') || el.hasAttribute('data-panel')) return null;
    var sec = el.closest ? el.closest('main > section[data-view]') : null;
    if (!sec) return null;
    var pan = el.closest('[data-panel]');
    return { v: sec.getAttribute('data-view'), t: pan ? pan.getAttribute('data-panel') : sec.getAttribute('data-view') };
  }
  function resolve(hash) {
    var h = String(hash == null ? '' : hash).replace(/^#/, '');
    return TAB[h] || anchorRoute(h) || TAB[DEFAULT];
  }
  function sectionFor(name) {
    return document.querySelector('main > section[data-view="' + name + '"]');
  }
  function panelFor(name) {
    return document.querySelector('main [data-panel="' + name + '"]');
  }
  function panelsOf(hubEl) {
    return hubEl ? Array.prototype.slice.call(hubEl.querySelectorAll(':scope > [data-panel]')) : [];
  }

  var current = null;      // 화면(허브) 이름
  var currentKey = null;   // 지금 열려 있는 해시 키 (서브탭 포함)
  var historyOK = true;

  /* ── 화면 전환 스크롤 고정 (v3.82) ────────────────────────────────────────
     제보: "창을 막 넘길 때 가끔 화면이 아래에 최대한 내려가 있는 상태로 열려(주로 라이브뷰)".
     화면을 바꾸면 문서 높이가 확 줄거나(라이브 하늘 = 100dvh) 늘어나는데, iOS Safari 는 그
     리플로우가 끝난 뒤 scrollY 를 새 문서 높이에 맞춰 '다시 물려 버립니다'. 전환 직후 한 번
     scrollTo(0,0) 만 해 두면, 그 뒤 클램프가 덮어써서 맨 아래에 남습니다.
     그래서 같은 순간 + 다음 두 프레임 + 140ms 뒤에 한 번 더 0 으로 못박고,
     손으로 스크롤을 시작하면(touchstart·wheel·keydown) 즉시 포기합니다. */
  try { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; } catch (e) { }
  var topToken = 0, topTimer = 0;
  function scrollTopNow() {
    try { window.scrollTo({ top: 0, left: 0, behavior: 'auto' }); }
    catch (e) { try { window.scrollTo(0, 0); } catch (e2) { } }
    try { document.documentElement.scrollTop = 0; } catch (e) { }
    try { if (document.body) document.body.scrollTop = 0; } catch (e) { }
  }
  function userTookOver() {
    topToken++;
    if (topTimer) { clearTimeout(topTimer); topTimer = 0; }
  }
  ['touchstart', 'wheel', 'keydown'].forEach(function (t) {
    window.addEventListener(t, userTookOver, { passive: true });
  });
  function hardTop() {
    var token = ++topToken;
    var apply = function () { if (token === topToken) scrollTopNow(); };
    apply();
    if (typeof requestAnimationFrame === 'function') {
      requestAnimationFrame(function () {
        apply();
        requestAnimationFrame(apply);
      });
    }
    if (topTimer) clearTimeout(topTimer);
    topTimer = setTimeout(apply, 140);
  }

  function setActive(name) {
    var links = document.querySelectorAll('.main-nav .nav-link');
    Array.prototype.forEach.call(links, function (a) {
      var on = a.getAttribute('data-nav') === name;
      a.classList.toggle('is-active', on);
      if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    var side = document.querySelectorAll('.app-side [data-view]');
    Array.prototype.forEach.call(side, function (b) {
      var on = b.getAttribute('data-view') === name;
      b.classList.toggle('is-active', on);
      if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    var tabs = document.querySelectorAll('#tabBar [data-nav]');
    Array.prototype.forEach.call(tabs, function (t) {
      var on = t.getAttribute('data-nav') === name;
      t.classList.toggle('is-active', on);
      if (on) t.setAttribute('aria-current', 'page'); else t.removeAttribute('aria-current');
    });
    /* v3.150 — 하단 탭 바의 「더보기」는 나머지 화면(허브·계산기·설명서·마이페이지)의
       입구입니다. 그 화면에 있는 동안은 「더보기」를 켜진 모양으로 둡니다. */
    var moreTab = document.getElementById('tabMore');
    if (moreTab) moreTab.classList.toggle('is-active', CORE.indexOf(name) < 0);
  }

  /* 허브 서브탭 — 지금 탭만 aria-selected=true, 나머지 false */
  function setHubTabs(hubEl, tabKey) {
    /* 다른 허브에 남아 있는 선택 표시를 먼저 지웁니다. */
    Array.prototype.forEach.call(document.querySelectorAll('.hub-tab.is-active'), function (a) {
      a.classList.remove('is-active');
      a.setAttribute('aria-selected', 'false');
    });
    if (!hubEl) return;
    var row = hubEl.querySelector('.hub-tabs-in');
    var tabs = hubEl.querySelectorAll('.hub-tab');
    var activeTab = null;
    Array.prototype.forEach.call(tabs, function (a) {
      var on = a.getAttribute('data-hub-tab') === tabKey;
      a.classList.toggle('is-active', on);
      a.setAttribute('aria-selected', on ? 'true' : 'false');
      if (on) { a.setAttribute('tabindex', '0'); activeTab = a; }
      else a.setAttribute('tabindex', '-1');
    });
    /* v3.150 — 탭이 화면 밖(오른쪽)에 있으면 그 탭이 보이게만 가로로 밀어 줍니다.
       (세로 스크롤은 건드리지 않습니다 — 화면 전환은 늘 맨 위에서 시작합니다) */
    if (row && activeTab && row.scrollWidth - row.clientWidth > 2) {
      var rb = row.getBoundingClientRect(), tb = activeTab.getBoundingClientRect();
      if (tb.left < rb.left + 4 || tb.right > rb.right - 4) {
        var left = row.scrollLeft + (tb.left - rb.left) - 8;
        var reduce = false;
        try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e0) { }
        try {
          if (reduce) row.scrollLeft = left;
          else row.scrollTo({ left: left, behavior: 'smooth' });
        } catch (e1) { row.scrollLeft = left; }
      }
    }
    syncTabOverflow(hubEl);
  }

  /* 서브탭이 화면 폭을 넘칠 때만 오른쪽 흐림 힌트를 켭니다. */
  function syncTabOverflow(hubEl) {
    if (!hubEl) return;
    var row = hubEl.querySelector('.hub-tabs-in');
    if (!row) return;
    var over = row.scrollWidth - row.clientWidth > 2;
    row.classList.toggle('is-scroll', over);
  }

  /* 화면 안 앵커(#skyCalPanel 같은 한 절)로 내려갈 곳이 있으면 그 요소를 돌려줍니다.
     화면(section)·서브탭 패널 자체를 가리키는 해시는 앵커가 아닙니다 — 그건 '그 화면의 맨 위'입니다. */
  function anchorEl(hashKey) {
    if (!hashKey || TAB[hashKey]) return null;
    var el = document.getElementById(hashKey);
    if (!el || (el.getClientRects && !el.getClientRects().length)) return null;
    if (el.hasAttribute('data-view') || el.hasAttribute('data-panel')) return null;
    return el;
  }
  function scrollToAnchor(hashKey) {
    var el = anchorEl(hashKey);
    if (!el) return false;
    var head = document.getElementById('siteHeader');
    var off = head ? head.offsetHeight : 0;
    /* v3.252 — 허브의 붙박이 서브탭(.hub-tabs)이 위에 떠 있어, 그 안의 절로 내려갈 때는
       서브탭 높이도 빼야 절 제목이 서브탭에 가리지 않습니다. */
    var hub = el.closest ? el.closest('.hub') : null;
    var htabs = hub ? hub.querySelector('.hub-tabs') : null;
    if (htabs) off += htabs.offsetHeight;
    var top = Math.max(0, el.getBoundingClientRect().top + window.scrollY - off - 12);
    /* v3.252 — html 에 scroll-behavior:smooth 가 있어 behavior:'auto' 도 부드럽게 움직입니다.
       앵커 위치는 늦게 그려지는 내용(스크롤 고정)에 흔들리지 않게 즉시 맞춥니다. */
    try { window.scrollTo({ top: top, left: 0, behavior: 'instant' }); }
    catch (e0) { window.scrollTo({ top: top, left: 0, behavior: 'auto' }); }
    return true;
  }
  /* v3.252 — 첫 진입 딥링크에서 브라우저 기본 해시 스크롤 애니메이션과 뒤늦게 그려지는 내용이
     겹쳐 절이 붙박이 탭 밑으로 숨었습니다. 사용자가 손을 대기 전(topToken 이 그대로)까지
     몇 번 더 맞춥니다. touchstart·wheel·keydown 이면 userTookOver 가 취소합니다. */
  var anchorTimers = [];
  function settleAnchor(hashKey) {
    anchorTimers.forEach(function (t) { clearTimeout(t); });
    anchorTimers = [];
    var token = ++topToken;
    [120, 420, 900, 1600].forEach(function (ms) {
      anchorTimers.push(setTimeout(function () {
        if (token === topToken) scrollToAnchor(hashKey);
      }, ms));
    });
  }

  /* ── 화면 표시 ─────────────────────────────────────────────────────────── */
  function show(hashKey, push) {
    var r = resolve(hashKey);
    var list = sections();
    if (!list.length) return;
    var changed = r.v !== current || r.t !== currentKey;
    var hub = sectionFor(r.v);
    if (!hub) return;

    /* 1) 허브(화면) 하나만 보이게 */
    list.forEach(function (sec) {
      var on = sec.getAttribute('data-view') === r.v;
      sec.classList.toggle('is-active', on);
      sec.hidden = !on;
    });
    /* 2) 서브탭 패널은 **하나만** 보이게 — 다른 허브의 패널도 함께 닫습니다
          (허브를 옮겼다 돌아왔을 때 예전 탭이 같이 보이지 않도록) */
    var panels = panelsOf(hub);
    if (panels.length) {
      var want = null;
      for (var i = 0; i < panels.length; i++) {
        if (panels[i].getAttribute('data-panel') === r.t) { want = panels[i]; break; }
      }
      if (!want) want = panels[0];                    // 자료관을 못 만든 경우 등 — 첫 탭으로
      Array.prototype.forEach.call(document.querySelectorAll('main [data-panel]'), function (p) {
        var on = p === want;
        p.classList.toggle('is-active', on);
        p.hidden = !on;
      });
      r = { v: r.v, t: want.getAttribute('data-panel') };
    } else {
      /* 허브가 아닌 화면(계산기·설명서·마이페이지) — 허브 패널은 모두 닫아 둡니다. */
      Array.prototype.forEach.call(document.querySelectorAll('main [data-panel]'), function (p) {
        p.classList.remove('is-active');
        p.hidden = true;
      });
    }
    current = r.v;
    currentKey = r.t;
    document.documentElement.setAttribute('data-screen', r.v);
    document.body.setAttribute('data-screen', r.v);
    /* v3.115 — 화면이 바뀔 때마다 알립니다. 개발자 전용 창(dev.js)이 이 사건을
       받아 "어떤 화면이 실제로 쓰이는지"를 세션당 한 번 기록합니다. */
    try {
      /* v3.150 — name 은 **서브탭 이름**입니다(예: #sites → 'sites', #notices → 'notices').
         허브로 묶이기 전에 이 사건을 듣던 모듈(공지사항·명소 예보·달력)이 그대로 동작하고,
         개발자 통계도 예전처럼 화면 단위로 쌓입니다. 허브 이름은 view/hub 로 함께 넘깁니다. */
      document.dispatchEvent(new CustomEvent('parallax:view', {
        detail: { name: r.t, view: r.v, hub: r.v, tab: r.t }
      }));
    } catch (e0) { }
    setActive(r.v);
    setHubTabs(hub, r.t);
    /* v3.213 — 브라우저 탭·방문 기록에 지금 화면 이름을 보여 주고, 화면이 바뀌면
       화면 낭독기용 알림(#viewAnnounce)으로 한 번 읽어 줍니다. */
    var label = LABELS[r.t] || LABELS[r.v] || '';
    if (label) {
      try {
        if (baseTitle === null) baseTitle = (document.title || '').split(' — ')[0] || 'PARALLAX';
        var nextTitle = label + ' · ' + baseTitle;
        if (document.title !== nextTitle) document.title = nextTitle;
      } catch (eT) { }
      if (changed && booted) {
        try {
          var liveEl = document.getElementById('viewAnnounce');
          if (liveEl) liveEl.textContent = '「' + label + '」 화면';
        } catch (eA) { }
      }
    }

    /* 3) 앵커 이동 — 화면 안 한 절을 가리키는 해시만(서브탭 해시는 그 탭을 여는 것으로 끝)
       v3.252 — 화면이 바뀌는 경우에도 r.t(탭 키)가 아니라 해시의 절로 내려갑니다.
       (전에는 scrollToAnchor(r.t) 가 늘 null 이라 앵커로 들어와도 맨 위로만 갔습니다) */
    var anchorKey = (hashKey && !TAB[hashKey]) ? String(hashKey).replace(/^#/, '') : '';
    var anchored = false;
    if (changed) {
      anchored = anchorKey ? scrollToAnchor(anchorKey) : false;
      if (!anchored) hardTop();
    } else if (anchorKey) {
      anchored = scrollToAnchor(anchorKey);
      if (!anchored) hardTop();
    }

    if (window.LiveSky) {
      if (r.v === 'live') window.LiveSky.resume();
      else window.LiveSky.pause();
    }
    /* v3.87 — 마이페이지는 열 때마다 내 글·사진·댓글을 다시 받아옵니다. */
    if (r.v === 'mypage' && window.SkyMypage && window.SkyMypage.enter) window.SkyMypage.enter();
    if (push) {
      var key = r.t;
      /* v3.88 — 창(모달·서랍)이 열린 채로 화면을 옮기면, 그 창을 닫고
         방금 쌓아 둔 기록 칸을 새 화면이 그대로 이어받습니다(replaceState).
         쌓지 않고 push 하면 「뒤로」가 한 번 더 필요해집니다. */
      var reuse = false;
      try { if (window.SkyHist && window.SkyHist.takeForNav) reuse = window.SkyHist.takeForNav(); } catch (e0) { }
      try {
        /* v3.251 — 같은 화면을 다시 눌렀거나(바뀐 것이 없을 때) 첫 진입 해시가 빈 상태에서
           지금 화면 탭을 누른 경우에는 기록을 새로 쌓지 않고 지금 칸의 주소·상태만 바꿉니다.
           pushState 로 쌓으면 「뒤로 가기」가 같은 화면에 머물러 한 번 더 눌러야 했습니다. */
        if (reuse || !changed) history.replaceState({ view: r.v, tab: r.t }, '', '#' + key);
        else history.pushState({ view: r.v, tab: r.t }, '', '#' + key);
      } catch (e) { historyOK = false; try { location.hash = key; } catch (e2) { } }
    }
    // 화면 전환 뒤 도감 탭 등이 자기 크기를 다시 재도록
    window.dispatchEvent(new Event('resize'));
    if (anchored) settleAnchor(anchorKey);
    /* 높이가 바뀐 뒤(iOS 는 다음 프레임에 문서를 다시 물립니다) 앵커 위치를 한 번 더 맞춥니다. */
    if (anchored && typeof requestAnimationFrame === 'function') {
      requestAnimationFrame(function () { scrollToAnchor(String(hashKey).replace(/^#/, '')); });
    }
  }

  function go(id) {
    show(id, true);
  }
  /* v3.207 — ☰ 더보기 메뉴나 기능 찾기에서 키보드로 화면을 고르면, 닫힌 메뉴 항목에 초점이 남아
     body 로 떨어지던 것을 새 화면의 제목으로 옮깁니다(화면 낭독기가 새 화면 이름을 바로 읽음). */
  function focusHead() {
    var sec = current ? sectionFor(current) : null;
    if (!sec) return false;
    var h = sec.querySelector('.hub-panel.is-active .section-head h2') ||
            sec.querySelector('.section-head h2, .section-head h1, .hero-head h1') || sec;
    if (!h) return false;
    if (!h.hasAttribute('tabindex')) h.setAttribute('tabindex', '-1');
    try { h.focus({ preventScroll: true }); } catch (e1) { try { h.focus(); } catch (e2) { return false; } }
    return true;
  }
  /* v3.258 — 본문 안에서 다른 화면·서브탭으로 가는 링크(초보자 가이드 「오늘 밤」·「관측 로그」 등)를 누르면
     링크가 든 패널이 숨으며 초점이 BODY 로 떨어졌습니다 → 새 화면 제목으로 옮깁니다.
     (링크가 든 자리가 그대로 보이면 — 같은 화면 안 앵커 이동 — 손대지 않습니다) */
  function keepFocusAfterNav(link) {
    var af = document.activeElement;
    var lost = !af || af === document.body || (af.closest && !!af.closest('[hidden]')) ||
      (link && link.closest && !!link.closest('[hidden]'));
    if (lost) { try { focusHead(); } catch (e3) { } }
  }
  window.__views = {
    go: go,
    show: function (name) { show(name, false); },
    focusHead: focusHead,
    current: function () { return current; },
    tab: function () { return currentKey; },
    hubs: HUBS,
    tabMap: TAB
  };
  window.__VIEWS_MODE__ = true;

  /* ---------------------------------------------------------- 딥링크/뒤로 */
  function fromLocation(push) {
    var key = (location.hash || '').replace('#', '');
    show(key || null, push);
  }
  /* v3.88 — 뒤로 가기는 **열려 있는 창을 먼저 닫습니다**.
     SkyHist 가 창을 닫았으면(true) 화면 전환은 하지 않고 보던 화면을 그대로 둡니다. */
  window.addEventListener('popstate', function () {
    try { if (window.SkyHist && window.SkyHist.onPop && window.SkyHist.onPop()) return; } catch (e) { }
    var beforeKey = currentKey;
    fromLocation(false);
    /* v3.251 — 브라우저 「뒤로/앞으로 가기」로 화면(서브탭 포함)이 바뀌면, 초점이 방금 숨은 화면 안에 남아
       BODY 로 떨어졌습니다(다음 Tab 이 맨 위 「본문으로 건너뛰기」부터 시작 · 화면 낭독기 알림 없음).
       키보드로 화면을 고를 때(v3.207)처럼 새 화면 제목으로 초점을 옮깁니다. */
    if (currentKey !== beforeKey) {
      try { focusHead(); } catch (e0) { }
    }
  });
  window.addEventListener('hashchange', function () {
    var key = (location.hash || '').replace('#', '');
    if (!key) return;
    var r = TAB[key];
    if (r && (r.v !== current || r.t !== currentKey)) show(key, false);
    else if (!r) {
      /* 화면 안 한 절(#skyCalPanel 등)로 가는 해시 — 지금 화면 안이면 그리로 내려갑니다. */
      var el = document.getElementById(key);
      if (el) {
        var v = el.closest && el.closest('section[data-view]');
        /* v3.252 — 절 해시는 그 절이 든 서브탭까지 resolve(anchorRoute)가 찾도록 해시 그대로 엽니다. */
        if (v) show(key, false);
      }
    }
  });

  /* ------------------------------------------------------------- 클릭 가로채기 */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var target = a.getAttribute('href').slice(1);
    if (!target) return;
    // 화면 밖(다른 사이트) 링크는 그대로
    var known = !!TAB[target];
    var el = document.getElementById(target);
    if (!known && !el) return;
    /* v3.213 — 「본문으로 건너뛰기」: 예전에는 href="#today" 라서 다른 화면(예: 관측 일정)에서
       누르면 「오늘 밤」 화면으로 옮겨 갔습니다. 이제는 지금 화면을 그대로 두고
       현재 화면 제목(또는 <main id="mainContent">)으로 초점만 옮깁니다. */
    if (a.classList.contains('skip-link')) {
      e.preventDefault();
      e.stopPropagation();
      var okHead = false;
      try { okHead = focusHead(); } catch (e0) { }
      if (!okHead) {
        var mainEl = document.getElementById('mainContent');
        if (mainEl) { try { mainEl.focus({ preventScroll: true }); } catch (e1) { try { mainEl.focus(); } catch (e2) { } } }
      }
      scrollTopNow();
      return;
    }
    e.preventDefault();
    e.stopPropagation();
    if (known) {
      /* v3.207 — 메뉴 안 항목을 키보드(Enter)로 골랐으면 새 화면 제목으로 초점을 옮깁니다. */
      var fromMenuKb = (e.detail === 0) && document.activeElement && document.activeElement.closest &&
        !!document.activeElement.closest('#moreMenu');
      go(target);
      // 메뉴 닫기
      var menu = document.getElementById('moreMenu');
      if (menu && !menu.hidden) {
        menu.hidden = true;
        menu.classList.remove('is-closing');
        var btn = document.getElementById('btnMore');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }
      if (fromMenuKb) focusHead();
      /* v3.258 — 화면으로 가는 링크를 누르면 링크가 숨으며 초점 BODY → 새 화면 제목으로 */
      else keepFocusAfterNav(a);
    } else if (el) {
      var view = el.closest('section[data-view]');
      if (view) {
        /* 다른 서브탭 안의 절을 가리키면: 그 탭을 먼저 열고 그 자리로 내려갑니다.
           v3.252 — 절(#skyCalPanel 등)을 가리키면 해시 그대로 show 해 앵커로 내려가게 합니다. */
        var panel = el.closest('[data-panel]');
        var tabKey = panel ? panel.getAttribute('data-panel') : view.getAttribute('data-view');
        var isAnchor = !el.hasAttribute('data-view') && !el.hasAttribute('data-panel') && !TAB[target];
        show(isAnchor ? target : tabKey, true);
        /* v3.258 — 서브탭 패널 링크(가이드 「관측 로그」 → 준비·기록 등)도 같은 이유로 새 화면 제목으로 */
        keepFocusAfterNav(a);
      }
    }
  }, true);

  /* ------------------------------------------- 📘 사용 설명서 카드 (v3.96)
     설명서 안의 「우주 쿠키」는 그 자리에서 창을 열고,
     「더보기」 카드는 머리말의 ☰ 메뉴를 그대로 엽니다(메뉴는 SkyHist 가 기록을 맡습니다). */
  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    var m = e.target.closest('#manual [data-manual-more]');
    if (m) {
      e.preventDefault();
      /* app.js 의 「바깥을 누르면 메뉴 닫기」 감시가 **같은 클릭**을 보고 방금 연 메뉴를 닫아 버립니다.
         (설명서 카드는 메뉴 바깥 요소라서요.) 그래서 이 클릭은 여기서 멈춥니다. */
      e.stopImmediatePropagation();
      var b = document.getElementById('btnMore');
      if (b) b.click();
      return;
    }
    var act = e.target.closest('#manual [data-open]');
    if (!act) return;
    var k = act.getAttribute('data-open');
    /* v3.194 — 설명서 「더보기 주요 기능」의 「사용자 피드백」 줄도 그 자리에서 의견함을 엽니다. */
    if (k === 'feedback') {
      if (!window.Feedback) return;
      e.preventDefault();
      window.Feedback.open();
      return;
    }
    if (!window.SpaceUI) return;
    e.preventDefault();
    if (k === 'cookie') window.SpaceUI.openCookie();
  });

  /* ------------------------------------------------ 허브 서브탭 키보드 이동 */
  function wireHubTabs() {
    var tablists = document.querySelectorAll('.hub-tabs');
    Array.prototype.forEach.call(tablists, function (nav) {
      if (nav.dataset.wired) return;
      nav.dataset.wired = '1';
      Array.prototype.forEach.call(nav.querySelectorAll('.hub-tab'), function (a) {
        a.addEventListener('focus', function () {
          var row = nav.querySelector('.hub-tabs-in');
          if (!row || row.scrollWidth - row.clientWidth <= 2) return;
          var rb = row.getBoundingClientRect(), tb = a.getBoundingClientRect();
          if (tb.left < rb.left + 4 || tb.right > rb.right - 4) {
            try { row.scrollTo({ left: row.scrollLeft + (tb.left - rb.left) - 8, behavior: 'smooth' }); }
            catch (e0) { row.scrollLeft = row.scrollLeft + (tb.left - rb.left) - 8; }
          }
        });
      });
      nav.addEventListener('keydown', function (e) {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft' && e.key !== 'Home' && e.key !== 'End') return;
        var items = Array.prototype.slice.call(nav.querySelectorAll('.hub-tab'));
        var i = items.indexOf(document.activeElement);
        if (i < 0) return;
        e.preventDefault();
        if (e.key === 'Home') { items[0].focus(); return; }
        if (e.key === 'End') { items[items.length - 1].focus(); return; }
        items[(i + (e.key === 'ArrowRight' ? 1 : items.length - 1)) % items.length].focus();
      });
    });
  }

  /* --------------------------------------------------- 데스크톱 좌측 레일 */
  function buildSideRail() {
    if (document.querySelector('.app-side')) return;
    var side = document.createElement('aside');
    side.className = 'app-side';
    side.id = 'appSide';
    side.setAttribute('aria-label', '화면 목록');
    var html = '<p class="as-title">화면</p>';
    VIEWS.forEach(function (v) {
      html += '<button type="button" class="as-item" data-view="' + v + '">' +
        '<span class="as-ico" aria-hidden="true">' + META[v][0] + '</span>' +
        '<span class="as-txt"><b>' + META[v][1] + '</b><small>' + META[v][2] + '</small></span></button>';
    });
    /* v3.126 — 「화면」 목록에 이미 있는 자료관·내가 찍은 하늘·공유 게시판을 「바로 열기」에
       또 두어 「🛰🛰️ 자료관」처럼 이름표가 두 번 붙어 보였습니다. 겹치지 않는 도구만 남깁니다. */
    html += '<p class="as-title">바로 열기</p>' +
      '<button type="button" class="as-item as-quick" data-open="cookie"><span class="as-ico" aria-hidden="true">🍪</span><span class="as-txt"><b>우주 쿠키</b><small>오늘의 우주 사실</small></span></button>';
    side.innerHTML = html;
    var main = document.querySelector('main');
    main.parentNode.insertBefore(side, main);
    side.addEventListener('click', function (e) {
      var item = e.target.closest('[data-view]');
      if (item) { go(item.getAttribute('data-view')); return; }
      var q = e.target.closest('[data-open]');
      if (q) {
        var k = q.getAttribute('data-open');
        if (window.SpaceUI && k === 'cookie') SpaceUI.openCookie();
      }
    });
  }
  if (document.documentElement.getAttribute('data-layout') === 'desktop') buildSideRail();

  /* ------------------------------------------------- 라이브 하늘 조작 시트 */
  function wireLive() {
    var tools = document.getElementById('liveToolsBtn');
    var panel = document.querySelector('#live .live-panel');
    /* v3.88 — 조작 시트도 뒤로 가기 한 번에 닫힙니다(화면만 닫는 콜백). */
    function closeLiveControls(fromHistory) {
      /* v3.256 — ✕ 조작 닫기로 닫을 때 초점이 패널 안에 있으면 연 버튼(#liveToolsBtn)으로 돌려줍니다. */
      var hadFocus = !!(panel && panel.contains(document.activeElement));
      if (panel) panel.classList.remove('is-controls-open');
      if (tools) {
        tools.setAttribute('aria-expanded', 'false');
        tools.textContent = '⚙ 조작';
        if (hadFocus && fromHistory !== true) { try { tools.focus({ preventScroll: true }); } catch (e0) { try { tools.focus(); } catch (e1) { } } }
      }
      if (fromHistory !== true && window.SkyHist) window.SkyHist.dismiss('liveControls');
    }
    if (tools && panel && !tools.dataset.wired) {
      tools.dataset.wired = '1';
      tools.addEventListener('click', function (e) {
        e.stopPropagation();
        var open = panel.classList.toggle('is-controls-open');
        tools.setAttribute('aria-expanded', open ? 'true' : 'false');
        tools.textContent = open ? '✕ 닫기' : '⚙ 조작';
        if (window.SkyHist) {
          if (open) {
            /* 같은 자리를 쓰는 라이브 카드들은 접습니다. */
            try { if (window.SatSky && SatSky.closePanel) SatSky.closePanel(); } catch (e1) { }
            try { if (window.FovGuide && FovGuide.closeCard) FovGuide.closeCard(); } catch (e2) { }
            try { if (window.SkyLiveFav && SkyLiveFav.closeCard) SkyLiveFav.closeCard(); } catch (e3) { }
            try { if (window.OneulBam && OneulBam.liveTimeCard) OneulBam.liveTimeCard(false); } catch (e4) { }
            window.SkyHist.open('liveControls', closeLiveControls);
          } else {
            window.SkyHist.dismiss('liveControls');
          }
        }
      });
    }
    var ctrl = document.getElementById('liveControls');
    if (ctrl && !ctrl.querySelector('.lc-close')) {
      var close = document.createElement('button');
      close.type = 'button';
      close.className = 'lc-close';
      close.id = 'liveControlsClose';
      close.textContent = '✕ 조작 닫기';
      close.addEventListener('click', function () { closeLiveControls(); });
      ctrl.insertBefore(close, ctrl.firstChild);
    }
    var cal2 = document.getElementById('liveCalBtnQ');
    if (cal2 && !cal2.dataset.wired) {
      cal2.dataset.wired = '1';
      cal2.addEventListener('click', function (e) {
        e.stopPropagation();
        var b = document.getElementById('liveCalBtn');
        if (b) b.click();
      });
    }
    var chip = document.getElementById('liveSensorChip');
    if (chip && !chip.dataset.wired) {
      chip.dataset.wired = '1';
      chip.setAttribute('role', 'button');
      chip.setAttribute('tabindex', '0');
      chip.title = '탭하면 센서를 켜거나 끕니다';
      chip.addEventListener('click', function (e) {
        e.stopPropagation();
        var b = document.getElementById('liveSensorBtn');
        if (b) b.click();
      });
      chip.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); chip.click(); }
      });
    }
  }

  /* ------------------------------------ 하단 탭바 좌우 스와이프 (v3.121)
     남현님 요청 「하단 탭바 위에서만 스와이프로 오늘 밤↔지도↔라이브↔도감 전환」.
     · 탭바(#tabBar) 안에서 시작한 손가락만 받습니다 — 라이브 하늘 캔버스 드래그와 겹치지 않습니다.
     · 가로 이동이 46px을 넘고 세로보다 클 때만 전환, 그 아래는 평소 탭으로 동작합니다.
     · 탭바에는 스크롤할 내용이 없어 가로 이동 중 기본 스크롤만 막습니다. */
  function wireTabSwipe() {
    var bar = document.getElementById('tabBar');
    if (!bar || bar.dataset.swipe) return;
    bar.dataset.swipe = '1';
    var ORDER = ['today', 'skymap', 'live', 'catalog'];
    var sx = 0, sy = 0, active = false;
    function neighbor(dir) {
      var i = ORDER.indexOf(current);
      if (i < 0) i = dir > 0 ? 0 : ORDER.length - 1;
      else i = Math.max(0, Math.min(ORDER.length - 1, i + dir));
      var target = ORDER[i];
      if (target !== current) go(target);
    }
    bar.addEventListener('touchstart', function (e) {
      if (!e.touches || e.touches.length !== 1) { active = false; return; }
      sx = e.touches[0].clientX; sy = e.touches[0].clientY; active = true;
    }, { passive: true });
    bar.addEventListener('touchmove', function (e) {
      if (!active || !e.touches || e.touches.length !== 1) return;
      var dx = e.touches[0].clientX - sx, dy = e.touches[0].clientY - sy;
      if (Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) {
        bar.classList.add('is-swiping');
        if (e.cancelable) e.preventDefault();
      }
    }, { passive: false });
    bar.addEventListener('touchend', function (e) {
      bar.classList.remove('is-swiping');
      if (!active) return;
      active = false;
      var t = (e.changedTouches && e.changedTouches[0]) || null;
      if (!t) return;
      var dx = t.clientX - sx, dy = t.clientY - sy;
      if (Math.abs(dx) < 46 || Math.abs(dx) < Math.abs(dy) * 1.4) return;
      neighbor(dx < 0 ? 1 : -1);      // 왼쪽으로 밀면 다음 탭
    }, { passive: true });
    bar.addEventListener('touchcancel', function () { active = false; bar.classList.remove('is-swiping'); });
  }

  /* -------------------------------------- 머리말 높이 → 서브탭 붙박이 위치
     허브의 서브탭 줄(.hub-tabs)은 스크롤해도 머리말 바로 아래에 붙어 있게
     position: sticky; top: var(--headh) 를 씁니다. 머리말 높이는 판·글자 크기에
     따라 달라지므로 실제로 재어 넘깁니다(폰에서는 머리말이 거의 0 높이). */
  function syncHeadH() {
    var head = document.getElementById('siteHeader');
    var h = head ? Math.round(head.getBoundingClientRect().height) : 0;
    document.documentElement.style.setProperty('--headh', Math.max(0, h) + 'px');
  }

  /* ------------------------------------------------------------- 초기화 */
  function init() {
    /* space-ui.js 가 만든 자료관 섹션도 뉴스 허브의 서브탭 패널로 받아 줍니다.
       (script 순서상 space-ui 가 먼저 돌아 #spacearchive 는 이미 있습니다) */
    var sa = document.getElementById('spacearchive');
    if (sa) {
      if (!sa.getAttribute('data-panel')) sa.setAttribute('data-panel', 'spacearchive');
      if (!sa.classList.contains('hub-panel')) sa.classList.add('hub-panel');
      var newsHub = document.getElementById('hubNews');
      if (newsHub && sa.parentNode !== newsHub) newsHub.appendChild(sa);
    }
    /* 화면 후보를 다시 모아 숨김 상태 정리 — 허브 안의 서브탭도 같이 */
    var list = sections();
    list.forEach(function (s) { if (!s.classList.contains('is-active')) s.hidden = true; });
    Array.prototype.forEach.call(document.querySelectorAll('main [data-panel]'), function (p) {
      if (!p.classList.contains('is-active')) p.hidden = true;
    });
    document.documentElement.classList.add('has-views');
    /* v3.213 — 화면이 바뀌었을 때만 읽어 주는 조용한 알림 상자(화면에는 보이지 않음) */
    if (!document.getElementById('viewAnnounce')) {
      var live = document.createElement('div');
      live.id = 'viewAnnounce';
      live.className = 'sr-only';
      live.setAttribute('role', 'status');
      live.setAttribute('aria-live', 'polite');
      live.setAttribute('aria-atomic', 'true');
      document.body.appendChild(live);
    }
    wireLive();
    wireTabSwipe();
    wireHubTabs();
    syncHeadH();
    var key = (location.hash || '').replace('#', '');
    show(key || null, false);
    booted = true;
    window.addEventListener('resize', function () {
      syncHeadH();
      Array.prototype.forEach.call(document.querySelectorAll('.hub'), syncTabOverflow);
    });
    window.addEventListener('orientationchange', function () {
      setTimeout(function () {
        syncHeadH();
        Array.prototype.forEach.call(document.querySelectorAll('.hub'), syncTabOverflow);
      }, 220);
    });
    Array.prototype.forEach.call(document.querySelectorAll('.hub'), syncTabOverflow);
    document.addEventListener('visibilitychange', function () {
      if (!window.LiveSky) return;
      if (document.hidden) window.LiveSky.pause();
      else if (current === 'live') window.LiveSky.resume();
    });
  }


  /* v3.214 — 「맨 위로」 버튼 (#toTop)
     · 640px 넘게 내려 읽을 때만 .is-shown 으로 떠오릅니다(숨김은 visibility:hidden — 초점·낭독기에서 빠짐).
     · 누르면 맨 위로(모션 줄이기면 곧바로) + 초점은 지금 화면 제목으로 옮겨 키보드 흐름이 끊기지 않게.
     · 화면을 바꾸면 맨 위로 가므로(scroll→0) scroll 이벤트가 버튼을 다시 숨깁니다. */
  var toTopBtn = document.getElementById('toTop');
  if (toTopBtn) {
    var TOP_SHOW_Y = 640;
    var topRaf = 0;
    var syncToTop = function () {
      topRaf = 0;
      var y = window.pageYOffset || document.documentElement.scrollTop || 0;
      var show = y > TOP_SHOW_Y;
      if (show === toTopBtn.classList.contains('is-shown')) return;
      toTopBtn.classList.toggle('is-shown', show);
      if (show) { toTopBtn.removeAttribute('aria-hidden'); toTopBtn.removeAttribute('tabindex'); }
      else { toTopBtn.setAttribute('aria-hidden', 'true'); toTopBtn.setAttribute('tabindex', '-1'); }
    };
    window.addEventListener('scroll', function () {
      if (topRaf) return;
      topRaf = (window.requestAnimationFrame || function (f) { return setTimeout(f, 60); })(syncToTop);
    }, { passive: true });
    toTopBtn.setAttribute('aria-hidden', 'true');
    toTopBtn.setAttribute('tabindex', '-1');
    toTopBtn.addEventListener('click', function () {
      var reduce = false;
      try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e0) { }
      try { window.scrollTo({ top: 0, left: 0, behavior: reduce ? 'auto' : 'smooth' }); }
      catch (e1) { window.scrollTo(0, 0); }
      var ok = false;
      try { ok = focusHead(); } catch (e2) { }
      if (!ok) {
        var m = document.getElementById('mainContent');
        if (m) { try { m.focus({ preventScroll: true }); } catch (e3) { try { m.focus(); } catch (e4) { } } }
      }
    });
    syncToTop();
  }

  /* v3.218 — 스크롤을 내리면 머리말에 옅은 그림자가 깔려 본문과 층이 나뉩니다.
     모바일 판은 머리말이 접혀 있어(display:none) 아무 일도 없고, 맨 위(scrollY ≤ 8)에서는
     그림자를 걷습니다. toTop 과 같이 rAF 로 한 프레임에 한 번만 토글합니다. */
  var headEl = document.querySelector('.site-header');
  if (headEl) {
    var headRaf = 0;
    var syncHeadScroll = function () {
      headRaf = 0;
      var y = window.pageYOffset || document.documentElement.scrollTop || 0;
      headEl.classList.toggle('is-scrolled', y > 8);
    };
    window.addEventListener('scroll', function () {
      if (headRaf) return;
      headRaf = (window.requestAnimationFrame || function (f) { return setTimeout(f, 60); })(syncHeadScroll);
    }, { passive: true });
    syncHeadScroll();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); });
  } else {
    setTimeout(init, 0);
  }
})();
