#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.163 점검용 — 글자 대비·작은 글자·작은 터치 표적 측정"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = (sys.argv[2].split(',') if len(sys.argv) > 2 else
          ['today', 'live', 'skymap', 'catalog', 'learn', 'sites', 'plan', 'board', 'mysky',
           'news', 'notices', 'mypage', 'manual', 'guide', 'glossary', 'science', 'records',
           'spacearchive', 'calendar', 'lab'])
W = int(sys.argv[3]) if len(sys.argv) > 3 else 390

PROBE = r"""() => {
  function lum(c) {
    const m = c.match(/[\d.]+/g); if (!m) return null;
    const a = m.slice(0, 3).map(v => parseFloat(v) / 255);
    const al = m.length > 3 ? parseFloat(m[3]) : 1;
    if (al < 0.5) return null;
    const f = a2 => a2 <= 0.03928 ? a2 / 12.92 : Math.pow((a2 + 0.055) / 1.055, 2.4);
    return 0.2126 * f(a[0]) + 0.7152 * f(a[1]) + 0.0722 * f(a[2]);
  }
  function bgOf(el) {
    for (let p = el; p; p = p.parentElement) {
      const cs = getComputedStyle(p);
      const l = lum(cs.backgroundColor);
      if (l !== null && cs.backgroundColor !== 'rgba(0, 0, 0, 0)') return l;
    }
    return 0.01;
  }
  function contrast(el) {
    const cs = getComputedStyle(el);
    const fg = lum(cs.color); const bg = bgOf(el);
    if (fg === null) return null;
    const a = (Math.max(fg, bg) + 0.05) / (Math.min(fg, bg) + 0.05);
    return Math.round(a * 100) / 100;
  }
  const low = [], tiny = [], small = [];
  const seen = new Set();
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (el.children.length && !Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const txt = (el.textContent || '').trim();
    if (!txt) return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.opacity === '0') return;
    if (r.bottom < 0 || r.top > 2400) return;
    const fs = parseFloat(cs.fontSize);
    const key = txt.slice(0, 24) + '|' + fs + '|' + cs.color;
    if (seen.has(key)) return; seen.add(key);
    const c = contrast(el);
    if (c !== null && c < 4.5 && fs < 19) low.push({t: txt.slice(0, 40), c: c, fs: fs, cls: (el.className || '').toString().slice(0, 40)});
    if (fs < 11.5) tiny.push({t: txt.slice(0, 40), fs: fs, cls: (el.className || '').toString().slice(0, 40)});
  });
  document.querySelectorAll('section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a, section[data-view]:not([hidden]) select, section[data-view]:not([hidden]) input, section[data-view]:not([hidden]) summary').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (r.bottom < 0 || r.top > 2000) return;
    if (getComputedStyle(el).display === 'inline') return;
    if (r.height < 32 || r.width < 26) small.push({t: (el.textContent || el.getAttribute('aria-label') || el.id || '').trim().slice(0, 34),
      w: Math.round(r.width), h: Math.round(r.height), id: el.id, cls: (el.className || '').toString().slice(0, 40)});
  });
  return {low: low.slice(0, 40), tiny: tiny.slice(0, 20), small: small.slice(0, 40),
          count: {low: low.length, tiny: tiny.length, small: small.length}};
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                   viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        allsum = {}
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1600 if v in ('live', 'skymap', 'sites', 'spacearchive') else 900)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(300)
            d = pg.evaluate(PROBE)
            allsum[v] = d['count']
            print('==', v, json.dumps(d['count'], ensure_ascii=False))
            for k in ('low', 'tiny', 'small'):
                for it in d[k][:8]:
                    print('  ', k, json.dumps(it, ensure_ascii=False))
        print('TOTAL', json.dumps(allsum, ensure_ascii=False))
        if errs:
            print('ERR', errs[:3])
        br.close()
finally:
    if srv:
        srv.shutdown()
