#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 지도 명소 마커 누름 면(지역/명소 함께 보기) 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

JS = r"""() => {
  const svg = document.querySelector('#krMap'); if (!svg) return JSON.stringify(null);
  const r0 = svg.getBoundingClientRect();
  const map = {};
  const one = (sel) => [...svg.querySelectorAll(sel)].map(g => {
    const r = g.getBoundingClientRect();
    const dot = g.querySelector('.kr-dot'); const halo = g.querySelector('.kr-halo');
    return {k: g.getAttribute('data-kr'), w: +r.width.toFixed(1), h: +r.height.toFixed(1),
      dotR: dot ? +(dot.getBoundingClientRect().width / 2).toFixed(2) : 0,
      haloW: halo ? +halo.getBoundingClientRect().width.toFixed(1) : 0};
  });
  map.svgW = +r0.width.toFixed(1);
  map.reg = one('.kr-reg'); map.site = one('.kr-site');
  return JSON.stringify(map);
}"""

srv = None
if BASE == 'local':
    _srv, BASE = T.local_server(); srv = _srv

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        d = json.loads(pg.evaluate(JS))
        print('===', w, 'svgW', d['svgW'], 'reg', len(d['reg']), 'site', len(d['site']))
        print('  reg min w/h', min(x['w'] for x in d['reg']), min(x['h'] for x in d['reg']), 'haloW', d['reg'][0]['haloW'], 'dotR', d['reg'][0]['dotR'])
        print('  site min w/h', min(x['w'] for x in d['site']), min(x['h'] for x in d['site']), 'haloW', d['site'][0]['haloW'], 'dotR', d['site'][0]['dotR'])
        # toggle 함께 보기
        try:
            pg.click('text=함께 보기')
            pg.wait_for_timeout(900)
            d = json.loads(pg.evaluate(JS))
            print('  after toggle: reg', len(d['reg']), 'site', len(d['site']), 'site h', sorted(set(x['h'] for x in d['site']))[:5], 'site w', sorted(set(x['w'] for x in d['site']))[:5])
        except Exception as e:
            print('  toggle err', str(e)[:100])
        ctx.close()
    br.close()
