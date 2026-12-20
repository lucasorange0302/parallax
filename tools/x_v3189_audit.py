#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.189 사전 점검 — 수정 전/후 실서버 20화면 × 5기기 넘침·콘솔·깨진 그림·잘린 글자."""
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
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const broken = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  const clip = [];
  [...vis].forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t || t.length > 60) return;
    if (e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0)
      clip.push({sel: e.className + '|' + e.tagName, t: t.slice(0, 40), sw: e.scrollWidth, cw: e.clientWidth});
  }));
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: broken,
                         clip: clip.slice(0, 6), nclip: clip.length});
}"""


def main():
    bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in DEVICES:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            rows = []
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                d = json.loads(pg.evaluate(PROBE))
                if d['over'] or d['imgs'] or d['nclip'] or errs:
                    bad += 1
                    rows.append({'st': st, 'd': d, 'errs': errs[:3]})
            print('%dx%d %s' % (w, h, json.dumps(rows, ensure_ascii=False)[:1500]), flush=True)
            errs.clear()
            ctx.close()
        br.close()
    print('BAD', bad)


main()
