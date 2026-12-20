#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 데스크톱 포인터·키보드·대비 실측."""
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

JS_CURSOR = r"""() => {
  const out = [];
  document.querySelectorAll('section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a[href], section[data-view]:not([hidden]) [onclick], section[data-view]:not([hidden]) summary').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 6 || r.height < 6) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.pointerEvents === 'none') return;
    if (cs.cursor !== 'pointer') out.push(((el.id || '') + '|' + (el.className || '').toString()).slice(0, 60) + '|' + (el.innerText || '').trim().slice(0, 20));
  });
  return JSON.stringify(out);
}"""

JS_CONTRAST = r"""() => {
  function lum(c) {
    const m = c.match(/[\d.]+/g); if (!m) return null;
    const v = m.slice(0, 3).map(x => { x = +x / 255; return x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); });
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2];
  }
  function bg(el) {
    for (let p = el; p; p = p.parentElement) {
      const c = getComputedStyle(p).backgroundColor;
      if (c && c !== 'rgba(0, 0, 0, 0)' && !/rgba\(.*,\s*0\)/.test(c)) return c;
    }
    return 'rgb(8,12,24)';
  }
  const bad = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (el.children.length) return;
    const t = (el.textContent || '').trim(); if (t.length < 2) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
    const px = parseFloat(cs.fontSize) || 13;
    const L1 = lum(cs.color), L2 = lum(bg(el));
    if (L1 == null || L2 == null) return;
    const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    const need = px >= 18.66 ? 3 : (px >= 14 && +cs.fontWeight >= 700 ? 3 : 4.5);
    if (ratio < need) bad.push({r: +ratio.toFixed(2), px: +px.toFixed(1), t: t.slice(0, 18), cls: (el.className || '').toString().slice(0, 30)});
  });
  const byCls = {};
  bad.forEach(b => { const k = b.cls || '(none)'; byCls[k] = byCls[k] || {n: 0, min: 9, ex: b.t}; byCls[k].n++; byCls[k].min = Math.min(byCls[k].min, b.r); });
  return JSON.stringify({n: bad.length, byCls, ex: bad.slice(0, 10)});
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE or '', 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    for v in VIEWS:
        pg.evaluate("v => { location.hash = '#' + v; }", v)
        pg.wait_for_timeout(700)
        c = json.loads(pg.evaluate(JS_CURSOR))
        k = json.loads(pg.evaluate(JS_CONTRAST))
        print('####', v, 'cursor!=pointer:', len(c), 'contrast-fail:', k['n'])
        if c:
            print('  CUR', json.dumps(c[:5], ensure_ascii=False)[:400])
        if k['n']:
            print('  CON', json.dumps(k['byCls'], ensure_ascii=False)[:500])
    # 키보드 포커스 테두리 — 20개 탭 이동
    pg.evaluate("() => { location.hash = '#today'; }")
    pg.wait_for_timeout(900)
    nofocus = []
    for i in range(40):
        pg.keyboard.press('Tab')
        d = json.loads(pg.evaluate("""() => { const a = document.activeElement; if (!a || a === document.body) return '{}';
          const cs = getComputedStyle(a);
          return JSON.stringify({t: (a.innerText || a.getAttribute('aria-label') || a.id || a.tagName).slice(0, 24),
            o: cs.outlineStyle + '/' + cs.outlineWidth + '/' + cs.boxShadow.slice(0, 24), cls: (a.className || '').toString().slice(0, 30)});}"""))
        if d and (('none' in d['o'].split('/')[0]) and d['o'].split('/')[1] in ('0px', '')) and ('inset' not in d['o'][-30:]):
            nofocus.append(d)
    print('#### focus no ring', len(nofocus), json.dumps(nofocus[:8], ensure_ascii=False)[:600])
    br.close()
