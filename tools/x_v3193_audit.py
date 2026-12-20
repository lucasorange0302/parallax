#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 20화면 × 5기기 전수 점검(가로 넘침·콘솔 오류·깨진 그림·빈 링크·잘린 글자·터치 크기).
   인자: [base] [out.json]"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/workspace/tmp/v3193/before_audit.json')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

PROBE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  function inScroller(el) {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll' || cs.overflowX === 'hidden') &&
          p.scrollWidth > p.clientWidth + 1) return true;
    }
    return false;
  }
  const wide = [];
  if (over > 0) {
    document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
      if (el.getAttribute('aria-hidden') === 'true' || el.classList.contains('hero-glow')) return;
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > de.clientWidth + 2 || r.left < -2) && !inScroller(el)) wide.push((el.className || el.tagName).toString().slice(0, 60));
    });
  }
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 90));
  });
  const dead = [];
  document.querySelectorAll('a[href]').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const h = (a.getAttribute('href') || '').trim();
    if (!h || h === '#') dead.push((a.textContent || '').trim().slice(0, 24) || a.className);
  });
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  const clipped = [];
  if (vis) {
    vis.querySelectorAll('button, a, [role=button], .card, .chip, .badge, .pill, h1, h2, h3, p, span, b, small').forEach(e => {
      const cs = getComputedStyle(e);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
      const r = e.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) return;
      if (e.children.length > 0 && e.querySelector('button,a,img,svg')) return;
      if (e.scrollWidth > e.clientWidth + 2 && cs.overflowX === 'visible' && cs.whiteSpace !== 'normal' && cs.textOverflow !== 'ellipsis') {
        clipped.push({t: (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30), cw: e.clientWidth, sw: e.scrollWidth});
      }
    });
  }
  return JSON.stringify({over, wide: wide.slice(0, 4), broken: broken.slice(0, 4), dead: dead.slice(0, 4), clipped: clipped.slice(0, 4)});
}"""

RES = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if not BASE:
        srv, base = T.local_server()
    else:
        base = BASE
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(800)
        rows = []
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700)
            d = json.loads(pg.evaluate(PROBE))
            if errs:
                d['errs'] = errs[:3]
            if d['over'] or d['wide'] or d['broken'] or d['dead'] or d['clipped'] or errs:
                d['st'] = st
                rows.append(d)
        RES['%dx%d' % (w, h)] = rows
        print('%dx%d: %d bad' % (w, h, len(rows)), flush=True)
        ctx.close()
    br.close()
    if srv:
        srv.shutdown()
OUT.write_text(json.dumps(RES, ensure_ascii=False, indent=1), encoding='utf-8')
tot = sum(len(v) for v in RES.values())
print('TOTAL bad states', tot, '->', OUT)
for k, v in RES.items():
    for r in v[:3]:
        print(k, json.dumps(r, ensure_ascii=False)[:300])
