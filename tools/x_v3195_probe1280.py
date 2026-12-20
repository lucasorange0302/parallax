#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
PROBE = r"""() => {
  const de = document.documentElement;
  const out = {win: innerWidth, deSW: de.scrollWidth, deCW: de.clientWidth, over: document.body.scrollWidth};
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  out.vis = vis.map(v => v.id || v.getAttribute('data-view'));
  // find elements whose right edge exceeds viewport or clipped by ancestor overflow hidden
  const clipped = [];
  const v = vis[0];
  if (v) {
    v.querySelectorAll('*').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width < 10 || r.height < 4) return;
      const cs = getComputedStyle(el);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
      let clip = null;
      for (let p = el.parentElement; p && p !== document.documentElement; p = p.parentElement) {
        const pcs = getComputedStyle(p);
        if (pcs.overflowX === 'hidden' || pcs.overflowX === 'clip') {
          const pr = p.getBoundingClientRect();
          if (r.right > pr.right + 1 || r.left < pr.left - 1) { clip = (p.id || p.className || p.tagName).toString().slice(0,40); break; }
        }
        if (pcs.overflowX === 'auto' || pcs.overflowX === 'scroll') break;
      }
      if (clip) clipped.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40), r: Math.round(r.right), clip, txt: (el.innerText||'').trim().slice(0,24)});
      else if (r.right > innerWidth + 1) clipped.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40), r: Math.round(r.right), clip: 'VIEWPORT', txt: (el.innerText||'').trim().slice(0,24)});
    });
  }
  out.clipped = clipped.slice(0, 40);
  out.n = clipped.length;
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(1280,800,False),(1024,768,False),(768,1024,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ['today','calendar','sites','manual','mypage','catalog','learn']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(PROBE))
            print(w, st, 'n=',d['n'], 'win', d['win'], 'deSW', d['deSW'], 'over', d['over'])
            for c in d['clipped'][:10]:
                print('   ', c)
        ctx.close()
    br.close(); srv.shutdown()
