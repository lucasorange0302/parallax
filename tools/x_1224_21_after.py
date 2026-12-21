#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.224 실서버 확인 — 「오늘 밤」 11px 미만 글자·지수 칸 44px·「지금」 44px 실측 + 스크린샷(Vercel·GitHub Pages)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3224')
OUT.mkdir(parents=True, exist_ok=True)
SITES = {'vercel': 'https://parallax-kr.vercel.app', 'pages': 'https://lucasorange0302.github.io/parallax'}

SMALL = """() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push(fs + ':' + (el.className || el.tagName) + ':' + t.slice(0, 12));
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 6)});
}"""
CCS = """() => {
  const sc = [...document.querySelectorAll('button.cc-sc')].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  const note = document.querySelector('.cc-score-note');
  const b = document.getElementById('btnNow'); const r = b ? b.getBoundingClientRect() : null;
  return JSON.stringify({n: sc.length, sizes: [...new Set(sc.map(e => { const q = e.getBoundingClientRect(); return Math.round(q.width) + 'x' + Math.round(q.height); }))],
    fs: sc.length ? parseFloat(getComputedStyle(sc[0]).fontSize) : null, noteFs: note ? parseFloat(getComputedStyle(note).fontSize) : null,
    btn: r ? [Math.round(r.width), Math.round(r.height), parseFloat(getComputedStyle(b).fontSize)] : null,
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in SITES.items():
        res[tag] = {}
        for w, h, mob in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(2500)
            res[tag]['%d' % w] = {'small': json.loads(pg.evaluate(SMALL)), 'cc': json.loads(pg.evaluate(CCS)), 'errs': errs[:1]}
            pg.screenshot(path=str(OUT / ('%s_today_%d.png' % (tag, w))))
            if w == 390:
                pg.evaluate("()=>{ const e=document.querySelector('.cc-scores'); if(e) e.scrollIntoView({block:'center'}); }")
                pg.wait_for_timeout(450)
                pg.screenshot(path=str(OUT / ('%s_cc_390.png' % tag)))
            ctx.close()
    br.close()
(OUT / 'measure_after.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for tag in res:
    for w, v in res[tag].items():
        print(tag, w, 'small', v['small']['n'], 'cc', json.dumps(v['cc'], ensure_ascii=False), 'errs', v['errs'])
