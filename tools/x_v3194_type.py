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
  const sel = 'h1, h2, h3, h4, .panel-title, .card-title, .sec-title, .mn-h, .nt-title, .news-title, .rec-title, .obj-title, [class*="title"]';
  vis.querySelectorAll(sel).forEach(e => {
    const r = e.getBoundingClientRect(); if (r.width < 10 || r.height < 8) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    const t = (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 24);
    if (!t) return;
    out.push({tag: e.tagName.toLowerCase(), cls: (e.className || '').toString().split(' ').slice(0,2).join('.').slice(0,30),
              fs: +parseFloat(cs.fontSize).toFixed(1), fw: cs.fontWeight, color: cs.color, t});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    agg = collections.defaultdict(collections.Counter)
    ex = collections.defaultdict(list)
    for mob, w, h, path in [(True, 390, 844, 'mobile.html'), (False, 1280, 800, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(650)
            for it in json.loads(pg.evaluate(JS)):
                key = (it['tag'] + '.' + it['cls']).strip('.')
                agg[(w, key)][(it['fs'], it['fw'])] += 1
                if len(ex[(w, key)]) < 3: ex[(w, key)].append(it['t'])
        ctx.close()
    for (w, key), c in sorted(agg.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])):
        if sum(c.values()) >= 2 and (w == 390):
            print(w, key[:46], dict(c.most_common(5)), ex[(w, key)][:2])
    print('---- 1280 small title sizes')
    for (w, key), c in sorted(agg.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])):
        if sum(c.values()) >= 3 and w == 1280 and 'title' in key.lower():
            print(w, key[:46], dict(c.most_common(4)), ex[(w, key)][:2])
    br.close(); srv.shutdown()
