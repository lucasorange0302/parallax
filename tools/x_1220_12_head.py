#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 후보 — 헤더(로고·주 메뉴·도구) 겹침/넘침을 폭별로."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
JS = r"""() => {
  const hdr = document.querySelector('header, .top-header, .app-header, #topHeader, .header') || document.querySelector('header');
  const nav = document.getElementById('mainNav');
  const out = {header: null, nav: [], tools: [], overlap: []};
  const rect = el => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; };
  if (hdr) out.header = {tag: hdr.tagName, cls: (hdr.className||'').toString().slice(0,40), r: rect(hdr), sw: hdr.scrollWidth, cw: hdr.clientWidth};
  if (nav) {
    out.navBox = {r: rect(nav), sw: nav.scrollWidth, cw: nav.clientWidth, disp: getComputedStyle(nav).display};
    nav.querySelectorAll('a, button').forEach(a => { const r = a.getBoundingClientRect(); out.nav.push({t: (a.innerText||'').trim().slice(0,12), r: [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)], vis: r.width>0}); });
  }
  // candidate tool containers: all buttons/links in top region (top < 120) not inside nav
  const tops = [...document.querySelectorAll('header *, .header-tools *, .top-actions *')].filter(e => {
    const r = e.getBoundingClientRect(); return r.top < 90 && r.height > 10 && r.width > 10 && !e.closest('#mainNav') && !e.closest('.brand, .logo'); });
  const seen = new Set();
  tops.forEach(e => { if (e.matches('button, a, select, input') && !seen.has(e)) { seen.add(e); const r = e.getBoundingClientRect(); if (r.width>4) out.tools.push({id:e.id||null, cls:(e.className||'').toString().slice(0,24), t:(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,14), r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}); } });
  // overlap between visible nav links and any header tool
  if (nav) nav.querySelectorAll('a, button').forEach(a => {
    const ra = a.getBoundingClientRect();
    if (ra.width < 2) return;
    [...document.querySelectorAll('header button, header a, header select, header input')].forEach(b => {
      if (b === a || b.closest('#mainNav') || a.contains(b) || b.contains(a)) return;
      const rb = b.getBoundingClientRect(); if (rb.width < 2 || rb.height < 2) return;
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 1 && oy > 1) out.overlap.push({nav:(a.innerText||'').trim().slice(0,10), tool:(b.id||b.className||'').toString().slice(0,24), ox: Math.round(ox), oy: Math.round(oy)});
    });
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(768, 1024, False), (900, 800, False), (1024, 768, False), (1100, 800, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        d = json.loads(pg.evaluate(JS))
        print('==== %dx%d layout=%s' % (w, h, pg.evaluate("document.documentElement.getAttribute('data-layout')")))
        print('  header', d.get('header'))
        print('  navBox', d.get('navBox'))
        for x in d['nav']:
            print('   nav', x)
        print('  tools', len(d['tools']))
        for x in d['tools'][:14]:
            print('   tool', x)
        print('  OVERLAP', d['overlap'][:10])
        ctx.close()
    br.close()
