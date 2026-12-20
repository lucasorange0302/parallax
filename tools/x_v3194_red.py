#!/usr/bin/env python3
import collections, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)/); return m ? {r:+m[1], g:+m[2], b:+m[3]} : null; };
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '[]';
  const out = {};
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue||'').trim(); if (!t) continue; const e = n.parentElement; if (!e) continue;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(e); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    const c = parse(cs.color); if (!c) continue;
    if (c.b > c.r + 8 || c.g > c.r + 8) {
      const k = (e.className || e.tagName).toString().slice(0,30) + ' ' + cs.color;
      out[k] = (out[k] || 0) + 1;
    }
  }
  // borders/svg fills
  vis.querySelectorAll('svg *').forEach(e => {
    const cs = getComputedStyle(e); const c = parse(cs.fill) || parse(cs.stroke);
    if (c && (c.b > c.r + 12 || c.g > c.r + 12)) { const k = 'SVG ' + (e.tagName + '.' + (e.getAttribute('class')||'')).slice(0,26) + ' ' + (cs.fill !== 'none' ? cs.fill : cs.stroke); out[k] = (out[k] || 0) + 1; }
  });
  return JSON.stringify(out);
}"""
res = collections.Counter(); ex = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('red on?', pg.evaluate("() => document.body.classList.contains('red')"))
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(700)
        d = json.loads(pg.evaluate(JS))
        for k, v in d.items():
            res[k] += v; ex.setdefault(k, []).append(st)
    for k, v in res.most_common(40):
        print(v, k, sorted(set(ex[k]))[:4])
    ctx.close(); br.close(); srv.shutdown()
