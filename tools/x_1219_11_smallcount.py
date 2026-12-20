#!/usr/bin/env python3
"""v3.200 — 20화면에서 '인라인 글자 링크가 아닌' 조작 요소 중 높이/폭 < 30px 개수 (before/after)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('button, summary, [role=button], a[href]').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (cs.display === 'inline' && el.tagName === 'A') return;   // 문장 속 글자 링크는 뺌
    if (r.width < 30 || r.height < 30) {
      const t = (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 22);
      out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(r.width), h: Math.round(r.height), t});
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = (None, BASE) if BASE else T.local_server()
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}"); pg.wait_for_timeout(1500)
        agg = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s}", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news') else 1200)
            for x in json.loads(pg.evaluate(JS)):
                k = (x['tag'], x['cls'], x['t'], x['w'], x['h'])
                if k not in agg: agg[k] = {**x, 'st': st}
        print('\n===', w, 'count', len(agg))
        for v in sorted(agg.values(), key=lambda x: (x['h'], x['w'])):
            print('   [%s] %s .%s %sx%s %r' % (v['st'], v['tag'], v['cls'], v['w'], v['h'], v['t']))
        ctx.close()
    if srv: srv.shutdown()
    br.close()
