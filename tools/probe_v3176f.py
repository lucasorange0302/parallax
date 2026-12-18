#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 파란 색 자리 찾기 — 어느 화면·어느 상자 안인지"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'calendar', 'sites', 'learn', 'guide']
JS = r"""() => {
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null; return (b > r + 25 && b > g + 10) ? String(c) : null; };
  const path = el => { const p = []; let e = el; for (let i = 0; i < 5 && e; i++, e = e.parentElement) {
      if (!e.tagName) break; p.push(e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') : '')); }
    return p.join(' < '); };
  const hits = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const list = [];
    ['color', 'backgroundColor', 'fill', 'stroke'].forEach(k => { const v = bluish(cs[k]); if (v) list.push(k + '=' + v); });
    if (cs.boxShadow && cs.boxShadow !== 'none') (cs.boxShadow.match(/rgb[a]?\([^)]+\)/g) || []).forEach(x => { if (bluish(x)) list.push('shadow=' + x); });
    if (list.length) hits.push({ p: path(el), v: list.slice(0, 2), box: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)] });
  });
  const toast = document.querySelector('#toast');
  return JSON.stringify({ n: hits.length, hits: hits.slice(0, 14), toast: toast ? toast.textContent : null });
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1200)
            pg.keyboard.press('r')
            pg.wait_for_timeout(700)
            print('toast:', pg.evaluate("() => { const t = document.getElementById('toast'); return t ? t.textContent : null; }"))
            for v in STATES:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(900 if v != 'sites' else 2200)
                r = json.loads(pg.evaluate(JS))
                print('=== #%s n %d' % (v, r['n']))
                for h in r['hits']:
                    print('   %-70s %s %s' % (h['p'][:70], h['v'], h['box']))
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
