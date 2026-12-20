#!/usr/bin/env python3
import collections, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('h2, h3').forEach(e => {
    const r = e.getBoundingClientRect(); if (r.width < 10 || r.height < 8) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (e.closest('.hub-panel') && e.closest('.hub-panel').hidden) return;
    const t = (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30);
    if (!t) return;
    out.push({tag: e.tagName.toLowerCase(), cls: (e.className || '').toString().slice(0,30),
              fs: +parseFloat(cs.fontSize).toFixed(1), t, parent: (e.parentElement.className||'').toString().slice(0,24)});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(650)
        rows = json.loads(pg.evaluate(JS))
        for it in rows:
            if it['tag'] == 'h3' or it['fs'] < 20:
                print(st.ljust(12), it['tag'], str(it['fs']).ljust(5), it['cls'][:22].ljust(22), '|', it['t'][:40])
        print('--')
    ctx.close(); br.close(); srv.shutdown()
