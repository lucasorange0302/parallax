#!/usr/bin/env python3
import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
CONTRAST = r"""(rootSel) => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const vis = document.querySelector(rootSel);
  if (!vis) return JSON.stringify([]);
  function baseOf(el) {
    let n = el, stack = [];
    while (n && n !== document.documentElement) {
      const cs = getComputedStyle(n); const c = parse(cs.backgroundColor);
      if (c && c.a > 0.02) stack.push(c);
      if (c && c.a >= 0.99) break;
      n = n.parentElement;
    }
    stack.reverse(); let base = {r: 6, g: 8, b: 14, a: 1}; stack.forEach(c => { base = mix(c, base); });
    return base;
  }
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue; seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); const fg = col.a < 1 ? mix(col, base) : col; const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700); const need = large ? 3.0 : 4.5;
    if (cr < need) out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 36), t: txt.slice(0, 34)});
  }
  return JSON.stringify(out);
}"""
EXTRA = r"""() => { const m = document.getElementById('moreMenu'); const out = {tiny: [], small: []};
  m.querySelectorAll('button,a,input,[role=button]').forEach(el => { if (el.closest('[hidden]')) return; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    if (r.height < 24 || r.width < 24) out.tiny.push({cls: (el.className||'').toString().slice(0,26), t: (el.innerText||el.getAttribute('aria-label')||'').trim().slice(0,18), w: Math.round(r.width), h: Math.round(r.height)}); });
  m.querySelectorAll('*').forEach(el => { if (el.closest('[hidden]') || el.closest('svg')) return; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const fs = parseFloat(getComputedStyle(el).fontSize); if (fs < 10.2 && el.children.length === 0 && (el.innerText||'').trim()) out.small.push({cls: (el.className||'').toString().slice(0,26), fs: Math.round(fs*100)/100, t: el.innerText.trim().slice(0,18)}); });
  return JSON.stringify(out); }"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for vp, mob in [((390,844), True), ((1280,800), False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ if (document.getElementById('tabMore').getClientRects().length) document.getElementById('tabMore').click(); else document.getElementById('btnMore').click(); }")
        pg.wait_for_timeout(500)
        for mode in ['normal', 'red']:
            pg.evaluate("m=>document.body.classList.toggle('red', m==='red')", mode); pg.wait_for_timeout(200)
            rows = sorted(json.loads(pg.evaluate(CONTRAST, '#moreMenu')), key=lambda x: x['cr'])
            print('== menu contrast', vp[0], mode, len(rows))
            for r in rows[:20]: print('   %.2f/%.1f %.1fpx .%s :: %s' % (r['cr'], r['need'], r['fs'], r['cls'], r['t']))
        print('extra', pg.evaluate(EXTRA))
        ctx.close()
    br.close()
