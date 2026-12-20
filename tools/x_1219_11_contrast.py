#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 대비 정밀 탐색 — opacity 사슬 반영 · 그라디언트 글자/버튼 제외."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  function baseOf(el) {
    let n = el, stack = [];
    while (n && n !== document.documentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none' && /gradient/.test(cs.backgroundImage)) return null;
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0.02) stack.push(c);
      if (c && c.a >= 0.99) break;
      n = n.parentElement;
    }
    stack.reverse(); let base = {r: 6, g: 8, b: 14, a: 1}; stack.forEach(c => { base = mix(c, base); });
    return base;
  }
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    if (el.closest('button:disabled, [aria-hidden="true"]')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue;
    seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); if (!base) continue;
    const eff = {r: col.r, g: col.g, b: col.b, a: col.a * op};
    const fg = eff.a < 1 ? mix(eff, base) : eff;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need - 0.02) out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, fw,
      op: Math.round(op * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 40), tag: el.tagName,
      color: cs.color, bg: `rgb(${Math.round(base.r)},${Math.round(base.g)},${Math.round(base.b)})`, t: txt.slice(0, 34)});
  }
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if BASE else T.local_server()
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for mode in ['normal', 'red']:
            pg.evaluate("m => document.body.classList.toggle('red', m === 'red')", mode)
            pg.wait_for_timeout(200)
            agg = {}
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(620)
                for r in json.loads(pg.evaluate(JS)):
                    k = (r['cls'], r['t'][:14], r['cr'], r['color'])
                    if k not in agg: agg[k] = {**r, 'st': [st]}
                    elif st not in agg[k]['st']: agg[k]['st'].append(st)
            rows = sorted(agg.values(), key=lambda x: x['cr'])
            print('\nCONTRAST %dx%d %s — AA 미달 묶음 %d' % (w, h, mode, len(rows)), flush=True)
            for r in rows[:40]:
                print('   %.2f/%.1f %.1fpx op%.2f .%s [%s] %s :: %s' % (r['cr'], r['need'], r['fs'], r['op'], r['cls'], ','.join(r['st'][:3]), r['bg'], r['t']), flush=True)
        ctx.close()
    if srv: srv.shutdown()
    br.close()
