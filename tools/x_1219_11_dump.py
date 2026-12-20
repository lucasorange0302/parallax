#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 탐색 — 20화면 글자 덤프 + 외톨이 줄·작은 글자·조작 영역·표기 패턴."""
import json, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/v3200'); OUT.mkdir(parents=True, exist_ok=True)

TEXT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '';
  // visible text only
  const parts = [];
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walk.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (el.matches('option')) continue;
    parts.push(t);
  }
  return parts.join('\n');
}"""

SMALL = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({tiny: [], smalltap: [], orphan: []});
  const tiny = [], smalltap = [], orphan = [];
  const seen = new Set();
  const walk = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walk.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen.add(el);
    const fs = parseFloat(cs.fontSize);
    if (fs < 11) tiny.push({fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 24)});
  }
  vis.querySelectorAll('button, a[href], [role=button], summary, select, input, textarea').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (r.height < 30 || r.width < 30) {
      const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').replace(/\s+/g, ' ').trim().slice(0, 22);
      if (!el.closest('.cc-scores') && !el.closest('.cookie-float') && !el.matches('.sr-only') && el.type !== 'range' && el.type !== 'checkbox' && el.type !== 'radio')
        smalltap.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 28), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, t, id: el.id});
    }
  });
  return JSON.stringify({tiny: tiny.slice(0, 40), nTiny: tiny.length, smalltap: smalltap.slice(0, 40), nSmall: smalltap.length});
}"""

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
    if (txt.length > 140) continue;
    const range = document.createRange();
    const lines = []; let prevTop = null;
    for (let i = 0; i < txt.length; i++) {
      range.setStart(node, i); range.setEnd(node, i + 1);
      const b = range.getBoundingClientRect(); if (!b.width && !b.height) continue;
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

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if REMOTE else T.local_server()
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg_tiny, agg_small, agg_orph = {}, {}, {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
            txt = pg.evaluate(TEXT)
            (OUT / ('%s_%d.txt' % (st, w))).write_text(txt, encoding='utf-8')
            d = json.loads(pg.evaluate(SMALL))
            for x in d.get('tiny', []):
                agg_tiny.setdefault((x['cls'], x['t']), {**x, 'st': st})
            for x in d.get('smalltap', []):
                agg_small.setdefault((x['tag'], x['cls'], x['t'], x['w'], x['h']), {**x, 'st': st})
            for o in json.loads(pg.evaluate(ORPHAN)):
                agg_orph.setdefault((o['cls'], o['last'], o['full'][:24]), {**o, 'st': st})
        print('\n=== %dx%d ===' % (w, h))
        print('-- tiny(<11px) %d' % len(agg_tiny))
        for v in list(agg_tiny.values())[:30]:
            print('   [%s] %.1fpx .%s %r' % (v['st'], v['fs'], v['cls'], v['t']))
        print('-- smalltap(<30px) %d' % len(agg_small))
        for v in list(agg_small.values())[:50]:
            print('   [%s] %s .%s %sx%s %r' % (v['st'], v['tag'], v['cls'], v['w'], v['h'], v['t']))
        print('-- orphan %d' % len(agg_orph))
        for v in list(agg_orph.values())[:40]:
            print('   [%s] .%s (%d줄 w%d) last=%r full=%r' % (v['st'], v['cls'], v['lines'], v['w'], v['last'], v['full']))
        ctx.close()
    if srv: srv.shutdown()
    br.close()
