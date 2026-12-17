#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 — 새 판에서 「거리」 꼬리표·머리글 이름·체크리스트 머리글 단계를 잽니다."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(390, 844, True), (1280, 900, False)]:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#sites',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1800)
            print('####', w)
            print(' heads(region):', pg.evaluate("() => [...document.querySelectorAll('#krMapList .krl-head')].map(e => e.innerText.replace(/\\s+/g,' ').slice(0,70))"))
            print(' rows:', pg.evaluate("""() => {
              const rows = [...document.querySelectorAll('#krMapList .krl-item')];
              return JSON.stringify(rows.slice(0, 3).map(r => r.innerText.replace(/\\s+/g, ' ').slice(0, 70)));
            }"""))
            # 명소 layer 로
            pg.evaluate("""() => { const b = document.querySelector('#krMapLayers [data-kr-layer="site"]'); if (b) b.click(); }""")
            pg.wait_for_timeout(1400)
            print(' heads(site):', pg.evaluate("() => [...document.querySelectorAll('#krMapList .krl-head')].map(e => e.innerText.replace(/\\s+/g,' ').slice(0,90))"))
            print(' rows:', pg.evaluate("""() => {
              const rows = [...document.querySelectorAll('#krMapList .krl-item')];
              const facts = rows.map(r => (r.querySelector('.krl-facts') || {}).innerText || '');
              return JSON.stringify({n: rows.length, sample: rows.slice(0,3).map(r => r.innerText.replace(/\\s+/g,' ').slice(0,80)),
                withDist: facts.filter(f => /\\u00b7 \\d+km$/.test(f.trim())).length,
                labeled: facts.filter(f => /거리 \\d+km/.test(f)).length});
            }"""))
            # 카드 목록
            print(' cards:', pg.evaluate("""() => {
              const cards = [...document.querySelectorAll('#siteGrid .site-card')];
              const d = cards.map(c => (c.querySelector('.site-dist') || {}).innerText || '');
              return JSON.stringify({n: cards.length, labeled: d.filter(x => /^거리 \\d+km$/.test(x.trim())).length,
                bare: d.filter(x => /^\\d+km$/.test(x.trim())).length, sample: d.slice(0,3)});
            }"""))
            print(' headings(plan):', pg.evaluate("""() => {
              location.hash = '#plan'; return 'moved';
            }"""))
            pg.wait_for_timeout(1500)
            print('  check-group tags:', pg.evaluate("() => [...document.querySelectorAll('.check-group')].map(g => g.firstElementChild ? g.firstElementChild.tagName : '?').slice(0,6)"))
            print('  h-levels:', pg.evaluate("() => [...document.querySelectorAll('#plan h1,#plan h2,#plan h3,#plan h4')].slice(0,10).map(h => h.tagName + ':' + (h.innerText||'').replace(/\\s+/g,' ').slice(0,16))"))
            print('  errs:', errs[:2])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()
