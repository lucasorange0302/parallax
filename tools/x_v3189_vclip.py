#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fs=21에서 세로로 잘리는 글자 — 무엇인지 보기(의도된 line-clamp 인지)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
STATES = ['today', 'catalog', 'news', 'board', 'learn', 'records', 'spacearchive', 'notices', 'mysky', 'sites']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t || e.clientHeight === 0) return;
    if (e.scrollHeight > e.clientHeight + 2) {
      const cs = getComputedStyle(e);
      out.push({c: (e.className || e.tagName).toString().slice(0, 40), t: t.slice(0, 40),
                sh: e.scrollHeight, ch: e.clientHeight, clamp: cs.webkitLineClamp, ov: cs.overflow});
    }
  }));
  return JSON.stringify(out.slice(0, 30));
}"""


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for fs in ['16', '21']:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                        init_extra="try{localStorage.setItem('ob.fs','%s');}catch(e){}" % fs)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(900)
                rows = json.loads(pg.evaluate(JS))
                if rows:
                    print('fs=%s %-13s %s' % (fs, st, json.dumps(rows[:6], ensure_ascii=False))[:600])
            errs.clear()
            ctx.close()
        br.close()


main()
