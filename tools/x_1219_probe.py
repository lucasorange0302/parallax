#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.196 사전 실측 — 외톨이 줄 · 작은 조작 영역 · 작은 글자 · 제목 위계 (20화면, 360·390·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

ORPHAN = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let node; const seen = new Set();
  while ((node = walk.nextNode())) {
    const txt = (node.nodeValue || '').trim(); if (txt.length < 2) continue;
    const el = node.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('canvas')) continue;
    if (/^(SCRIPT|STYLE|OPTION|TEXTAREA|INPUT|SELECT)$/.test(el.tagName)) continue;
    const r = el.getBoundingClientRect(); if (r.width < 20 || r.height < 10) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (cs.webkitLineClamp && cs.webkitLineClamp !== 'none') continue;
    // measure lines by Range over all text of element
    const range = document.createRange(); range.selectNodeContents(el);
    const rects = [...range.getClientRects()].filter(b => b.width > 1 && b.height > 1);
    if (!rects.length) continue;
    const tops = [];
    rects.forEach(b => { const k = Math.round(b.top / 3); if (!tops.length || Math.abs(tops[tops.length - 1].y - k) > 0) tops.push({y: k, texts: []}); });
    // simpler: split full innerText lines via Range per character for this text node
    if (txt.length > 120) continue;
    const lines = []; let prevTop = null;
    for (let i = 0; i < txt.length; i++) {
      range.setStart(node, i); range.setEnd(node, i + 1);
      const b = range.getBoundingClientRect();
      if (prevTop === null || Math.abs(b.top - prevTop) > 2) { lines.push(''); prevTop = b.top; }
      lines[lines.length - 1] += txt[i];
    }
    if (lines.length < 2) continue;
    const last = (lines[lines.length - 1] || '').trim();
    const cl = last.replace(/[\s.,!?…·→」）)]/g, '');
    if (last.length <= 3 || cl.length <= 2) {
      seen.add(el);
      out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 34), lines: lines.length,
        last, full: txt.slice(0, 60), w: Math.round(r.width)});
    }
  }
  return JSON.stringify(out);
}"""

TAP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({small: [], tinyfont: []});
  const small = [];
  vis.querySelectorAll('button, a[href], [role="button"], summary, select, input').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (r.height < 30 || r.width < 30) {
      const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').replace(/\s+/g, ' ').trim().slice(0, 22);
      if (!el.closest('.cc-scores') && !el.closest('.cookie-float') && !el.matches('.sr-only')) small.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, t});
    }
  });
  const tinyfont = [];
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let n; const seen = new Set();
  while ((n = walk.nextNode())) {
    const txt = (n.nodeValue || '').trim(); if (!txt) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 10.2) { seen.add(el); tinyfont.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 26), t: txt.slice(0, 20)}); }
  }
  return JSON.stringify({small, tinyfont});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w_, h_, mob in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w_, h_), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        orphans, taps, tiny = {}, {}, {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650)
            for o in json.loads(pg.evaluate(ORPHAN)):
                k = (o['cls'], o['last'], o['full'][:26])
                orphans.setdefault(k, {**o, 'st': st})
            d = json.loads(pg.evaluate(TAP))
            for s in d['small']:
                k = (s['cls'], s['t'])
                taps.setdefault(k, {**s, 'st': st})
            for s in d['tinyfont']:
                k = (s['cls'], s['t'])
                tiny.setdefault(k, {**s, 'st': st})
        print('\n=== %dx%d ===' % (w_, h_))
        print('-- 외톨이 줄 후보 %d' % len(orphans))
        for k, o in orphans.items():
            print('   [%s] .%s (%d줄, w%d) last=%r full=%r' % (o['st'], o['cls'], o['lines'], o['w'], o['last'], o['full']))
        print('-- 작은 조작(30px 미만) %d' % len(taps))
        agg = {}
        for s in taps.values():
            key = (s['tag'], s['cls'], s['w'], s['h'], s['t'])
            agg.setdefault(key, [])
            agg[key].append(s['st'])
        for k, v in sorted(agg.items(), key=lambda kv: (kv[0][1], kv[0][2]))[:80]:
            print('   %s .%s %sx%s %r ×%d' % (k[0], k[1], k[2], k[3], k[4], len(v)))
        print('-- 10.2px 미만 글자 %d' % len(tiny))
        for k, s in tiny.items():
            print('   %.2fpx .%s [%s] %r' % (s['fs'], s['cls'], s['st'], s['t']))
        ctx.close()
    br.close(); srv.shutdown()
