#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 — 전국 관측 지수 지도 마커(시·도 17 · 명소 34 · 함께 보기) 실제 누를 수 있는 넓이 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3206'); OUT.mkdir(parents=True, exist_ok=True)

MEASURE = r"""(layer) => {
  const svg = document.querySelector('#krMap');
  if (!svg) return JSON.stringify({err: 'no svg'});
  const r = svg.getBoundingClientRect();
  const els = [...svg.querySelectorAll('.kr-pt')].filter(g => g.getClientRects().length);
  const out = [];
  for (const g of els) {
    const c = g.querySelector('.kr-dot').getBoundingClientRect();
    const cx = c.left + c.width / 2, cy = c.top + c.height / 2;
    if (cx < 2 || cy < 2 || cx > innerWidth - 2 || cy > innerHeight - 2) { out.push({id: g.getAttribute('data-kr'), off: true}); continue; }
    let n = 0, wrong = 0;
    const R = 34;
    for (let dx = -R; dx <= R; dx += 1) for (let dy = -R; dy <= R; dy += 1) {
      const e = document.elementFromPoint(cx + dx, cy + dy);
      const h = e && e.closest ? e.closest('.kr-pt') : null;
      if (h === g) n += 1; else if (h && Math.abs(dx) <= 6 && Math.abs(dy) <= 6) wrong += 1;
    }
    const ce = document.elementFromPoint(cx, cy); const ch = ce && ce.closest ? ce.closest('.kr-pt') : null;
    const hr = g.querySelector('.kr-hit').getBoundingClientRect();
    out.push({id: g.getAttribute('data-kr'), name: g.getAttribute('aria-label'), area: n,
      dia: Math.round(2 * Math.sqrt(n / Math.PI) * 10) / 10, hitBox: [Math.round(hr.width), Math.round(hr.height)],
      centerHits: ch === g, centerOther: ch && ch !== g ? ch.getAttribute('data-kr') : null, wrongNear: wrong});
  }
  return JSON.stringify({svgW: Math.round(r.width), svgH: Math.round(r.height), layer, marks: out});
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1800)
        pg.evaluate("() => { const m = document.querySelector('#krMap'); if (m) m.scrollIntoView({block: 'center', behavior: 'instant'}); }")
        pg.wait_for_timeout(400)
        for layer in ['region', 'site', 'both']:
            pg.evaluate("(l) => { const b = document.querySelector('[data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
            pg.wait_for_timeout(500)
            d = json.loads(pg.evaluate(MEASURE, layer))
            ms = [m for m in d.get('marks', []) if not m.get('off')]
            small = [m for m in ms if m['dia'] < 24]
            center_bad = [m for m in ms if not m.get('centerHits')]
            res['%d_%s' % (w, layer)] = d
            print('%4d %-7s svg %d | marks %d | dia<24 %2d | min %.1f (%s) | center wrong %d %s' % (
                w, layer, d.get('svgW', 0), len(ms), len(small), min([m['dia'] for m in ms] or [0]),
                (min(ms, key=lambda x: x['dia'])['name'] if ms else ''), len(center_bad),
                ','.join('%s:%s→%s' % (m['name'], m['id'], m.get('centerOther')) for m in center_bad[:4])), flush=True)
            for m in sorted(ms, key=lambda x: x['dia'])[:6]:
                print('     %.1fpx  area %4d  hitBox %sx%s  %s  %s' % (m['dia'], m['area'], m['hitBox'][0], m['hitBox'][1], m['id'], m['name']), flush=True)
        ctx.close()
    br.close()
(OUT / 'map_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')
