#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 이름 없는(아이콘만) 버튼 · aria-label 없는 조작."""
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

PROBE = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return '[]';
  const out = [];
  root.querySelectorAll('button, a[href], [role=button]').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    const txt = (el.textContent || '').replace(/[\s\uFE0F]/g, '');
    const lbl = (el.getAttribute('aria-label') || '').trim();
    const ttl = (el.getAttribute('title') || '').trim();
    const emojiOnly = txt && !/[0-9A-Za-z가-힣]/.test(txt);
    if ((emojiOnly || !txt) && !lbl && !ttl) {
      out.push({cls: (el.className || el.tagName).toString().slice(0, 40), t: txt.slice(0, 6),
        w: Math.round(r.width), h: Math.round(r.height)});
    }
  });
  return JSON.stringify(out.slice(0, 10));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob, page) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
            ctx, pg, _ = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('####', w)
            for st in VIEWS:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(450)
                r = pg.evaluate(PROBE)
                if r and r != '[]':
                    print(' ', st, r[:400])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
