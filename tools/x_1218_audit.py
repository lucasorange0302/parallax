#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 표기·접근성 실측: 잘린 글자 · 시각 꼴 · 머리글 순서 · 이름 없는 아이콘 버튼."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
DEV = [(int(a), int(b), c == '1') for a, b, c in
       [(x.split(':')[0], x.split(':')[1], x.split(':')[2]) for x in
        (sys.argv[2].split(',') if len(sys.argv) > 2 else ['390:844:1'])]]

JS = r"""() => {
  const out = {trunc: [], clock: {}, head: [], iconBtn: [], small: 0};
  const W = document.documentElement.clientWidth;
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (el.children.length) return;
    const t = (el.textContent || '').trim();
    if (!t) return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    if (el.closest('[hidden]')) return;
    const cs = getComputedStyle(el);
    const clip = cs.overflow !== 'visible' || cs.textOverflow === 'ellipsis';
    if (clip && el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0) {
      out.trunc.push({t: t.slice(0, 60), w: Math.round(el.clientWidth), sw: el.scrollWidth,
                      cls: (el.className || '').toString().slice(0, 40)});
    }
    const px = parseFloat(cs.fontSize);
    if (px && px < 11) out.small++;
  });
  const body = document.querySelector('section[data-view]:not([hidden])').innerText;
  const one = body.match(/(?<![\d:])\b\d:\d\d\b/g) || [];
  const two = body.match(/(?<![\d:])\b\d\d:\d\d\b/g) || [];
  out.clock = {one: one.slice(0, 12), nOne: one.length, two: two.slice(0, 6), nTwo: two.length};
  const hs = [...document.querySelectorAll('section[data-view]:not([hidden]) h1, section[data-view]:not([hidden]) h2, section[data-view]:not([hidden]) h3, section[data-view]:not([hidden]) h4, section[data-view]:not([hidden]) h5, section[data-view]:not([hidden]) h6')];
  let prev = 0;
  hs.forEach(h => {
    const lv = +h.tagName[1];
    if (prev && lv > prev + 1) out.head.push({skip: prev + '->' + lv, t: (h.textContent || '').trim().slice(0, 40)});
    prev = lv;
  });
  document.querySelectorAll('button, a[role=button], [role=button]').forEach(b => {
    const r = b.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const txt = (b.innerText || '').trim();
    const lab = (b.getAttribute('aria-label') || b.getAttribute('title') || '').trim();
    const name = (b.getAttribute('aria-labelledby') ? document.getElementById(b.getAttribute('aria-labelledby')) : null);
    if (!txt && !lab && !name) out.iconBtn.push((b.id || '') + '|' + (b.className || '').toString().slice(0, 40));
  });
  return JSON.stringify(out);
}"""

for (w, h, mob) in DEV:
    page = 'mobile.html' if mob else 'desktop.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        for v in VIEWS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(JS))
            print('#### %d %s trunc=%d small=%d clock1=%d clock2=%d headskip=%d icon=%d' %
                  (w, v, len(d['trunc']), d['small'], d['clock']['nOne'], d['clock']['nTwo'],
                   len(d['head']), len(d['iconBtn'])))
            if d['trunc']:
                print('  TRUNC', json.dumps(d['trunc'][:6], ensure_ascii=False)[:600])
            if d['clock']['one']:
                print('  CLOCK1', d['clock']['one'])
            if d['head']:
                print('  HEAD', json.dumps(d['head'][:4], ensure_ascii=False))
            if d['iconBtn']:
                print('  ICON', d['iconBtn'][:6])
        br.close()
