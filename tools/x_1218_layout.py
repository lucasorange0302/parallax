#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — 잘림·넘침·겹침·고아 줄 실측 (전 화면 × 5기기)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const clip = [], vclip = [], orphan = [], over = [];
  const de = document.documentElement;
  for (const s of vis) {
    for (const el of s.querySelectorAll('*')) {
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || cs.opacity === '0') continue;
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) continue;
      const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.nodeValue.trim()).map(n => n.nodeValue.trim()).join(' ');
      // 가로 잘림: overflow hidden + scrollWidth 큼
      if ((cs.overflowX === 'hidden' || cs.overflowX === 'clip') && el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 4) {
        clip.push([el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], el.clientWidth, el.scrollWidth, (el.innerText||'').replace(/\s+/g,' ').trim().slice(0,50)]);
      }
      if ((cs.overflowY === 'hidden' || cs.overflowY === 'clip') && el.scrollHeight > el.clientHeight + 3 && el.clientHeight > 4 && (el.innerText||'').trim()) {
        vclip.push([el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], el.clientHeight, el.scrollHeight, (el.innerText||'').replace(/\s+/g,' ').trim().slice(0,50)]);
      }
      // 마지막 줄 고아 (한 낱말만 남는 줄)
      if (own && !el.children.length && cs.display !== 'inline' ) {
        const range = document.createRange(); range.selectNodeContents(el);
        const rects = [...range.getClientRects()].filter(x => x.width > 1);
        if (rects.length > 1) {
          const tops = [...new Set(rects.map(x => Math.round(x.top)))];
          if (tops.length > 1) {
            const lastTop = tops[tops.length - 1];
            const lastW = rects.filter(x => Math.round(x.top) === lastTop).reduce((a, x) => Math.max(a, x.right), 0)
                        - rects.filter(x => Math.round(x.top) === lastTop).reduce((a, x) => Math.min(a, x.left), 1e9);
            const maxW = Math.max(...rects.map(x => x.width));
            if (lastW < maxW * 0.22) orphan.push([el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], Math.round(lastW), own.slice(0, 70)]);
          }
        }
      }
      if (r.right > de.clientWidth + 2) over.push([el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0], Math.round(r.right), own.slice(0,40)]);
    }
  }
  return {over: Math.max(0, de.scrollWidth - de.clientWidth), clip, vclip, orphan, right: over};
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(500)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700)
            d = pg.evaluate(PROBE)
            res['%s@%d' % (st, w)] = d
        ctx.close()
    br.close()

for key in sorted(res):
    d = res[key]
    parts = []
    if d['over']: parts.append('넘침 %d' % d['over'])
    if d['clip']: parts.append('가로잘림 %d' % len(d['clip']))
    if d['vclip']: parts.append('세로잘림 %d' % len(d['vclip']))
    if d['orphan']: parts.append('고아줄 %d' % len(d['orphan']))
    print(key, '·'.join(parts) if parts else 'OK')
    for c in d['clip'][:3]: print('     H', c)
    for c in d['vclip'][:3]: print('     V', c)
    for c in d['orphan'][:3]: print('     O', c)
json.dump(res, open(pathlib.Path(__file__).resolve().parent / 'out' / 'layout_1218.json', 'w'), ensure_ascii=False)
