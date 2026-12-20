#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 20화면 모든 조작의 실제 누름 면(30px 기준) 전수."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3202_probe'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const rows = [];
  const els = vis.querySelectorAll('button, a[href], [role=button], summary, label, input, select, textarea, [tabindex]');
  els.forEach(e => {
    if (e.closest('[hidden]')) return;
    if (e.matches('option')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.width >= 30 && r.height >= 30) return;
    const af = getComputedStyle(e, '::after');
    const afH = af.position === 'absolute' ? parseFloat(af.height) || 0 : 0;
    rows.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 32), type: e.type || '',
      w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, afterH: afH,
      t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 28)});
  });
  return JSON.stringify(rows);
}"""

srv = None
if BASE == 'local':
    _srv, BASE = T.local_server(); srv = _srv

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        agg = {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            for r in json.loads(pg.evaluate(JS)):
                k = (st, r['tag'], r['cls'], r['type'], r['w'], r['h'], r['afterH'], r['t'][:20])
                agg[k] = agg.get(k, 0) + 1
        print('===', w, 'under30 kinds', len(agg))
        for k, n in sorted(agg.items()):
            print('  ', json.dumps(k, ensure_ascii=False), n)
        (OUT / ('under30_%d.json' % w)).write_text(json.dumps([[list(k), n] for k, n in agg.items()], ensure_ascii=False), encoding='utf-8')
        ctx.close()
    br.close()
