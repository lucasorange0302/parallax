#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.227 debug — overflow inside containers at 390/768/1280."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3227')

INFO = r"""() => {
  const res = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const vw = innerWidth;
  for (const el of vis.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && cs.overflowX !== 'auto' && cs.overflowX !== 'scroll') {
      const kids = [...el.children].map(c => { const r = c.getBoundingClientRect(); const p = el.getBoundingClientRect();
        return {cls: String(c.className || c.tagName).slice(0,24), l: Math.round(r.left - p.left), w: Math.round(r.width), sw: c.scrollWidth}; });
      const rr = el.getBoundingClientRect();
      const over = kids.filter(k => k.l + k.w > el.clientWidth + 2).slice(0, 5);
      res.push({cls: String(el.className || el.tagName).slice(0,26), id: el.id, sw: el.scrollWidth, cw: el.clientWidth,
        ovx: cs.overflowX, left: Math.round(rr.left), right: Math.round(rr.right), vw,
        text: (el.innerText || '').replace(/\s+/g, ' ').slice(0, 40), kids: kids.slice(0, 8), over});
    }
  }
  return JSON.stringify(res);
}"""

CALC = r"""() => {
  const q = s => [...document.querySelectorAll(s)];
  const out = {};
  const t = document.querySelector('#tonightTargets');
  if (t && t.getClientRects().length) {
    out.targets = {sw: t.scrollWidth, cw: t.clientWidth, kids: [...t.children].map(c => {
      const r = c.getBoundingClientRect(); const cs = getComputedStyle(c);
      return {cls: String(c.className).slice(0,26), w: Math.round(r.width), sw: c.scrollWidth, minw: cs.minWidth, ws: cs.whiteSpace,
        txt: (c.innerText||'').replace(/\s+/g,' ').slice(0,40), html: c.innerHTML.slice(0,120)}; }).slice(0,6)};
  }
  const p = document.querySelector('#today .panel');
  if (p && p.getClientRects().length) out.panel = {sw: p.scrollWidth, cw: p.clientWidth};
  const lf = document.querySelector('.log-form');
  if (lf && lf.getClientRects().length) {
    out.logform = {sw: lf.scrollWidth, cw: lf.clientWidth, pad: getComputedStyle(lf).padding,
      rows: [...lf.children].map(c => ({cls: String(c.className).slice(0,26), sw: c.scrollWidth, cw: c.clientWidth, w: Math.round(c.getBoundingClientRect().width), minw: getComputedStyle(c).minWidth}))};
  }
  const tk = document.querySelector('.lf-scale-ticks');
  if (tk && tk.getClientRects().length) {
    const r = tk.getBoundingClientRect(); const p2 = tk.parentElement.getBoundingClientRect();
    out.ticks = {w: Math.round(r.width), sw: tk.scrollWidth, cw: tk.clientWidth, parent: Math.round(p2.width),
      kids: [...tk.children].slice(0,8).map(k => { const kr = k.getBoundingClientRect(); return {t: k.textContent, l: Math.round(kr.left - r.left), w: Math.round(kr.width), pos: getComputedStyle(k).position}; }),
      first: tk.firstElementChild ? getComputedStyle(tk.firstElementChild).cssText.slice(0,120) : ''};
  }
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        for st in ('today', 'plan', 'records'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(1200 if st != 'today' else 1800)
            info = json.loads(pg.evaluate(INFO))
            print('==', w, st, json.dumps(info, ensure_ascii=False)[:1800], flush=True)
        pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(1500)
        print('-- CALC', w, pg.evaluate(CALC)[:1600], flush=True)
        pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(1200)
        print('-- CALC', w, pg.evaluate(CALC)[:1600], flush=True)
        ctx.close()
    br.close()
