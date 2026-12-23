#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""하위 탭·details·모달까지 넓힌 정밀 스캔 — 넘침·잘림(overflow hidden/clip)·글자 겹침(Range)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV=None
if ARG=='local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3236')

CLIPSCAN = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  if (!vis.length) return '[]';
  const root = vis[0];
  const out = [];
  // 1) scrollWidth > clientWidth on overflow hidden/clip elements (text cut)
  for (const el of root.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    if (el.closest('details:not([open])')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') continue;
    if ((cs.overflowX === 'hidden' || cs.overflowX === 'clip') && el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 2) {
      // skip line-clamped blocks (intended)
      if (cs.webkitLineClamp && cs.webkitLineClamp !== 'none') continue;
      if (el.closest('svg')) continue;
      const leaf = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      const inter = el.matches('button, a, input, select, summary, [role="button"]') || el.querySelector('button, a[href], input, select');
      if (!leaf && !inter) continue;
      out.push({k:'cut', cls: String(el.className || el.tagName).slice(0,30), tag: el.tagName,
        t: (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g,' ').slice(0,40),
        sw: el.scrollWidth, cw: el.clientWidth, w: Math.round(r.width), h: Math.round(r.height)});
    }
  }
  // 2) clipped by ancestor overflow hidden/clip horizontally (not scrollable)
  for (const el of root.querySelectorAll('*')) {
    if (el.closest('[hidden]') || el.closest('details:not([open])') || el.closest('svg')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    let a = el.parentElement, clip = null;
    while (a && a !== document.body) {
      const acs = getComputedStyle(a);
      if (acs.overflowX === 'hidden' || acs.overflowX === 'clip') { clip = a; break; }
      if (acs.overflowX === 'auto' || acs.overflowX === 'scroll') { clip = null; break; }
      a = a.parentElement;
    }
    if (!clip) continue;
    if (clip.closest('svg')) continue;
    const ccs = getComputedStyle(clip);
    if (ccs.webkitLineClamp && ccs.webkitLineClamp !== 'none') continue;
    const cr = clip.getBoundingClientRect();
    const overR = r.right - cr.right, overL = cr.left - r.left;
    if (overR > 1.5 || overL > 1.5) {
      const isLeafText = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      const interactive = el.matches('button, a, input, select, summary, [role="button"]') || el.querySelector('button, a[href], input, select');
      if (!isLeafText && !interactive) continue;
      if (clip.classList.contains('sr-only') || clip.classList.contains('visually-hidden') || /clip/.test(ccs.clipPath)) continue;
      out.push({k:'clip', cls: String(el.className || el.tagName).slice(0,30), tag: el.tagName,
        t: (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g,' ').slice(0,34),
        w: Math.round(r.width), overR: Math.round(overR), overL: Math.round(overL), clipCls: String(clip.className || clip.tagName).slice(0,24)});
    }
  }
  // 3) text overlap via Range rects (skip line-clamp)
  const leaves = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (el.closest('[hidden]') || el.closest('details:not([open])') || el.closest('svg')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (el.closest('.sr-only, .visually-hidden, [aria-hidden="true"]')) continue;
    // skip text inside line-clamped element
    let lc = el, skip = false, depth = 0;
    while (lc && lc !== root && depth < 6) { const lcs = getComputedStyle(lc); if (lcs.webkitLineClamp && lcs.webkitLineClamp !== 'none') { skip = true; break; } lc = lc.parentElement; depth++; }
    if (skip) continue;
    const rg = document.createRange(); rg.selectNodeContents(node);
    const rects = [...rg.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    if (!rects.length) continue;
    leaves.push({el, t, rects});
  }
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j];
    if (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el)) continue;
    let hit = null;
    for (const ra of a.rects) for (const rb of b.rects) {
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 2.5 && oy > 2.5 && ox * oy > 0.3 * Math.min(ra.width * ra.height, rb.width * rb.height)) { hit = {ox: Math.round(ox), oy: Math.round(oy)}; break; }
      if (hit) break;
    }
    if (hit) out.push({k:'ovl', a: a.t.slice(0,16), b: b.t.slice(0,16), ...hit, ac: String(a.el.className || a.el.tagName).slice(0,26), bc: String(b.el.className || b.el.tagName).slice(0,26)});
  }
  return JSON.stringify(out.slice(0, 50));
}"""
OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

def scan(pg, label, res, w):
    ov = pg.evaluate(OVER)
    r = json.loads(pg.evaluate(CLIPSCAN))
    if ov or r:
        res['%d:%s' % (w, label)] = {'over': ov, 'items': r}
        print(w, label, 'over', ov, len(r), json.dumps(r[:5], ensure_ascii=False)[:700], flush=True)

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        def go(st, wait=750):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(wait)
        for st in ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
            go(st, 650 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 950)
            scan(pg, st, res, w)
        # catalog subtabs
        go('catalog', 900)
        for t in ('const','deep','quiz'):
            pg.evaluate("(t)=>{ const b=document.querySelector('[data-cat-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
            pg.wait_for_timeout(700); scan(pg, 'catalog:'+t, res, w)
        # learn subtabs + details open
        go('learn', 900)
        for t in ('curriculum','qna','history','lab'):
            pg.evaluate("(t)=>{ const b=document.querySelector('[data-learn-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
            pg.wait_for_timeout(800)
            pg.evaluate("()=>{ document.querySelectorAll('#learn details').forEach(d=>d.open=true); }")
            pg.wait_for_timeout(250)
            scan(pg, 'learn:'+t, res, w)
        # lab tabs + details
        go('lab', 900)
        for t in ('exposure','optics','magnitude'):
            pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d=>d.open=true); }", t)
            pg.wait_for_timeout(700); scan(pg, 'lab:'+t, res, w)
        # hub tabs (plan / board / mysky are inside hub?) — click hub tabs
        go('board', 700)
        for t in ('plan','mysky','board'):
            pg.evaluate("(t)=>{ const b=document.getElementById('hubTab-'+t); if(b) b.click(); }", t)
            pg.wait_for_timeout(800); scan(pg, 'hub:'+t, res, w)
        # sites modes + compare
        go('sites', 900)
        for sel in ['#krMapModeNight', '#krMapTabSites', '#krMapTabCompare']:
            pg.evaluate("(s)=>{ const e=document.querySelector(s); if(e) e.click(); }", sel)
            pg.wait_for_timeout(600); scan(pg, 'sites'+sel, res, w)
        # calendar next month
        go('calendar', 800)
        pg.evaluate("()=>{ const b=document.getElementById('calNext')||document.querySelector('[data-cal-next]'); if(b) b.click(); }")
        pg.wait_for_timeout(700); scan(pg, 'calendar:next', res, w)
        # notices expand first + more
        go('notices', 700)
        pg.evaluate("()=>{ const d=document.querySelector('#notices details'); if(d) d.open=true; }")
        pg.wait_for_timeout(400); scan(pg, 'notices:open', res, w)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('subscan_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== subscan', TAG, sum(len(v['items']) for v in res.values()), 'in', len(res))
