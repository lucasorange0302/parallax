#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — .check-inline / .lu-search-label 자리 비교(전후 레이아웃 그대로 확인)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1]
if BASE == 'local':
    _s, BASE = T.local_server()

JS = r"""() => JSON.stringify([...document.querySelectorAll('label.check-inline, label.lu-search-label')].map(e => {
  const r = e.getBoundingClientRect();
  const sib = e.nextElementSibling ? e.nextElementSibling.getBoundingClientRect() : null;
  return {cls: e.className, t: e.innerText.trim().slice(0, 14), x: +r.left.toFixed(2), y: +(r.top + (r.height - (e.className.includes('check') ? 21 : 20)) / 2).toFixed(2),
    w: +r.width.toFixed(2), h: +r.height.toFixed(2), sibY: sib ? +sib.top.toFixed(2) : null,
    docH: document.documentElement.scrollHeight};
}))"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, sts in [(390, 844, True, ['calendar', 'catalog', 'sites', 'learn']), (1280, 800, False, ['calendar', 'catalog', 'sites', 'learn'])]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in sts:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            rows = json.loads(pg.evaluate(JS))
            for r in rows:
                print(w, st, json.dumps(r, ensure_ascii=False))
        ctx.close()
    br.close()
