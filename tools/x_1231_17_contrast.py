#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 contrast 20 screens + accessible-name audit (before/after)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3231')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

CONTRAST = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const low = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (!vis.some(v => v.contains(el))) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (el.closest('[hidden]')) continue;
    if (el.closest('.grad')) continue;
    if (el.closest('.btn-primary')) continue;   // gradient background — measured separately
    const fs = parseFloat(cs.fontSize), fw = parseInt(cs.fontWeight, 10) || 400;
    const col = parse(cs.color); if (!col) continue;
    const bg = bgOf(el); const fg = col.a < 1 ? mix(col, bg) : col;
    const cr = ratio(fg, bg);
    const large = fs >= 18.66 || (fs >= 14 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need - 0.02) low.push({t: t.slice(0, 26), cr: +cr.toFixed(2), cls: (el.className || '').toString().slice(0, 30)});
  }
  return JSON.stringify(low);
}"""

A11Y = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('button, a[href], input, select, [role="button"], [tabindex]')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const name = (el.getAttribute('aria-label') || el.getAttribute('title') || el.getAttribute('placeholder') || (el.innerText || '').trim() || el.value || '').trim();
    if (!name) out.push({tag: el.tagName, type: el.type || '', id: el.id, cls: String(el.className || '').slice(0, 30)});
  }
  return JSON.stringify(out.slice(0, 12));
}"""

res = {'contrast': {}, 'a11y': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for red in (False, True):
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ''
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'catalog', 'sites', 'spacearchive', 'news', 'learn') else 1000)
            lows = json.loads(pg.evaluate(CONTRAST))
            if lows:
                res['contrast'].setdefault('red' if red else 'normal', {})[st] = lows
                print('contrast', 'red' if red else 'normal', st, len(lows), json.dumps(lows[:4], ensure_ascii=False)[:400], flush=True)
        ctx.close()
    # a11y names at 390 & 1280
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live', 'catalog', 'sites', 'spacearchive', 'news', 'learn') else 950)
            r = json.loads(pg.evaluate(A11Y))
            if r:
                res['a11y'].setdefault('%d:%s' % (w, st), r)
                print('a11y', w, st, len(r), json.dumps(r[:3], ensure_ascii=False)[:300], flush=True)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT / ('contrast_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== contrast', TAG, {k: sum(len(v) for v in d.values()) for k, d in res['contrast'].items()}, 'a11y unnamed', sum(len(v) for v in res['a11y'].values()))
