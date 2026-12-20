#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문단 한 줄 길이(측도) 실측 — 1280·768·390에서 소개·설명 문단의 폭과 한 줄 글자 수."""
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
  const out = [];
  vis.forEach(s => [...s.querySelectorAll('p, .intro, .sec-intro, .panel-note, .lead')].forEach(p => {
    if (!p.offsetParent) return;
    const t = (p.innerText || '').trim();
    if (t.length < 40) return;
    const cs = getComputedStyle(p);
    const rect = p.getBoundingClientRect();
    const fs = parseFloat(cs.fontSize);
    const lh = parseFloat(cs.lineHeight) || fs * 1.5;
    const lines = Math.max(1, Math.round(p.scrollHeight / lh));
    /* 한글 글자 폭 ≈ fontSize */
    const perLine = Math.round(rect.width / (fs * 0.98));
    out.push({c: (p.className || p.tagName).slice(0, 24), w: Math.round(rect.width), fs,
              lines, perLine, n: t.length, t: t.slice(0, 30)});
  }));
  return JSON.stringify(out);
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            rows = []
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(600)
                for r in json.loads(pg.evaluate(PROBE)):
                    r['st'] = st
                    rows.append(r)
            rows.sort(key=lambda r: -r['perLine'])
            print('==== %d  (문단 %d개)' % (w, len(rows)))
            for r in rows[:14]:
                print('  %-12s w=%4d fs=%4.1f perLine=%3d lines=%2d n=%3d  %s' %
                      (r['st'], r['w'], r['fs'], r['perLine'], r['lines'], r['n'], r['t']), flush=True)
            errs.clear()
            ctx.close()
        br.close()


main()
