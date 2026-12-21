#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 사전 탐색 2 — 남은 ARIA 이름표·연결·중복 id·모션 줄이기·스크롤바."""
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

PROBE = r"""() => {
  const out = {unnamedGroups: [], noControls: [], badControls: [], badLabelledby: [], dupIds: [], hiddenFocus: [], pressed: [], scrollbar: getComputedStyle(document.documentElement).scrollbarColor || '', colorScheme: getComputedStyle(document.documentElement).colorScheme || ''};
  document.querySelectorAll('[role=tablist], [role=group], [role=radiogroup], [role=menu], [role=listbox]').forEach(el => {
    const b = el.getBoundingClientRect();
    const hasName = !!(el.getAttribute('aria-label') || el.getAttribute('aria-labelledby'));
    if (!hasName) out.unnamedGroups.push({role: el.getAttribute('role'), id: el.id, cls: (el.className || '').toString().slice(0, 36)});
  });
  document.querySelectorAll('[aria-expanded]').forEach(el => {
    const cls = (el.className || '').toString();
    if (el.tagName === 'BUTTON' || el.getAttribute('role') === 'button') {
      if (!el.getAttribute('aria-controls')) out.noControls.push({id: el.id, cls: cls.slice(0, 40), exp: el.getAttribute('aria-expanded'), t: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 20)});
    }
  });
  document.querySelectorAll('[aria-controls]').forEach(el => {
    el.getAttribute('aria-controls').split(/\s+/).forEach(id => { if (id && !document.getElementById(id)) out.badControls.push({tag: el.tagName, id: el.id, cls: (el.className || '').toString().slice(0, 36), ctl: id}); });
  });
  document.querySelectorAll('[aria-labelledby]').forEach(el => {
    el.getAttribute('aria-labelledby').split(/\s+/).forEach(id => { if (id && !document.getElementById(id)) out.badLabelledby.push({tag: el.tagName, id: el.id, cls: (el.className || '').toString().slice(0, 36), lb: id}); });
  });
  const seen = {}; document.querySelectorAll('[id]').forEach(el => { seen[el.id] = (seen[el.id] || 0) + 1; });
  Object.keys(seen).forEach(k => { if (seen[k] > 1) out.dupIds.push(k + ' x' + seen[k]); });
  document.querySelectorAll('[aria-hidden="true"] button, [aria-hidden="true"] a[href], [aria-hidden="true"] input, [aria-hidden="true"] select, [aria-hidden="true"] textarea, [aria-hidden="true"] [tabindex]').forEach(el => {
    if (el.tabIndex >= 0) out.hiddenFocus.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 36), id: el.id});
  });
  document.querySelectorAll('[aria-pressed]').forEach(el => { if (el.closest('section[data-view]') && !el.closest('[hidden]')) out.pressed.push({id: el.id, cls: (el.className || '').toString().slice(0, 30), p: el.getAttribute('aria-pressed'), t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 16)}); });
  return JSON.stringify(out);
}"""

out = {'base': BASE}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    agg = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1100)
        d = json.loads(pg.evaluate(PROBE))
        for k in ('unnamedGroups', 'noControls', 'badControls', 'badLabelledby', 'dupIds', 'hiddenFocus'):
            for it in d[k]:
                key = (k, json.dumps(it, ensure_ascii=False))
                agg.setdefault(key, set()).add(st)
        out['scrollbar'] = d['scrollbar']; out['colorScheme'] = d['colorScheme']
        for it in d['pressed']:
            agg.setdefault(('pressed', json.dumps(it, ensure_ascii=False)), set()).add(st)
    # 모션 줄이기에서도 움직이는 것
    pg.emulate_media(reduced_motion='reduce')
    pg.wait_for_timeout(300)
    anim = pg.evaluate("""() => { const bad = []; document.querySelectorAll('*').forEach(el => { const cs = getComputedStyle(el); if (cs.display === 'none') return; if (cs.animationName && cs.animationName !== 'none' && parseFloat(cs.animationDuration) > 0.01) bad.push({cls: (el.className || el.tagName).toString().slice(0, 40), n: cs.animationName, d: cs.animationDuration, iter: cs.animationIterationCount}); }); return JSON.stringify(bad.slice(0, 30)); }""")
    out['reduceAnim'] = json.loads(anim)
    ctx.close()

    # 1280에서도 같은 검사
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        d = json.loads(pg.evaluate(PROBE))
        for k in ('unnamedGroups', 'noControls', 'badControls', 'badLabelledby', 'dupIds', 'hiddenFocus'):
            for it in d[k]:
                key = ('D:' + k, json.dumps(it, ensure_ascii=False))
                agg.setdefault(key, set()).add(st)
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
for (k, it), sts in sorted(agg.items()):
    print('[%s] %s :: %s' % (k, it[:180], ','.join(sorted(sts))[:60]))
print('scrollbar', out['scrollbar'], '| colorScheme', out['colorScheme'])
print('reduceAnim', json.dumps(out['reduceAnim'], ensure_ascii=False)[:1500])
