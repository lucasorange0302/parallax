#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""줄 끝에 한두 글자만 남는 「외톨이 줄」 찾기 — 20화면 × 390/1280"""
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

SCAN = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return '[]';
  const out = [];
  const seen = new Set();
  root.querySelectorAll('p, li, .section-sub, .panel-head, .card, .note, .hint, .hero-sub, .kb-note, .skc-note, .krl-note, [class*="note"], [class*="sub"]').forEach(el => {
    if (!el.textContent || el.textContent.trim().length < 12) return;
    if (el.querySelector('p,li,div,button,a,img,svg,canvas,select,input')) {
      // 자식 블록이 있으면 글자 노드만 직접 대상으로
    }
    const rng = document.createRange();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const lines = [];
    let t;
    while ((t = walker.nextNode())) {
      for (let i = 0; i < t.nodeValue.length; i++) {
        rng.setStart(t, i); rng.setEnd(t, i + 1);
        const b = rng.getBoundingClientRect();
        if (!b.height) continue;
        const y = Math.round(b.y);
        let L = lines.find(l => Math.abs(l.y - y) < 5);
        if (!L) { L = { y: y, s: '', n: 0 }; lines.push(L); }
        L.s += t.nodeValue[i]; L.n++;
      }
    }
    if (lines.length < 2) return;
    const last = lines[lines.length - 1].s.trim();
    const prev = lines[lines.length - 2].s.trim();
    if (last.length <= 2 && last.length > 0) {
      const key = el.className + '|' + last;
      if (seen.has(key)) return;
      seen.add(key);
      const r = el.getBoundingClientRect();
      out.push({ cls: (el.className || el.tagName).toString().slice(0, 40), last: last,
                 prevTail: prev.slice(-18), w: Math.round(r.width),
                 txt: el.textContent.replace(/\s+/g, ' ').trim().slice(0, 70) });
    }
  });
  return JSON.stringify(out.slice(0, 15));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    total = 0
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
                for v in VIEWS:
                    pg.evaluate("location.hash='#%s'" % v)
                    pg.wait_for_timeout(1000 if v not in ('live', 'skymap', 'sites') else 1700)
                    got = json.loads(pg.evaluate(SCAN))
                    if got:
                        print('[%d] %s — %d곳' % (w, v, len(got)))
                        for g in got:
                            print('    %-26s | ...%s | +%s | w=%d | %s' % (g['cls'], g['prevTail'], g['last'], g['w'], g['txt']))
                        total += len(got)
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()
    print('합계', total)


if __name__ == '__main__':
    main()
