#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 대비·터치 크기·글자 잘림·겹침 후보 찾기 (390 · 1280)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

CONTRAST = r"""() => {
  const parse = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    return { r: +m[0], g: +m[1], b: +m[2], a: m.length > 3 ? +m[3] : 1 }; };
  const lum = p => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(p.r) + 0.7152 * f(p.g) + 0.0722 * f(p.b); };
  const bgOf = el => { for (let p = el; p; p = p.parentElement) { const cs = getComputedStyle(p);
      const c = parse(cs.backgroundColor); if (c && c.a >= 0.85) return c; }
    return parse(getComputedStyle(document.body).backgroundColor) || { r: 5, g: 7, b: 16, a: 1 }; };
  const bad = {};
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (!el.childNodes.length) return;
    let hasText = false;
    el.childNodes.forEach(n => { if (n.nodeType === 3 && n.textContent.trim().length > 1) hasText = true; });
    if (!hasText) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.6) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const fg = parse(cs.color); if (!fg) return;
    const bg = bgOf(el);
    const L1 = lum(fg), L2 = lum(bg);
    const cr = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const px = parseFloat(cs.fontSize), bold = (parseInt(cs.fontWeight, 10) || 400) >= 700;
    const big = px >= 24 || (bold && px >= 18.66);
    const need = big ? 3 : 4.5;
    if (cr < need) {
      const key = cs.color + '|' + Math.round(px) + 'px';
      (bad[key] = bad[key] || { n: 0, cr: Math.round(cr * 100) / 100, need: need,
        sample: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40), cls: (el.className || el.tagName).toString().slice(0, 50) }).n++;
    }
  });
  return JSON.stringify(Object.entries(bad).sort((a, b) => b[1].n - a[1].n).slice(0, 12));
}"""

SMALL = r"""() => {
  const out = {};
  document.querySelectorAll('section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a[href], section[data-view]:not([hidden]) [role=button], section[data-view]:not([hidden]) input, section[data-view]:not([hidden]) select').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' /*|| cs.visibility === 'hidden'*/) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    if (r.height < 40 || r.width < 40) {
      const key = Math.round(r.width) + 'x' + Math.round(r.height) + ' ' + (el.className || el.tagName).toString().slice(0, 40);
      (out[key] = out[key] || { n: 0, txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 30) }).n++;
    }
  });
  return JSON.stringify(Object.entries(out).sort((a, b) => b[1].n - a[1].n).slice(0, 12));
}"""

CLIP = r"""() => {
  const out = {};
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (!el.childNodes.length) return;
    let hasText = false;
    el.childNodes.forEach(n => { if (n.nodeType === 3 && n.textContent.trim().length > 1) hasText = true; });
    if (!hasText) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const clamp = cs.webkitLineClamp && cs.webkitLineClamp !== 'none';
    if ((el.scrollWidth > el.clientWidth + 1 && cs.overflowX !== 'visible') || clamp) {
      if (cs.textOverflow === 'ellipsis' || clamp) return;  /* 의도된 말줄임 */
      const key = (el.className || el.tagName).toString().slice(0, 44);
      (out[key] = out[key] || { n: 0, txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40) }).n++;
    }
  });
  return JSON.stringify(Object.entries(out).sort((a, b) => b[1].n - a[1].n).slice(0, 10));
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "localStorage.setItem('bw.cookie.hidden.v1','1');"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1600)
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1700)
                    c = json.loads(pg.evaluate(CONTRAST))
                    s = json.loads(pg.evaluate(SMALL))
                    k = json.loads(pg.evaluate(CLIP))
                    print('\n== %dx%d #%s ==' % (w, h, v))
                    if c:
                        print(' 대비 낮음:')
                        for x in c:
                            print('   ', x[1]['cr'], '/', x[1]['need'], 'x', x[1]['n'], x[0], '|', x[1]['cls'], '|', x[1]['sample'])
                    if s:
                        print(' 작은 터치:', len(s), '종', s[:4])
                    if k:
                        print(' 잘림(말줄임 아님):', k[:4])
                print('errs', errs[:5])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()
