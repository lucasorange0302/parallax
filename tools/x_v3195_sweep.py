#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const v = vis[0];
  const out = {over: Math.max(0, de.scrollWidth - de.clientWidth), clip: [], tiny: [], empty: [], badlink: []};
  if (!v) return JSON.stringify(out);
  const seen = new Set();
  v.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    // clipped text: element has direct text overflow horizontally
    if (el.children.length === 0 && el.innerText && el.innerText.trim()) {
      if (el.scrollWidth > el.clientWidth + 1 && (cs.overflowX === 'hidden' || cs.overflowX === 'clip' || cs.textOverflow === 'ellipsis')) {
        const inScroll = (() => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const pcs = getComputedStyle(p); if ((pcs.overflowX === 'auto' || pcs.overflowX === 'scroll') && p.scrollWidth > p.clientWidth + 1) return true; } return false; })();
        if (!inScroll && !(cs.textOverflow === 'ellipsis')) out.clip.push({cls: (el.className||'').toString().slice(0,30), t: el.innerText.trim().slice(0,24), sw: el.scrollWidth, cw: el.clientWidth});
      }
      if (el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === 'hidden' || cs.overflowY === 'clip') && cs.maxHeight !== 'none') {
        // ignore
      }
    }
    // tiny interactive
    if (el.matches('button, a, [role=button], summary, input, select, textarea')) {
      if (r.width < 24 || r.height < 24) out.tiny.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,30), w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText||el.getAttribute('aria-label')||'').trim().slice(0,18)});
    }
    if (el.tagName === 'A' && el.hasAttribute('href')) {
      const h = el.getAttribute('href').trim();
      if (h && h.startsWith('#') && h.length > 1 && !document.querySelector(h)) out.badlink.push(h);
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(650)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['clip'] or d['tiny'] or d['badlink']:
                print('%dx%d %s over=%d clip=%d tiny=%d badlink=%d' % (w,h,st,d['over'],len(d['clip']),len(d['tiny']),len(d['badlink'])))
                for c in d['clip'][:5]: print('   CLIP', c)
                for c in d['tiny'][:8]: print('   TINY', c)
                for c in d['badlink'][:4]: print('   LINK', c)
        if errs: print(w, 'ERRS', errs[:3])
        ctx.close()
    br.close(); srv.shutdown()
