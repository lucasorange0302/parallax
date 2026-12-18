#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.170 탐색 3 — 달력 칸 접근성 · 명소 필터 · 도감 0건/필터 요약."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright


def j(x):
    return json.dumps(x, ensure_ascii=False)[:1800]


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])

        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        cells = pg.evaluate("""() => {
          const out = [];
          document.querySelectorAll('#skcGrid .skc-day').forEach((c, i) => {
            if (i > 20 || i < 12) return;
            out.push({cls: c.className, tag: c.tagName, tab: c.getAttribute('tabindex'), role: c.getAttribute('role'),
                      aria: c.getAttribute('aria-label'), title: c.getAttribute('title'), txt: c.innerText.replace(/\\n/g, '|'),
                      html: c.outerHTML.slice(0, 300)});
          });
          return out;
        }""")
        print('CAL CELLS', j(cells))
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        info = pg.evaluate("""() => {
          const q = s => (document.querySelector(s) || {}).textContent || '';
          return {count: q('#siteCount'), regions: [...document.querySelectorAll('#siteRegions .chip')].map(c=>c.textContent.trim()),
            bortles: [...document.querySelectorAll('#siteBortles .chip')].map(c=>c.textContent.trim()),
            cards: document.querySelectorAll('#siteGrid .site-card').length,
            gridH: Math.round((document.querySelector('#siteGrid')||{getBoundingClientRect:()=>({height:0})}).getBoundingClientRect().height)};
        }""")
        print('SITES FILTERS', j(info))
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        zero = pg.evaluate("""() => {
          const i = document.getElementById('searchInput'); i.value = 'zzzzzz';
          i.dispatchEvent(new Event('input', {bubbles: true}));
          return true;
        }""")
        pg.wait_for_timeout(1200)
        print('ZERO RESULT', j(pg.evaluate("""() => ({
          count: (document.getElementById('catalogCount')||{}).textContent||'',
          grid: (document.getElementById('catalogGrid')||{}).innerText||'',
          pager: (document.getElementById('ucPager')||{}).hidden}))""")))
        # 필터 칩 상태
        print('FILTER CHIPS', j(pg.evaluate("""() => ({
          type: [...document.querySelectorAll('#typeFilters .chip')].map(c=>({t:c.textContent.trim(), on:c.getAttribute('aria-pressed')})),
          equip: [...document.querySelectorAll('#equipFilters .chip')].map(c=>c.textContent.trim()),
          season: [...document.querySelectorAll('#seasonFilters .chip')].map(c=>c.textContent.trim()),
          reset: !!document.getElementById('filterReset'), sort: [...document.querySelectorAll('#sortSelect option')].map(o=>o.textContent)
        })""")))
        ctx.close()
        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
