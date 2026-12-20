#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = """() => {
  const out = [];
  document.querySelectorAll('#guide .step p a, #calendar .source-list a, #lab .explain p a, .inline-link, .src-link, .link-btn').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el);
    out.push({sel: el.className || el.tagName, t: (el.innerText||'').trim().slice(0,20), color: cs.color, deco: cs.textDecorationLine, ff: cs.fontFamily.slice(0,20), lh: cs.lineHeight, fs: cs.fontSize, h: Math.round(r.height), w: Math.round(r.width)});
  });
  return JSON.stringify(out.slice(0, 20));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1500)
    print(pg.evaluate(JS))
    for st in ['calendar','lab','today']:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(800)
        print(st, pg.evaluate(JS))
    ctx.close(); srv.shutdown(); br.close()
