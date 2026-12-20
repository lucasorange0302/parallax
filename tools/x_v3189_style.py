#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면 간 시각 규칙 실측 — 제목 크기·카드 모서리·여백·버튼 높이."""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = {heads: [], radii: [], gaps: [], btns: []};
  vis.forEach(s => {
    s.querySelectorAll('h1,h2,h3,h4,.panel-head h2,.sec-title,.card-title').forEach(h => {
      if (!h.offsetParent) return;
      const cs = getComputedStyle(h);
      out.heads.push({t: h.innerText.replace(/\s+/g,' ').trim().slice(0, 24), tag: h.tagName,
        fs: cs.fontSize, fw: cs.fontWeight, lh: cs.lineHeight, ls: cs.letterSpacing, c: h.className.slice(0,30)});
    });
    s.querySelectorAll('.card,.panel,.summary-card,.site-card,.ev-card,.dd-card,#today > *').forEach(c => {
      if (!c.offsetParent) return;
      const cs = getComputedStyle(c);
      out.radii.push({r: cs.borderTopLeftRadius, sh: cs.boxShadow.slice(0, 40), c: c.className.slice(0, 30)});
    });
    /* 세로 여백: 형제 사이 margin-top */
    s.querySelectorAll(':scope > *, .panel > *, .card > *').forEach(e => {
      if (!e.offsetParent) return;
      const cs = getComputedStyle(e);
      out.gaps.push({mt: cs.marginTop, mb: cs.marginBottom, c: e.className.slice(0, 26), tag: e.tagName});
    });
    s.querySelectorAll('button,.btn,a.btn,[role=button]').forEach(b => {
      if (!b.offsetParent) return;
      const r = b.getBoundingClientRect();
      if (!r.height) return;
      out.btns.push({h: Math.round(r.height), w: Math.round(r.width), t: b.innerText.replace(/\s+/g,' ').trim().slice(0,16), c: b.className.slice(0,26)});
    });
  });
  return JSON.stringify(out);
}"""


def top(counter, n=12):
    return counter.most_common(n)


def main():
    agg = {'heads': collections.Counter(), 'radii': collections.Counter(), 'btns': []}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(650)
                d = json.loads(pg.evaluate(PROBE))
                for hd in d['heads']:
                    agg['heads'][(hd['tag'], hd['fs'], hd['fw'], hd['lh'])] += 1
                for r in d['radii']:
                    agg['radii'][(r['r'], r['sh'][:26])] += 1
                for b in d['btns']:
                    agg['btns'].append((w, st, b['h'], b['w'], b['t'], b['c']))
            print(w, 'heads', json.dumps(top(agg['heads'], 14), ensure_ascii=False))
            print(w, 'radii', json.dumps(top(agg['radii'], 12), ensure_ascii=False))
            small = [x for x in agg['btns'] if x[0] == w and x[2] < 44]
            print(w, 'btns<44px', len(small), json.dumps(small[:18], ensure_ascii=False))
            agg['btns'] = []
            errs.clear()
            ctx.close()
        br.close()


main()
