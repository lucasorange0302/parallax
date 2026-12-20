#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('a[href], button.inline-link, button.link-btn').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (r.height >= 30 && r.width >= 30) return;
    const chain = []; let p = el.parentElement; for (let i=0;i<4&&p;i++){ chain.push(p.tagName.toLowerCase() + (p.id?'#'+p.id:'') + (p.className?'.'+String(p.className).split(' ').filter(Boolean).slice(0,2).join('.'):'')); p=p.parentElement; }
    out.push({tag: el.tagName, cls: String(el.className), t: (el.innerText||'').trim().slice(0,20), w: Math.round(r.width*10)/10, h: Math.round(r.height*10)/10, chain});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ['today','calendar','guide','lab']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(700)
            for x in json.loads(pg.evaluate(JS)):
                print(w, st, x['tag'], '.'+x['cls'], x['w'],'x',x['h'], repr(x['t']), '<-', ' < '.join(x['chain']))
        ctx.close()
    srv.shutdown(); br.close()
