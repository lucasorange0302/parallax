#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 사전 탐색 — 20화면 텍스트·상호작용 요소 실측 덤프."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return JSON.stringify({text: ''});
  const text = vis.innerText.replace(/\n{2,}/g, '\n').slice(0, 6000);
  const small = [];
  vis.querySelectorAll('button, a, [role=button], select, input, summary').forEach(e => {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const name = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || e.getAttribute('placeholder') || '').replace(/\s+/g, ' ').trim().slice(0, 40);
    if (Math.min(r.width, r.height) < 24) small.push({t: name, w: Math.round(r.width), h: Math.round(r.height), cls: (e.className || '').toString().slice(0, 30)});
  });
  const noName = [];
  vis.querySelectorAll('button, a[href], [role=button]').forEach(e => {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const n = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || '').trim();
    if (!n) noName.push({cls: (e.className || '').toString().slice(0, 40), html: e.outerHTML.slice(0, 120)});
  });
  const titles = [...vis.querySelectorAll('[title]')].map(e => e.getAttribute('title')).filter(Boolean);
  const aria = [...vis.querySelectorAll('[aria-label]')].map(e => e.getAttribute('aria-label')).filter(Boolean);
  return JSON.stringify({text, small: small.slice(0, 30), noName: noName.slice(0, 10), titles: titles.slice(0, 40), aria: aria.slice(0, 40)});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    out = {}
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1100)
        out[st] = json.loads(pg.evaluate(JS))
        print('---', st, len(out[st]['text']), 'small', len(out[st]['small']), 'noName', len(out[st]['noName']), flush=True)
    ctx.close()
    br.close()
    srv.shutdown()
pathlib.Path('/workspace/tmp/v3192_explore.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('saved')
