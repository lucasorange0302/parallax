#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.122 통합 도감 — 정렬·필터의 실제 값이 맞는지, 정렬이 얼마나 걸리는지 재는 탐침."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844))
        pg.wait_for_timeout(3200)
        # 각 정렬 걸리는 시간
        for val in ['mess', 'mag', 'alt', 'diff', 'name', 'size']:
            t = pg.evaluate("""(v) => { const t0 = performance.now();
                document.querySelector('#sortSelect').value = v;
                document.querySelector('#sortSelect').dispatchEvent(new Event('change', {bubbles:true}));
                return performance.now() - t0; }""", val)
            pg.wait_for_timeout(400)
            print('sort %-5s sync ms %.0f' % (val, t))

        # 이름 순 첫 카드들
        pg.select_option('#sortSelect', 'name')
        pg.wait_for_timeout(2500)
        names = pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(e=>e.textContent.trim())")
        print('name-sorted first 10:', names[:10])

        # 지금 높은 순 — 카드의 geo 값을 실제 계산과 대조
        pg.select_option('#sortSelect', 'alt')
        pg.wait_for_timeout(2500)
        alts = pg.evaluate("""(() => [...document.querySelectorAll('#catalogGrid .obj-card')].map(c => {
            const g = c.querySelector('.geo-now');
            const n = c.querySelector('.obj-name');
            return {n: n ? n.textContent.trim() : '', g: g ? g.textContent : '', k: c.getAttribute('data-wide-obj') || c.getAttribute('data-obj')};
          }))()""")
        print('alt first 6:', json.dumps(alts[:6], ensure_ascii=False))

        # HYG 별 카드가 실제로 섞여 나오는 쪽(깊은 쪽)으로 이동 — page state 직접
        deep = pg.evaluate("""(() => { const st = OneulBam.ucStats();
            return {pages: st.pages, total: st.total}; })()""")
        print('pages', deep)

        # 계절 필터
        for s in ['spring', 'summer', 'autumn', 'winter']:
            got = pg.evaluate("""(s) => {
                const chips = [...document.querySelectorAll('[data-season]')];
                const c = chips.find(x => x.getAttribute('data-season') === s) || chips.find(x => x.textContent.includes(s));
                if (!c) return {err: 'no chip', chips: chips.map(x=>x.textContent)};
                c.click();
                return {ok: true};
              }""", s)
            pg.wait_for_timeout(1500)
            cnt = pg.evaluate("document.querySelector('#catalogCount').textContent")
            print('season', s, got, '->', cnt)

        print('console errors:', errs[:5])
        ctx.close()
        br.close()


if __name__ == '__main__':
    main()
