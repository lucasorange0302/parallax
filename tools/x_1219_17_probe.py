#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 사전 탐색 — 20화면 텍스트·머리글·버튼·작은 글자·누름 면 덤프(390·1280)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3202_probe'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

INFO = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({});
  const heads = [...vis.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(e => e.getBoundingClientRect().width > 1)
    .map(e => ({tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), t: e.innerText.trim().slice(0, 50)}));
  const btns = [...vis.querySelectorAll('button, a[href], [role=button], summary, label, input, select')].filter(e => {
    const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && !e.closest('[hidden]');
  }).map(e => { const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
    return {tag: e.tagName, cls: (e.className || '').toString().slice(0, 34), w: Math.round(r.width), h: Math.round(r.height),
      t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 36)}; });
  const small = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n; const seen = new Set();
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el);
    const fs = parseFloat(cs.fontSize);
    if (fs < 11) small.push({fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 30)});
  }
  return JSON.stringify({heads, btns, small, txt: vis.innerText});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        allinfo = {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            allinfo[st] = json.loads(pg.evaluate(INFO).encode('utf-8','replace').decode('utf-8'))
            (OUT / ('%d_%s.txt' % (w, st))).write_text(allinfo[st].get('txt', '').encode('utf-8','replace').decode('utf-8'), encoding='utf-8')
        (OUT / ('%d_info.json' % w)).write_text(json.dumps(allinfo, ensure_ascii=False).encode('utf-8','replace').decode('utf-8'), encoding='utf-8')
        print('done', w, 'errs', errs[:2], flush=True)
        ctx.close()
    br.close()
