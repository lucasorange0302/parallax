#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""숫자·단위가 줄 끝에서 갈라지는 자리 찾기 — 20화면 × 5기기"""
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
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

SCAN = r"""() => {
  const UNIT = '점개곳명시분초일년월주배%°등광년';
  const bad = [];
  const walk = document.createTreeWalker(document.querySelector('section[data-view]:not([hidden])') || document.body,
                                         NodeFilter.SHOW_TEXT);
  const rng = document.createRange();
  let n = null;
  while ((n = walk.nextNode())) {
    const t = n.nodeValue;
    if (!t || !/[0-9]/.test(t)) continue;
    const el = n.parentElement;
    if (!el) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const box = el.getBoundingClientRect();
    if (box.width < 4 || box.height < 4) continue;
    let prevTop = null;
    for (let i = 0; i < t.length; i++) {
      rng.setStart(n, i); rng.setEnd(n, i + 1);
      const r = rng.getBoundingClientRect();
      if (!r.height) continue;
      const top = Math.round(r.top);
      if (prevTop !== null && Math.abs(top - prevTop) > 3) {
        const a = t[i - 1], b = t[i];
        const numBreak = (/[0-9]/.test(a) && /[0-9]/.test(b)) ||
                         (/[0-9]/.test(a) && UNIT.indexOf(b) >= 0) ||
                         (UNIT.indexOf(a) >= 0 && /[0-9]/.test(b));
        if (numBreak) bad.push({ txt: t.slice(Math.max(0, i - 12), i + 8), at: a + '|' + b,
                                 cls: (el.className || el.tagName).toString().slice(0, 40) });
      }
      prevTop = top;
    }
  }
  return JSON.stringify(bad.slice(0, 12));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    total = 0
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in DEVICES:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
                hits = {}
                for v in VIEWS:
                    pg.evaluate("location.hash='#%s'" % v)
                    pg.wait_for_timeout(900 if v not in ('live', 'skymap', 'sites') else 1600)
                    got = json.loads(pg.evaluate(SCAN))
                    if got:
                        hits[v] = got
                print('[%dx%d] %s — %d 화면에서 %d곳' % (w, h, page, len(hits), sum(len(x) for x in hits.values())))
                for k, v in hits.items():
                    print('   %-12s %s' % (k, json.dumps(v, ensure_ascii=False)[:400]))
                total += sum(len(x) for x in hits.values())
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()
    print('합계', total)


if __name__ == '__main__':
    main()
