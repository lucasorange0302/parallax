#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 문구 후보 — 화면별 긴 안내 문장(70자+) 목록."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  const sels = '.section-sub, .panel-foot, .panel-note, .section-head p, .hint, .material-note, .note, .site-warn-note, .ms-note, .sa-note, .news-sub-note, .guide-tip, .manual-tip, .lu-note, .qna-note, .calc-explain, .gloss-easy, .lic-note, .fresh-note, .skc-hint, .skc-note, .panel-lead, .cat-panel-lead, .uc-note, .deep-note, .site-idx-note, .fb-foot, .field-note, .subnote, .krmap-foot, .site-wx-note, .mp-note, .lf-photo-note, .lo-note, .skymap-hint, .live-foot, .ck-note, .nt-stats, .lu-search-note';
  vis.querySelectorAll(sels).forEach(el => {
    if (el.closest('[hidden]') || el.closest('button, a, summary')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const t = (el.innerText || '').replace(/\s+/g, ' ').trim();
    if (t.length < 60) return;
    out.push({cls: (el.className || el.tagName).toString().slice(0, 28), id: el.id || null, n: t.length, t: t.slice(0, 260)});
  });
  return JSON.stringify(out);
}"""

seen = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st)
        pg.wait_for_timeout(850 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1400)
        for x in json.loads(pg.evaluate(JS)):
            k = x['id'] or (x['cls'] + '|' + x['t'][:30])
            if k in seen: continue
            seen[k] = {**x, 'st': st}
    ctx.close()
    br.close()

rows = sorted(seen.values(), key=lambda x: -x['n'])
print('TOTAL', len(rows))
for x in rows:
    print('%4d [%s] %s %s :: %s' % (x['n'], x['st'], x['cls'], x['id'] or '', x['t'][:170]))
pathlib.Path('/workspace/tmp/v3210/text_candidates.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')
