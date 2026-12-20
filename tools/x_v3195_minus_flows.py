#!/usr/bin/env python3
import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SCAN = r"""() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || ''); if (!t.trim()) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    for (const m of t.matchAll(/(?<![\w\d])-\d+(?:\.\d+)?/g)) out.push(t.trim().slice(Math.max(0, m.index-10), m.index + 18));
  }
  return JSON.stringify(out.slice(0, 20));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    # search 수성 and open card
    pg.evaluate("""() => { const i = document.querySelector('#catalog .search-box input, #catSearch, input[type=search]'); if (i) { i.value = '수성'; i.dispatchEvent(new Event('input', {bubbles:true})); } }""")
    pg.wait_for_timeout(900)
    pg.evaluate("() => { const b = document.querySelector('#catalog .obj-card, #catalog [data-obj], #catalog .cat-card'); if (b) b.click(); }")
    pg.wait_for_timeout(1200)
    print('catalog detail:', pg.evaluate(SCAN))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    # guide decl calc
    pg.evaluate("() => { location.hash = '#guide'; }"); pg.wait_for_timeout(900)
    pg.evaluate("() => { const i = document.getElementById('decCheck'); if (i) { i.value = '-52.4'; const b = document.querySelector('#guide button'); } }")
    # find calc button near decCheck
    pg.evaluate("""() => { const i = document.getElementById('decCheck'); const b = document.querySelector('[data-dec-calc], #btnDecCheck, #decCheck + button') || (i && i.parentElement.querySelector('button')); if (b) b.click(); }""")
    pg.wait_for_timeout(700)
    print('guide decl:', pg.evaluate(SCAN))
    print('guide decl text:', pg.evaluate("() => (document.getElementById('decResult')||{}).innerText || ''"))
    # live sky info
    pg.evaluate("() => { location.hash = '#live'; }"); pg.wait_for_timeout(1500)
    print('live:', pg.evaluate(SCAN))
    # today 주별/월별? check footer/card
    pg.evaluate("() => { location.hash = '#records'; }"); pg.wait_for_timeout(900)
    print('records:', pg.evaluate(SCAN))
    errs2 = [e for e in errs if 'Failed to load' not in e]
    print('errs', errs2[:3])
    ctx.close(); br.close(); srv.shutdown()
