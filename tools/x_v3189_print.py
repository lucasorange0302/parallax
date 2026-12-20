#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""인쇄 모양 — print 미디어로 그린 화면을 그림으로 남기고, 흰 바탕 위 밝은 글자를 찾기."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const bad = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t) return;
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const c = parse(cs.color);
    if (!c) return;
    const L = lum(c);
    if (L > 0.45) bad.push({c: (e.className || e.tagName).toString().slice(0, 34), t: t.slice(0, 26), L: +L.toFixed(2)});
  }));
  return JSON.stringify({n: bad.length, sample: bad.slice(0, 10)});
}"""


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(600)
    print(pg.evaluate(JS))
    pg.screenshot(path=str(OUT / 'print_today_390.png'), full_page=True)
    pg.pdf(path=str(OUT / 'print_today_390.pdf'), format='A4', print_background=True)
    print('pdf saved')
    ctx.close()
    br.close()
