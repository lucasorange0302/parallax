#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/tmp/v3194/after_shots'); OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for mob, w, h, path in [(True, 360, 800, 'mobile.html'), (True, 390, 844, 'mobile.html'), (False, 1280, 800, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#manual', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("() => { const e = document.querySelector('#manual .mn-row-lead'); if (e) e.scrollIntoView({block:'start'}); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('manual_more_%d.png' % w)))
        # measure overflow/clipping
        d = pg.evaluate(r"""() => { const rows = [...document.querySelectorAll('#manual .mn-block .mn-row-lead, #manual .mn-cats .mn-row')];
          const bad = [];
          rows.forEach(r => { r.querySelectorAll('b, small').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX === 'visible') bad.push(e.innerText.slice(0,30)); }); });
          const rects = rows.map(r => { const b = r.getBoundingClientRect(); return [Math.round(b.width), Math.round(b.height)]; });
          return JSON.stringify({n: rows.length, bad, rects, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }""")
        print(w, d)
        ctx.close()
    br.close(); srv.shutdown()
