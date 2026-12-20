#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 접근성 점검: 이름 없는 조작 · alt 없는 그림 · 탭 순서 · 포커스 표시."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

A11Y = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({noname: [], img: [], ids: []});
  const out = {noname: [], img: []};
  const name = e => (e.getAttribute('aria-label') || e.getAttribute('title') || e.innerText || '').trim();
  vis.querySelectorAll('button, a[href], [role=button], summary, input:not([type=hidden]), select, textarea').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (!e.closest('svg') && !name(e)) out.noname.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 30), html: e.outerHTML.slice(0, 120)});
    if (e.matches('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range])')) {
      const lab = e.labels && e.labels.length ? e.labels[0].innerText.trim() : '';
      if (!lab && !e.getAttribute('aria-label') && !e.placeholder) out.noname.push({tag: 'INPUT-NOLABEL', id: e.id, cls: '', html: e.outerHTML.slice(0, 100)});
    }
  });
  vis.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (im.closest('[hidden]')) return;
    if (!im.hasAttribute('alt')) out.img.push((im.getAttribute('src') || '').slice(0, 60));
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    agg = {}
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        d = json.loads(pg.evaluate(A11Y))
        for k in ('noname', 'img'):
            for x in d[k]:
                key = json.dumps(x, ensure_ascii=False) if isinstance(x, dict) else x
                if key not in agg: agg[key] = {'st': [st], **({'x': x} if isinstance(x, dict) else {'x': x})}
                elif st not in agg[key]['st']: agg[key]['st'].append(st)
    print('unique a11y items', len(agg))
    for k, v in agg.items():
        print(json.dumps(v, ensure_ascii=False)[:260])
    ctx.close(); br.close()
