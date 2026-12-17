#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""관측 지수 일관성 — 지도 마커 · 목록 · 카드의 같은 지역/명소 점수가 같은가."""
import sys, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#sites', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(2200)
        for layer in ['region', 'site']:
            pg.evaluate("l => { const b = document.querySelector('#krMapLayers [data-kr-layer=\"' + l + '\"]'); if (b) b.click(); }", layer)
            pg.wait_for_timeout(1500)
            d = json.loads(pg.evaluate("""() => {
              const hash = () => { const o = {}; return o; };
              const marks = [...document.querySelectorAll('#krMap .kr-pt')].map(m => { const n = m.querySelector('.kr-num'); return {k: m.getAttribute('data-kr'), s: n ? (n.textContent || '').trim() : ''}; });
              const rows = [...document.querySelectorAll('#krMapList [data-krl]')].map(r => ({k: r.getAttribute('data-krl'),
                s: (r.querySelector('.krl-score') || {}).textContent}));
              return JSON.stringify({marks: marks.slice(0, 60), rows: rows.slice(0, 60)});
            }"""))
            mk = {m['k']: m['s'] for m in d['marks'] if m['s']}
            rw = {r['k']: (r['s'] or '').strip() for r in d['rows']}
            miss = [(k, mk[k], rw[k]) for k in rw if k in mk and mk[k] != rw[k]]
            print('[%d %s] 마커 %d · 목록 %d · 불일치 %d %s' % (w, layer, len(mk), len(rw), len(miss), miss[:5]))
        ctx.close()
    br.close()
