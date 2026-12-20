#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 06시 — 레드라이트 모드에 남은 푸른·초록 빛 실측."""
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
INIT = "try { localStorage.setItem('ob.red','true'); localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}"

JS = r"""() => {
  const SEC = document.querySelector('section[data-view]:not([hidden])');
  if (!SEC) return '[]';
  function parse(c) {
    if (!c) return null;
    if (c === 'transparent' || c === 'rgba(0, 0, 0, 0)') return null;
    let m = c.match(/^rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)$/);
    if (m) return {r: +m[1], g: +m[2], b: +m[3], a: m[4] == null ? 1 : +m[4]};
    m = c.match(/^color\(srgb ([\d.]+) ([\d.]+) ([\d.]+)(?:\s*\/\s*([\d.]+))?\)$/);
    if (m) return {r: +m[1] * 255, g: +m[2] * 255, b: +m[3] * 255, a: m[4] == null ? 1 : +m[4]};
    return null;
  }
  function leak(c) {
    const p = parse(c);
    if (!p || p.a < 0.35) return null;
    const max = Math.max(p.r, p.g, p.b), min = Math.min(p.r, p.g, p.b);
    if (max < 24) return null;                 // 너무 어두우면 눈에 안 띔
    const sat = max === 0 ? 0 : (max - min) / max;
    if (sat < 0.18) return null;               // 회색은 붉게 보임
    if (p.b > p.r * 0.92 || p.g > p.r * 1.02) return {c, r: Math.round(p.r), g: Math.round(p.g), b: Math.round(p.b)};
    return null;
  }
  const out = [];
  SEC.querySelectorAll('*').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 3 || r.height < 3) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    const hasText = !el.children.length && (el.textContent || '').trim().length > 0;
    const fields = [];
    if (hasText) { const L = leak(cs.color); if (L) fields.push(['color', L]); }
    const B = leak(cs.backgroundColor); if (B) fields.push(['bg', B]);
    if (cs.borderTopWidth !== '0px' || cs.borderLeftWidth !== '0px') {
      const BD = leak(cs.borderTopColor); if (BD) fields.push(['border', BD]);
    }
    if (el.tagName === 'svg' || el.tagName === 'path' || el.tagName === 'circle' || el.tagName === 'rect' || el.tagName === 'line') {
      const F = leak(cs.fill); if (F) fields.push(['fill', F]);
      const S = leak(cs.stroke); if (S) fields.push(['stroke', S]);
    }
    fields.forEach(f => out.push({f: f[0], rgb: [f[1].r, f[1].g, f[1].b], cls: (el.className.baseVal != null ? el.className.baseVal : el.className || '').toString().slice(0, 34),
                                  tag: el.tagName, txt: (el.textContent || '').trim().slice(0, 16)}));
  });
  const seen = {}; const uniq = [];
  out.forEach(o => { const k = o.f + o.rgb.join(',') + o.cls; if (seen[k]) { seen[k].n++; return; } o.n = 1; seen[k] = o; uniq.push(o); });
  return JSON.stringify(uniq);
}"""

for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
    page = 'mobile.html' if mob else 'desktop.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE or '', page, '#today', viewport=(w, h), mobile=mob, init_extra=INIT)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1800)
        print('#### red? ', pg.evaluate("() => document.body.classList.contains('red')"))
        tot = 0
        for v in VIEWS:
            pg.evaluate("v => { location.hash = '#' + v; }", v)
            pg.wait_for_timeout(800)
            d = json.loads(pg.evaluate(JS))
            if d:
                print('#### %d %s — %d' % (w, v, sum(x['n'] for x in d)))
                for x in d[:10]:
                    print('   ', json.dumps(x, ensure_ascii=False)[:190])
                tot += sum(x['n'] for x in d)
        print('#### TOTAL %d = %d' % (w, tot))
        br.close()
