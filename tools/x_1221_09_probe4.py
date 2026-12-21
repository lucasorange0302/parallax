#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.219 사전 탐색 4 — :active 반응·hover 없는 버튼 찾기."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
ROOT = pathlib.Path(__file__).resolve().parent.parent
css = ''.join((ROOT / f).read_text(encoding='utf-8') for f in ('styles.css', 'layout-mobile.css', 'layout-desktop.css'))
active_cls = set()
for m in re.finditer(r'([^{}]+):active([^{}]*)\{', css):
    for c in re.findall(r'\.([a-zA-Z0-9_-]+)', m.group(1) + m.group(2)):
        active_cls.add(c)
# also selectors with :active affecting child? skip

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    out.push({tag: el.tagName, cls: (el.className || '').toString().trim().slice(0, 46), id: el.id || '', t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 16)});
  });
  return JSON.stringify(out);
}"""
agg = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, f in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, f, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
            for it in json.loads(pg.evaluate(PROBE)):
                toks = [c for c in re.split(r'\s+', it['cls']) if c]
                if any(c in active_cls for c in toks): continue
                if it['tag'] == 'A' and not toks: continue  # 문장 속 링크
                k = (it['tag'], toks[0] if toks else '', it['id'])
                key = json.dumps(it, ensure_ascii=False)
                agg.setdefault((w, k), {'n': 0, 'ex': key, 'st': set()})
                agg[(w, k)]['n'] += 1; agg[(w, k)]['st'].add(st)
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
for (w, k), v in sorted(agg.items(), key=lambda x: (-x[1]['n'], str(x[0])))[:80]:
    print(w, v['n'], ', '.join(sorted(v['st']))[:40], '::', v['ex'][:150])
