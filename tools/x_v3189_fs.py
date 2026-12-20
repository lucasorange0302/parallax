#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""글자 크기 설정(14·16·21px)에서 20화면이 어떻게 되는지 — 넘침·잘린 글자."""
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
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const clip = [];
  [...vis].forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t || t.length > 80) return;
    if (e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
      clip.push({c: (e.className || '') + '|' + e.tagName, t: t.slice(0, 50), sw: e.scrollWidth, cw: e.clientWidth});
  }));
  const vclip = [...vis].reduce((a, s) => a + [...s.querySelectorAll('*')]
    .filter(e => e.children.length === 0 && (e.innerText || '').trim() && e.clientHeight > 0
                 && e.scrollHeight > e.clientHeight + 2).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), nclip: clip.length,
                         clip: clip.slice(0, 8), vclip});
}"""


def main():
    fs = sys.argv[1] if len(sys.argv) > 1 else '21'
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob,
                                        init_extra="try{localStorage.setItem('ob.fs','%s');}catch(e){}" % fs)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            print('==== fs=%s %dx%d font-size=%s' % (fs, w, h, pg.evaluate("getComputedStyle(document.documentElement).fontSize")))
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                d = json.loads(pg.evaluate(PROBE))
                if d['over'] or d['nclip'] or d['vclip']:
                    print(st, json.dumps(d, ensure_ascii=False)[:900], flush=True)
            errs.clear()
            ctx.close()
        br.close()


main()
