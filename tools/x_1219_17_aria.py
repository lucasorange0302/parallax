#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 이름 없는 아이콘 버튼·링크(접근성 이름) 전수."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const al = e.getAttribute('aria-label') || '';
    const txt = (e.innerText || '').trim();
    const title = e.getAttribute('title') || '';
    const name = (al || txt || title || '').trim();
    const noLetter = !/[0-9A-Za-z가-힣]/.test(name);
    if (noLetter) out.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 32),
      w: Math.round(r.width), h: Math.round(r.height), txt: txt.slice(0, 12), al, title,
      imgalt: (e.querySelector('img') || {}).alt || '', svgtitle: e.querySelector('svg title') ? 'svgtitle' : ''});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        agg = {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            for r in json.loads(pg.evaluate(JS)):
                k = (st, r['tag'], r['id'], r['cls'], r['w'], r['h'], r['txt'], r['al'], r['title'], r['imgalt'])
                agg[k] = agg.get(k, 0) + 1
        print('===', w, len(agg))
        for k, n in sorted(agg.items()):
            print('  ', json.dumps(k, ensure_ascii=False), n)
        ctx.close()
    br.close()
