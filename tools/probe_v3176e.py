#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 모드 — 파란 우세 색이 남아 있는지 전 화면 실측"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

JS = r"""() => {
  const bad = [];
  const bluish = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const [r, g, b] = m.map(Number); const a = m.length > 3 ? Number(m[3]) : 1;
    if (a < 0.2) return null; return (b > r + 25 && b > g + 10) ? { r, g, b, a } : null; };
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const hits = [];
    const c = bluish(cs.color); if (c) hits.push('color ' + cs.color);
    const b = bluish(cs.backgroundColor); if (b) hits.push('bg ' + cs.backgroundColor);
    ['borderTopColor', 'borderLeftColor', 'borderBottomColor', 'borderRightColor'].forEach(k => {
      const v = bluish(cs[k]); if (v && parseFloat(cs.borderTopWidth) + parseFloat(cs.borderLeftWidth) > 0) hits.push(k + ' ' + cs[k]); });
    const bi = cs.backgroundImage;
    if (bi && bi.includes('gradient')) { const m = bi.match(/rgb[a]?\([^)]+\)/g) || [];
      const bb = m.filter(x => bluish(x)); if (bb.length) hits.push('grad ' + bb.slice(0, 2).join(' ')); }
    if (cs.boxShadow && cs.boxShadow !== 'none') { const m = cs.boxShadow.match(/rgb[a]?\([^)]+\)/g) || [];
      const bb = m.filter(x => bluish(x)); if (bb.length) hits.push('shadow ' + bb[0]); }
    if (hits.length) bad.push({ cls: (el.className || el.tagName).toString().slice(0, 40), t: (el.textContent || '').trim().slice(0, 22), hits: hits.slice(0, 2) });
  });
  /* SVG fill/stroke */
  document.querySelectorAll('section[data-view]:not([hidden]) svg *').forEach(el => {
    const cs = getComputedStyle(el);
    const f = cs.fill, s = cs.stroke;
    if (f && f !== 'none' && bluish(f)) bad.push({ cls: 'svg fill', t: el.tagName, hits: [f] });
    else if (s && s !== 'none' && bluish(s)) bad.push({ cls: 'svg stroke', t: el.tagName, hits: [s] });
  });
  return JSON.stringify({ n: bad.length, bad: bad.slice(0, 24), red: document.documentElement.getAttribute('data-red') || document.body.className });
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(1200)
                pg.keyboard.press('r')
                pg.wait_for_timeout(600)
                st = pg.evaluate("() => ({ red: document.documentElement.getAttribute('data-red'), cls: document.body.className, ls: localStorage.getItem('bw.red') })")
                print('[%dx%d] red mode %s' % (w, h, st))
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1800)
                    r = json.loads(pg.evaluate(JS))
                    print('  #%-12s n %d  %s' % (v, r['n'], json.dumps(r['bad'][:6], ensure_ascii=False)))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
