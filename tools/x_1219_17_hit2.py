#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 작은 조작의 실제 누름 면(elementFromPoint)과 구조."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

HIT = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)]
  .filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; })
  .slice(0, 30).map(e => {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const ok = x => !!x && (x === e || e.contains(x) || (e.htmlFor && x.id === e.htmlFor) || (x.closest && x.closest('label') === e));
    let top = r.top, bot = r.bottom, left = r.left, right = r.right;
    for (let y = r.top - 0.5; y > r.top - 24; y -= 0.5) { if (ok(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r.bottom + 0.5; y < r.bottom + 24; y += 0.5) { if (ok(document.elementFromPoint(cx, y))) bot = y; else break; }
    for (let x = r.left - 0.5; x > r.left - 24; x -= 0.5) { if (ok(document.elementFromPoint(x, cy))) left = x; else break; }
    for (let x = r.right + 0.5; x < r.right + 24; x += 0.5) { if (ok(document.elementFromPoint(x, cy))) right = x; else break; }
    return {t: (e.innerText || e.id || '').trim().replace(/\s+/g, ' ').slice(0, 24), tag: e.tagName, cls: (e.className || '').toString().slice(0, 28),
      w: Math.round(r.width), h: Math.round(r.height), hitW: Math.round(right - left), hitH: Math.round(bot - top),
      topHit: Math.round(r.top - top), botHit: Math.round(bot - r.bottom)};
  }))"""

srv = None
if BASE == 'local':
    _srv, BASE = T.local_server(); srv = _srv

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, jobs in [(390, 844, True, [('calendar', 'label.check-inline'), ('catalog', 'label.check-inline'), ('sites', 'label.check-inline'),
                                               ('sites', '.kr-map g, svg g[role=button], svg [data-region]'), ('plan', 'label.check-item'), ('learn', '.lu-search-label')]),
                            (1280, 800, False, [('calendar', 'label.check-inline'), ('catalog', 'label.check-inline'), ('sites', 'label.check-inline'),
                                                ('plan', 'label.check-item'), ('learn', '.lu-search-label'), ('today', '#btnCustom'), ('guide', '#redModeInline')])]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st, sel in jobs:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            rows = json.loads(pg.evaluate(HIT, sel))
            print('===', w, st, sel, len(rows))
            for r in rows[:8]:
                print('  ', json.dumps(r, ensure_ascii=False))
        ctx.close()
    br.close()
