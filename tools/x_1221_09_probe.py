#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 사전 탐색 — 접근성·문구·마감 남은 것 찾기 (20화면 × 390·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

A11Y = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = {noname: [], noalt: [], blankrel: [], heading: [], unlabeled: [], toggles: [], current: [], dialog: [], crit: []};
  const isVis = el => { if (el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden'; };
  if (!vis) return JSON.stringify(out);
  const name = el => (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.innerText || el.getAttribute('title') || el.getAttribute('alt') || '').replace(/\s+/g, ' ').trim();
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea').forEach(el => {
    if (!isVis(el)) return;
    const cls = (el.className || '').toString().slice(0, 40);
    if (el.matches('input, select, textarea') && el.type !== 'hidden') {
      const id = el.id; let lab = '';
      if (id) { const l = document.querySelector('label[for="' + id + '"]'); if (l) lab = l.innerText.trim(); }
      if (!lab) { const p = el.closest('label'); if (p) lab = p.innerText.trim(); }
      if (!lab && el.getAttribute('aria-label')) lab = el.getAttribute('aria-label');
      if (!lab && el.getAttribute('aria-labelledby')) lab = 'lb';
      if (!lab && el.closest('.search-box, .sa-search, .cat2-search, .lu-search')) lab = 'wrapped-search';
      if (!lab) out.unlabeled.push({tag: el.tagName, t: el.type, id: id, ph: (el.placeholder || '').slice(0, 24), cls: cls});
    } else {
      if (!name(el)) out.noname.push({tag: el.tagName, cls: cls, id: el.id});
    }
    if (el.matches('button, [role=button], summary') && (el.hasAttribute('aria-expanded') || el.hasAttribute('aria-controls'))) {
      out.toggles.push({id: el.id, cls: cls, exp: el.getAttribute('aria-expanded'), ctl: el.getAttribute('aria-controls'), t: (el.innerText || '').trim().slice(0, 14)});
    }
    if (el.hasAttribute('aria-current')) out.current.push({t: (el.innerText || '').trim().slice(0, 12), cur: el.getAttribute('aria-current')});
    if (el.tagName === 'A' && el.target === '_blank' && !/noopener/.test(el.rel || '')) out.blankrel.push({href: (el.getAttribute('href') || '').slice(0, 40)});
  });
  document.querySelectorAll('img').forEach(im => { if (isVis(im) && im.getAttribute('alt') === null) out.noalt.push((im.getAttribute('src') || '').slice(0, 40)); });
  const hs = [...vis.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(isVis);
  out.heading = hs.slice(0, 8).map(h => h.tagName + ':' + (h.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 18));
  document.querySelectorAll('[role=dialog], dialog, .modal, [aria-modal]').forEach(d => { if (isVis(d) || d.open) out.dialog.push({cls: (d.className || '').toString().slice(0, 24), role: d.getAttribute('role'), modal: d.getAttribute('aria-modal'), lb: d.getAttribute('aria-labelledby'), l: d.getAttribute('aria-label')}); });
  return JSON.stringify(out);
}"""

out = {'base': BASE, 'states': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, f in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, f, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1100)
            d = json.loads(pg.evaluate(A11Y))
            out['states'].setdefault(st, {}).setdefault(str(w), d)
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
summary = {}
for st, wd in out['states'].items():
    for w, d in wd.items():
        for k in ('noname', 'noalt', 'blankrel', 'unlabeled', 'toggles', 'current', 'dialog'):
            for x in d[k]:
                key = (k, w, json.dumps(x, ensure_ascii=False))
                summary.setdefault(key, set()).add(st)
print('=== distinct findings')
for (k, w, x), sts in sorted(summary.items()):
    print('[%s %s] %s  :: %s' % (k, w, x, ','.join(sorted(sts))[:80]))
print('=== headings')
for st, wd in out['states'].items():
    print(st, '|390:', ' '.join(wd.get('390', {}).get('heading', [])), '|1280:', ' '.join(wd.get('1280', {}).get('heading', [])))
(pathlib.Path('/workspace/tmp/v3219/probe_a11y.json')).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
