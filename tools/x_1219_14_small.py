#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary, select, input, textarea').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.type === 'range' || el.type === 'checkbox' || el.type === 'radio') return;
    if (el.closest('.cc-scores') || el.closest('.cookie-float') || el.matches('.sr-only')) return;
    if (r.height < 30 || r.width < 30) out.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40), id: el.id, w: Math.round(r.width*10)/10, h: Math.round(r.height*10)/10, t: (el.innerText||el.getAttribute('aria-label')||el.getAttribute('title')||'').replace(/\\s+/g,' ').trim().slice(0,30), html: el.outerHTML.slice(0,140)});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        seen = set()
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news') else 1150)
            for x in json.loads(pg.evaluate(JS)):
                k = (st, x['tag'], x['cls'], x['t'], x['w'], x['h'])
                if k in seen: continue
                seen.add(k)
                print(w, st, x['tag'], '.'+x['cls'], x.get('id'), x['w'], 'x', x['h'], repr(x['t']), '::', x['html'].replace('\n',' ')[:120])
        ctx.close()
    srv.shutdown(); br.close()
