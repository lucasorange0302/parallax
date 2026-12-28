/* =========================================================================
   PARALLAX v3.265 — 대표 도감 벌크 청크 로더 (수기 작성 · 정적)
   · data-catalog-bulk.js 의 경량 색인(PARALLAX_BULK_INDEX)을 D.catalog 객체로 풀어
     시작 시점에 대표 도감 전체를 동기로 준비합니다(카드·검색·필터·정렬은 색인만으로 동작).
   · 설명문(관측 포인트·과학 배경·촬영 팁·찾는 방법·장비별 보기·자료 출처 등)은
     분류별 청크 JSON(assets/data/rep/*.json)으로 지연 로딩해 해당 객체에 채워 넣습니다.
   · 단일 파일판(패럴랙스지도.html)은 build.py 가 청크를 window.PARALLAX_BULK_CHUNKS 로
     인라인하므로 네트워크 없이 같은 API 로 즉시 준비됩니다.
   · 쓰는 곳: app.js openObject() → ParallaxBulk.ensureObject(id) / ucWatchCatalog() → ensureAll()
   ========================================================================= */
(function () {
  'use strict';
  var IDX = window.PARALLAX_BULK_INDEX;
  var META = window.PARALLAX_BULK_META;
  var D = window.SKY_DATA;

  var api = {
    available: !!(IDX && IDX.rows && D),
    meta: META || null,
    count: (META && META.count) || (IDX && IDX.rows ? IDX.rows.length : 0),
    chunks: (META && META.chunks) ? META.chunks.slice() : [],
    base: (META && META.base) || 'assets/data/rep/'
  };

  if (!api.available) {
    /* 색인이 없으면(옛 캐시 등) 아무 일도 하지 않는 안전한 빈 API */
    api.isReady = function () { return true; };
    api.loadedCount = function () { return 0; };
    api.chunkState = function () { return { loaded: 0, total: 0, done: true }; };
    api.needs = function () { return false; };
    api.ensureAll = function () { return Promise.resolve(true); };
    api.ensureChunk = function () { return Promise.resolve(true); };
    api.ensureObject = function () { return Promise.resolve(true); };
    window.ParallaxBulk = api;
    return;
  }

  var cols = IDX.cols, rows = IDX.rows;
  var iExoH = cols.indexOf('exoHost'), iExoM = cols.indexOf('exoHostMag'), iExoP = cols.indexOf('exoPeriod');
  var iC = cols.indexOf('c');

  var objs = [];                    /* 색인 행 순서와 같은 객체 배열 */
  var byId = Object.create(null);   /* id → 객체 */
  var chunkOf = Object.create(null); /* id → chunk id */
  var chunkObjs = Object.create(null); /* chunk id → [객체...] (색인 순서) */
  var loaded = Object.create(null);  /* chunk id → true */
  var loading = Object.create(null); /* chunk id → Promise */
  var totalChunks = api.chunks.length;
  var loadedChunks = 0;
  var totalObjs = rows.length;
  var gotObjs = 0;
  var allPromise = null;

  function def(o, k, v) {
    try { Object.defineProperty(o, k, { value: v, writable: true, configurable: true, enumerable: false }); }
    catch (e) { o[k] = v; }
  }

  function decode(r) {
    var o = {};
    for (var i = 0; i < cols.length; i++) {
      var k = cols[i], v = r[i];
      if (v === null || v === undefined) continue;
      if (k === 'c' || k === 'exoHost' || k === 'exoHostMag' || k === 'exoPeriod') continue;
      o[k] = v;
    }
    if (r[iExoH] !== null && r[iExoH] !== undefined) {
      o.exo = { host: r[iExoH], hostMag: r[iExoM], period: r[iExoP] };
    }
    return o;
  }

  (function build() {
    var have = Object.create(null);
    (D.catalog || []).forEach(function (o) { have[o.id] = 1; });
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i];
      var o = decode(r);
      var cid = r[iC];
      if (!chunkObjs[cid]) chunkObjs[cid] = [];
      objs.push(o);
      byId[o.id] = o;
      chunkOf[o.id] = cid;
      chunkObjs[cid].push(o);
      def(o, '__chunk', cid);
      if (!have[o.id]) { D.catalog.push(o); have[o.id] = 1; }
    }
  })();

  function applyChunk(id, data) {
    var list = chunkObjs[id];
    var rrows = (data && data.rows) || [];
    var rcols = (data && data.cols) || [];
    if (!list) return 0;
    var n = Math.min(list.length, rrows.length);
    for (var i = 0; i < n; i++) {
      var o = list[i], row = rrows[i];
      for (var j = 0; j < rcols.length; j++) {
        var k = rcols[j], v = row[j];
        if (k === 'views') {
          if (v) o.views = { naked: v[0], bino: v[1], scope: v[2], photo: v[3] };
        } else if (k === 'exoRest') {
          if (v) {
            var ex = o.exo || {};
            for (var kk in v) { if (Object.prototype.hasOwnProperty.call(v, kk) && v[kk] !== undefined) ex[kk] = v[kk]; }
            o.exo = ex;
          }
        } else if (v !== undefined) {
          o[k] = v;
        }
      }
      if (!o.__rich) { def(o, '__rich', true); gotObjs++; }
    }
    return n;
  }

  function fire(id) {
    var detail = {
      chunk: id || null, loaded: loadedChunks, total: totalChunks,
      objects: gotObjs, totalObjects: totalObjs, ready: loadedChunks >= totalChunks
    };
    try { document.dispatchEvent(new CustomEvent('parallax:bulk', { detail: detail })); } catch (e) { }
  }

  function fetchJSON(url) {
    return new Promise(function (resolve, reject) {
      if (!window.fetch) { reject(new Error('no fetch')); return; }
      fetch(url).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      }).then(resolve).catch(reject);
    });
  }

  function inlineChunk(id) {
    var inl = window.PARALLAX_BULK_CHUNKS;
    return (inl && inl[id]) ? inl[id] : null;
  }

  /* 단일 파일판 — build.py 가 청크를 window.PARALLAX_BULK_CHUNKS 로 인라인해 두므로
     네트워크 없이 여기서 전부 채워 시작합니다(옛 판과 같이 처음부터 완전한 상태). */
  (function applyInline() {
    var inl = window.PARALLAX_BULK_CHUNKS;
    if (!inl) return;
    for (var id in chunkObjs) {
      if (!Object.prototype.hasOwnProperty.call(chunkObjs, id)) continue;
      if (inl[id] && !loaded[id]) {
        applyChunk(id, inl[id]);
        loaded[id] = true; loadedChunks++;
      }
    }
  })();

  api.ensureChunk = function (id) {
    if (!chunkObjs[id] || loaded[id]) return Promise.resolve(true);
    if (loading[id]) return loading[id];
    var inl = inlineChunk(id);
    if (inl) {
      applyChunk(id, inl);
      loaded[id] = true; loadedChunks++;
      fire(id);
      return Promise.resolve(true);
    }
    loading[id] = fetchJSON(api.base + id + '.json').then(function (data) {
      applyChunk(id, data);
      loaded[id] = true; loadedChunks++;
      delete loading[id];
      fire(id);
      return true;
    }).catch(function (e) {
      delete loading[id];
      return false;   /* 실패해도 색인만으로 카드·검색은 계속 동작합니다 */
    });
    return loading[id];
  };

  api.ensureAll = function () {
    if (loadedChunks >= totalChunks) return Promise.resolve(true);
    if (allPromise) return allPromise;
    var ids = Object.keys(chunkObjs);
    /* 먼저 보이는 분류(외계행성·항성·심우주…) 순서대로 병렬 요청 — 청크는 id 순서로 정의돼 있습니다 */
    var seq = api.chunks.map(function (c) { return c.id; }).filter(function (id) { return !!chunkObjs[id]; });
    ids.forEach(function (id) { if (seq.indexOf(id) < 0) seq.push(id); });
    allPromise = Promise.all(seq.map(function (id) { return api.ensureChunk(id); })).then(function () {
      allPromise = null;
      fire(null);
      return loadedChunks >= totalChunks;
    });
    return allPromise;
  };

  api.ensureObject = function (id) {
    var cid = chunkOf[id];
    if (!cid || loaded[cid]) return Promise.resolve(true);
    return api.ensureChunk(cid);
  };

  api.needs = function (id) { return !!(chunkOf[id] && !loaded[chunkOf[id]]); };
  api.isReady = function () { return loadedChunks >= totalChunks; };
  api.loadedCount = function () { return gotObjs; };
  api.totalCount = function () { return totalObjs; };
  api.chunkState = function (id) {
    if (id) return { id: id, loaded: !!loaded[id], loading: !!loading[id], n: (chunkObjs[id] || []).length };
    return { loaded: loadedChunks, total: totalChunks, done: loadedChunks >= totalChunks,
             objects: gotObjs, totalObjects: totalObjs, loadedIds: Object.keys(loaded) };
  };
  api.chunkOf = function (id) { return chunkOf[id] || null; };
  api.objectsOfChunk = function (id) { return (chunkObjs[id] || []).slice(); };
  api.indexObject = function (id) { return byId[id] || null; };

  window.ParallaxBulk = api;
})();
