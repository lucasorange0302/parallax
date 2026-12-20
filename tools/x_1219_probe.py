#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21시 — 터치 목표(44) · 숫자 정렬(tabular-nums) · 카드 여백 후보 찾기."""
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

TAP = r"""() => {
  const out = {};
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return 'null';
  root.querySelectorAll('button, a[href], [role=button], input, select, summary').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (r.height < 44 || r.width < 44) {
      const key = Math.round(r.width) + 'x' + Math.round(r.height) + '  ' + (el.className || el.tagName).toString().slice(0, 46);
      (out[key] = out[key] || {n: 0, txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 26), tag: el.tagName}).n++;
    }
  });
  return JSON.stringify(Object.entries(out).sort((a, b) => b[1].n - a[1].n).slice(0, 14));
}"""

# 숫자가 들어간 잎 노드에서 tabular-nums 여부
NUMS = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return 'null';
  let dig = 0, tab = 0;
  const miss = {};
  root.querySelectorAll('*').forEach(el => {
    if (!el.childNodes.length) return;
    let txt = '';
    el.childNodes.forEach(n => { if (n.nodeType === 3) txt += n.textContent; });
    txt = txt.trim();
    if (!/\d/.test(txt) || txt.length < 1) return;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    dig++;
    const fv = getComputedStyle(el).fontVariantNumeric || '';
    if (fv.indexOf('tabular') >= 0) { tab++; return; }
    const key = (el.className || el.tagName).toString().slice(0, 44);
    (miss[key] = miss[key] || {n: 0, t: txt.slice(0, 22)}).n++;
  });
  return JSON.stringify({dig, tab, miss: Object.entries(miss).sort((a, b) => b[1].n - a[1].n).slice(0, 10)});
}"""

PAD = r"""() => {
  const root = document.querySelector('section[data-view]:not([hidden])');
  if (!root) return 'null';
  const out = {};
  root.querySelectorAll('.card, [class*="card"], .panel, [class*="-row"], [class*="item"]').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 40 || r.height < 20) return;
    const cs = getComputedStyle(el);
    const key = cs.padding + ' | r' + cs.borderRadius + ' | ' + (el.className || '').toString().slice(0, 40);
    (out[key] = out[key] || {n: 0}).n++;
  });
  return JSON.stringify(Object.entries(out).sort((a, b) => b[1].n - a[1].n).slice(0, 12));
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            print('#####', w, page)
            for st in VIEWS:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(450)
                if w == 390:
                    t = pg.evaluate(TAP)
                    if t and t != 'null' and json.loads(t):
                        print(' TAP', st, t[:600])
                n = pg.evaluate(NUMS)
                if n and n != 'null':
                    d = json.loads(n)
                    print(' NUM', st, 'dig', d['dig'], 'tab', d['tab'], json.dumps(d['miss'][:3], ensure_ascii=False)[:300])
                if w == 1280 and st in ('today', 'calendar', 'sites', 'catalog'):
                    print(' PAD', st, pg.evaluate(PAD)[:500])
            if errs:
                print(' ERRS', errs[:2])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
