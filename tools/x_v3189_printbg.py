#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""print 미디어에서 어두운 바탕을 가진 큰 상자 찾기(어디가 검게 찍히는지)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'local'
STATES = ['today', 'calendar', 'manual', 'records', 'mysky', 'catalog']

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const out = [];
  [...document.querySelectorAll('*')].forEach(e => {
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = e.getBoundingClientRect();
    if (r.width * r.height < 4000) return;
    const bg = parse(cs.backgroundColor);
    const img = cs.backgroundImage !== 'none' ? cs.backgroundImage.slice(0, 60) : '';
    const dark = bg && bg[3] > 0.4 && lum(bg) < 0.3;
    if (dark || (img && img !== 'none'))
      out.push({tag: e.tagName, c: (e.className || '').toString().slice(0, 34), bg: cs.backgroundColor,
                img, w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out.slice(0, 25));
}"""


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1000)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(400)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(800)
        print(st, pg.evaluate(JS)[:1200])
    srv.shutdown()
    ctx.close()
    br.close()
