#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.194 — 디자인·UI 실측 탐색: 머리글 위계·여백 리듬·누름 피드백·전환·카드 마감."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

HEAD = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '{}';
  const out = {view: vis.getAttribute('data-view')};
  // view 머리글 영역: section 의 첫 자식들 중 heading 을 포함한 것
  const kids = [...vis.children].filter(e => { const r = e.getBoundingClientRect(); return r.height > 4; });
  out.kids = kids.slice(0, 3).map(e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    const h = e.querySelector('h1, h2, h3, .eyebrow, p');
    return {cls: (e.className || e.tagName).toString().slice(0, 40), top: Math.round(r.top + scrollY), h: Math.round(r.height),
            mt: cs.marginTop, mb: cs.marginBottom, pt: cs.paddingTop, pb: cs.paddingBottom};
  });
  const h2 = vis.querySelector('h1, h2');
  if (h2) { const cs = getComputedStyle(h2); const r = h2.getBoundingClientRect();
    out.h2 = {t: h2.innerText.replace(/\s+/g, ' ').trim().slice(0, 28), fs: cs.fontSize, fw: cs.fontWeight, lh: cs.lineHeight, ls: cs.letterSpacing, mt: cs.marginTop, mb: cs.marginBottom, w: Math.round(r.width), h: Math.round(r.height)}; }
  const eb = vis.querySelector('.eyebrow');
  if (eb) { const cs = getComputedStyle(eb); const r = eb.getBoundingClientRect();
    out.eb = {t: eb.innerText.replace(/\s+/g, ' ').trim().slice(0, 24), fs: cs.fontSize, fw: cs.fontWeight, ls: cs.letterSpacing, color: cs.color, mb: cs.marginBottom, h: Math.round(r.height), visible: r.height > 0}; }
  const p = vis.querySelector('.view-sub, .sub, .lead, p.sub, h1 + p, h2 + p, .eyebrow + h1 + p, section p');
  if (p) { const cs = getComputedStyle(p); out.lead = {fs: cs.fontSize, lh: cs.lineHeight, color: cs.color, mb: cs.marginBottom}; }
  return JSON.stringify(out);
}"""

ACT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  if (!vis) return '{}';
  const rows = [];
  vis.querySelectorAll('button, a, [role=button], .chip, .card, summary').forEach(e => {
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    const td = cs.transitionDuration.split(',').map(s => parseFloat(s) || 0);
    const tp = cs.transitionProperty;
    const cls = (e.className || e.tagName).toString();
    const name = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || '').replace(/\s+/g, ' ').trim().slice(0, 30);
    rows.push({c: cls.slice(0, 46), t: name, h: Math.round(r.height), w: Math.round(r.width),
      tr: Math.max(...td), tp: tp.slice(0, 46), cur: cs.cursor, ta: cs.touchAction,
      bg: cs.backgroundColor.slice(0, 24), rad: cs.borderTopLeftRadius,
      bd: cs.borderTopWidth + ' ' + cs.borderTopColor.slice(0, 22)});
  });
  return JSON.stringify(rows);
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1400)
            no_tr = collections.Counter()
            cls_tr = collections.defaultdict(collections.Counter)
            rads = collections.Counter()
            gaps = collections.Counter()
            btn_rad = collections.Counter()
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(750)
                hd = json.loads(pg.evaluate(HEAD))
                print('== %d %s %s' % (w, st, json.dumps(hd, ensure_ascii=True)[:640]), flush=True)
                rows = json.loads(pg.evaluate(ACT))
                for r in rows:
                    key = r['c'].split(' ')[0] or 'TR'
                    cls_tr[key][round(r['tr'], 2)] += 1
                    if r['tr'] == 0:
                        no_tr[key] += 1
                    if r['c'].split(' ')[0] in ('chip', 'btn', 'card', 'panel') or 'btn' in key or 'chip' in key:
                        btn_rad[r['rad']] += 1
            print('== %d transition=0 by class:' % w, no_tr.most_common(20), flush=True)
            print('== %d class -> tr durations:' % w)
            for k, v in sorted(cls_tr.items(), key=lambda kv: -sum(kv[1].values()))[:24]:
                print('   ', k, dict(v))
            print('== %d btn/chip rad:' % w, btn_rad.most_common(10), flush=True)
            ctx.close()
        br.close()
        srv.shutdown()


main()
