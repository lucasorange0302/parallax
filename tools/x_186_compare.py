#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185(before) / v3.186(after) 대조 측정 — 범례·시각 범위·달·온도."""
import sys, json, re
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else ''
TAG = sys.argv[2] if len(sys.argv) > 2 else 'x'
srv, base = (None, BASE) if BASE else T.local_server()
out = {}

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#calendar', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1800)
        out['%d/legend' % w] = pg.evaluate("""() => { const lg = document.querySelector('.skc-legend');
          const r = lg.getBoundingClientRect();
          return JSON.stringify({items: [...lg.children].map(s => s.textContent.trim()), h: Math.round(r.height),
            lines: new Set([...lg.children].map(c => Math.round(c.getBoundingClientRect().y))).size,
            over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }""")
        out['%d/map' % w] = (pg.evaluate("() => { location.hash = '#sites'; }") or '') and ''
        pg.wait_for_timeout(1500)
        out['%d/map' % w] = pg.evaluate("""() => { const b = document.querySelector('#krMapLegend'); const r = b.getBoundingClientRect();
          return JSON.stringify({keys: [...b.querySelectorAll('.krl-key')].map(e => e.textContent.trim()),
            h: Math.round(r.height), w: Math.round(r.width),
            lines: new Set([...b.querySelectorAll('.krl-key')].map(c => Math.round(c.getBoundingClientRect().y))).size}); }""")
        pg.evaluate("() => { location.hash = '#today'; }")
        pg.wait_for_timeout(2200)
        out['%d/today' % w] = pg.evaluate("""() => {
          const g = s => { const e = document.querySelector(s); return e ? e.innerText.replace(/\\s+/g, ' ').trim() : null; };
          const sec = document.querySelector('#today');
          const t = sec.innerText;
          const spans = (t.match(/\\d{1,2}:\\d{2}\\s*[→~–]\\s*\\d{1,2}:\\d{2}/g) || []);
          return JSON.stringify({dark: g('#heroDarkWindow'), note: g('#timelineNote'),
            sun: [...document.querySelectorAll('#sunFacts > div')].map(d => d.textContent.replace(/\\s+/g, ' ').trim()),
            spans, tilde: (t.match(/\\d{1,2}:\\d{2}\\s*~/g) || []).length,
            arrow: (t.match(/\\d{1,2}:\\d{2}\\s*→/g) || []).length,
            dash: (t.match(/\\d{1,2}:\\d{2}\\s*–/g) || []).length,
            tierTitle: (document.querySelector('#heroScoreTier') || {}).title || '',
            score: (document.querySelector('#heroScoreNum') || {}).textContent,
            cloud: (document.querySelector('#heroCloud') || {}).textContent}); }""")
        pg.evaluate("() => { location.hash = '#calendar'; }")
        pg.wait_for_timeout(1600)
        out['%d/events' % w] = pg.evaluate("""() => {
          const t = document.body.innerText;
          return JSON.stringify({dup: (t.match(/달\\s*달/g) || []).length,
            dashMoon: (t.match(/달\\s*—/g) || []).length,
            next: (document.querySelector('#nextEvent') || {}).innerText.replace(/\\s+/g, ' ')}); }""")
        ctx.close()
    # 레코드 · 학습 그림의 온도 표기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1800)
    out['390/records'] = pg.evaluate("""() => JSON.stringify({spaced: (document.body.innerText.match(/\\d+ °C/g) || []).length,
      attached: (document.body.innerText.match(/\\d+°C/g) || []).length})""")
    pg.evaluate("() => { location.hash = '#learn'; }")
    pg.wait_for_timeout(1200)
    out['390/learn'] = pg.evaluate("""() => JSON.stringify({spaced: (document.body.innerText.match(/\\d+ °C/g) || []).length,
      attached: (document.body.innerText.match(/\\d+°C/g) || []).length})""")
    ctx.close()
    br.close()
if srv:
    srv.shutdown()
print(json.dumps(out, ensure_ascii=False, indent=1))
open('/workspace/tmp/v186_%s.json' % TAG, 'w').write(json.dumps(out, ensure_ascii=False, indent=1))
