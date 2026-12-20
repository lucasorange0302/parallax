#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.196 사전 실측 — 20화면 × 390·1280, 일반·레드라이트 글자 대비(WCAG AA) 전수."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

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
      if (cs.opacity !== '' && +cs.opacity < 0.9) { /* opacity lowers contrast; note only */ }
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
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue;
    seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el);
    const fg = col.a < 1 ? mix(col, base) : col;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need) {
      out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, fw, op: Math.round(op*100)/100,
        cls: (el.className || el.tagName).toString().slice(0, 36), tag: el.tagName,
        t: txt.slice(0, 34), color: cs.color});
    }
  }
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w_, h_, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w_, h_), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for mode in ['normal', 'red']:
            pg.evaluate("m => { document.body.classList.toggle('red', m === 'red'); }", mode)
            pg.wait_for_timeout(200)
            agg = {}
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(650)
                rows = json.loads(pg.evaluate(JS))
                for r in rows:
                    key = (r['cls'], r['t'][:16], r['color'], r['fs'])
                    if key not in agg:
                        agg[key] = {**r, 'states': [st]}
                    else:
                        agg[key]['states'].append(st)
            print('== %dx%d %s — AA 미달 묶음 %d' % (w_, h_, mode, len(agg)))
            for k, r in sorted(agg.items(), key=lambda kv: kv[1]['cr']):
                print('   %.2f/%.1f %.1fpx %s [%s] %s :: %s' % (r['cr'], r['need'], r['fs'], r['cls'], r['color'], ','.join(r['states'][:4]), r['t']))
        ctx.close()
    br.close(); srv.shutdown()
