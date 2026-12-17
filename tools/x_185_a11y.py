#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 접근성 이름·중복 id·끊긴 aria 참조·머리글 단계·폼 라벨."""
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
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 4 && r.height > 4 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const res = {dupId: [], noName: [], badAria: [], imgs: [], heads: [], unlabeled: []};
  const ids = {};
  document.querySelectorAll('[id]').forEach(el => { ids[el.id] = (ids[el.id] || 0) + 1; });
  Object.keys(ids).forEach(id => { if (ids[id] > 1) res.dupId.push(id + ' x' + ids[id]); });
  document.querySelectorAll('button, a[href], [role="button"], input, select, textarea').forEach(el => {
    if (!vis(el)) return;
    const cls = (el.className || el.tagName).toString().slice(0, 28);
    if (el.tagName === 'INPUT' || el.tagName === 'SELECT' || el.tagName === 'TEXTAREA') {
      const t = el.type || el.tagName.toLowerCase();
      if (['hidden', 'submit', 'button', 'reset'].includes(t)) return;
      const lb = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.title
        || (el.id && document.querySelector('label[for="' + CSS.escape(el.id) + '"]'))
        || el.closest('label');
      if (!lb) res.unlabeled.push({cls, t, ph: el.placeholder || '', id: el.id});
      return;
    }
    const name = (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.title
      || (el.innerText || '').trim() || (el.querySelector('img') && el.querySelector('img').alt) || '');
    if (!name) res.noName.push({cls, t: el.tagName, id: el.id, html: el.outerHTML.slice(0, 90)});
  });
  document.querySelectorAll('[aria-controls], [aria-labelledby], [aria-describedby], [aria-owns]').forEach(el => {
    ['aria-controls', 'aria-labelledby', 'aria-describedby', 'aria-owns'].forEach(a => {
      const v = el.getAttribute(a); if (!v) return;
      v.split(/\s+/).forEach(id => { if (id && !document.getElementById(id)) res.badAria.push(a + '=' + id + ' @' + (el.className || el.tagName).toString().slice(0, 24)); });
    });
  });
  document.querySelectorAll('img').forEach(im => {
    if (!vis(im)) return;
    if (!im.hasAttribute('alt')) res.imgs.push({src: (im.getAttribute('src') || '').slice(-40), cls: im.className});
  });
  const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(vis)
    .map(h => ({lvl: +h.tagName[1], t: (h.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 20)}));
  let prev = 0;
  hs.forEach(h => { if (prev && h.lvl > prev + 1) res.heads.push(prev + '->' + h.lvl + ' ' + h.t); prev = h.lvl; });
  res.hs = hs.map(h => h.lvl + h.t.slice(0, 10));
  return JSON.stringify(res);
}"""

out = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(1280, 900, False), (390, 844, True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            out['%d_%s' % (w, st)] = json.loads(pg.evaluate(JS))
        ctx.close()
    br.close()

for w in (1280, 390):
    print('####', w)
    for st in STATES:
        d = out['%d_%s' % (w, st)]
        bits = []
        for k in ('dupId', 'noName', 'badAria', 'imgs', 'unlabeled', 'heads'):
            if d.get(k):
                bits.append('%s=%d' % (k, len(d[k])))
        print('%-13s %s' % (st, ' '.join(bits) or 'ok'))
    print('-- details')
    for st in STATES:
        d = out['%d_%s' % (w, st)]
        for k in ('dupId', 'noName', 'badAria', 'imgs', 'unlabeled', 'heads'):
            for it in d.get(k, [])[:4]:
                print('  ', st, k, json.dumps(it, ensure_ascii=False)[:150])
