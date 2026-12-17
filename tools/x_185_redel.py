#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 레드라이트에서 붉지 않은 '글자·테두리·바탕' 색을 요소 단위로 찾습니다.
   (사진·이모지·캔버스는 뺍니다 — 그림은 붉게 바꿀 수 없습니다)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const rgb = c => { const m = (c || '').match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(parseFloat); return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const cool = (c, minA) => c && c.a >= minA && (c.b > c.r + 20 || c.g > c.r + 20) && Math.max(c.r, c.g, c.b) > 40;
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '{}';
  const out = {txt: [], bd: [], bg: []};
  sec.querySelectorAll('*').forEach(el => {
    if (el.tagName === 'IMG' || el.tagName === 'CANVAS' || el.tagName === 'svg' || el.closest('svg')) return;
    const r = el.getBoundingClientRect();
    if (r.width < 6 || r.height < 6) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return;
    const cls = (el.className || el.tagName).toString().slice(0, 30);
    const t = (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 22);
    const c = rgb(s.color);
    if (cool(c, 0.5) && t) out.txt.push({cls, t, c: s.color, fs: s.fontSize});
    const bc = rgb(s.borderTopColor);
    if (cool(bc, 0.15) && parseFloat(s.borderTopWidth) > 0) out.bd.push({cls, t, c: s.borderTopColor});
    const bgc = rgb(s.backgroundColor);
    if (cool(bgc, 0.15)) out.bg.push({cls, t, c: s.backgroundColor, w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out);
}"""

tot = {'txt': [], 'bd': [], 'bg': []}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 900, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.evaluate("() => { document.body.classList.add('red'); }")
        pg.wait_for_timeout(600)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(JS))
            for k in tot:
                for it in d.get(k, []):
                    it['st'] = st
                    it['w'] = w
                    tot[k].append(it)
        ctx.close()
    br.close()

for k in ('txt', 'bd', 'bg'):
    seen = {}
    for it in tot[k]:
        key = (it['cls'], it['c'])
        seen.setdefault(key, {'n': 0, 'st': set(), 't': it['t'], 'cls': it['cls'], 'c': it['c']})
        seen[key]['n'] += 1
        seen[key]['st'].add(it['st'])
    print('\n==== %s  종류 %d · 전체 %d' % (k, len(seen), len(tot[k])))
    for key, v in sorted(seen.items(), key=lambda x: -x[1]['n'])[:25]:
        print('  %-30s %-26s x%-4d %s | %s' % (v['cls'], v['c'], v['n'], ','.join(sorted(v['st']))[:40], v['t']))
