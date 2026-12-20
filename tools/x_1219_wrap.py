#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const sel = ['.dd-title', '.event-body strong', '.event-body p', '.panel-foot', '.skc-note', '.krc-hint', '.site-warn'];
  const out = [];
  vis.querySelectorAll(sel.join(',')).forEach(el => {
    const r = el.getBoundingClientRect(); if (r.width < 20 || r.height < 8) return;
    if (el.closest('[hidden]')) return;
    const measure = () => {
      const range = document.createRange(); range.selectNodeContents(el);
      const rects = [...range.getClientRects()].filter(b => b.width > 1 && b.height > 1);
      const lines = [];
      rects.forEach(b => { const k = Math.round(b.top); let L = lines.find(x => Math.abs(x.y - k) <= 2); if (!L) { L = {y: k, t: ''}; lines.push(L); } });
      // reconstruct text per line via char ranges
      const txt = el.innerText;
      const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n; const ls = [];
      while ((n = w.nextNode())) {
        for (let i = 0; i < n.nodeValue.length; i++) {
          range.setStart(n, i); range.setEnd(n, i + 1);
          const b = range.getBoundingClientRect();
          let L = ls.find(x => Math.abs(x.y - b.top) <= 2);
          if (!L) { L = {y: b.top, t: ''}; ls.push(L); }
          L.t += n.nodeValue[i];
        }
      }
      return ls.map(x => x.t.trim()).filter(Boolean);
    };
    const before = measure();
    if (before.length < 2) return;
    el.style.textWrap = 'balance'; const bal = measure();
    el.style.textWrap = 'pretty'; const pre = measure();
    el.style.textWrap = '';
    out.push({cls: (el.className || el.tagName).toString().slice(0, 30), before, bal, pre});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w_, h_, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w_, h_), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ['today', 'calendar', 'sites', 'plan']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700)
            rows = json.loads(pg.evaluate(JS))
            print('==', w_, st, len(rows))
            for r in rows:
                print('  .%s' % r['cls'])
                print('     B', r['before'])
                print('     A', r['bal'])
                print('     P', r['pre'])
        ctx.close()
    br.close(); srv.shutdown()
