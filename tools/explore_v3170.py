#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.170 회차 탐색 — 핵심 화면 실브라우저 관찰(수정 없음)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3170_explore')
OUT.mkdir(parents=True, exist_ok=True)


def dump(pg, sel, label):
    v = pg.evaluate("""(s) => {
      const el = document.querySelector(s);
      if (!el) return null;
      const r = el.getBoundingClientRect();
      return {text: el.innerText.slice(0, 1400), w: Math.round(r.width), h: Math.round(r.height),
              over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)};
    }""", sel)
    print('---', label, json.dumps(v, ensure_ascii=False)[:1600])


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])

        # 1) 관측 명소 지도 (390)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        dump(pg, '#krMapCard', 'krmap card hint 390')
        dump(pg, '#krMapList', 'krmap list 390')
        pg.screenshot(path=str(OUT / 'm390_sites_top.png'))
        # 지도에서 명소 층 누르고 첫 명소 클릭
        pg.evaluate("""() => { const b=[...document.querySelectorAll('[data-kr-layer="site"]')][0]; if(b) b.click(); }""")
        pg.wait_for_timeout(1200)
        info = pg.evaluate("""() => {
          const out = {sites: [], card: null, note: (document.getElementById('krMapNote')||{}).textContent||''};
          document.querySelectorAll('#krMap [data-site], #krMap .krmap-site, #krMap circle').forEach((e,i) => {
            if (i < 4) out.sites.push({tag: e.tagName, cls: e.getAttribute('class'), aria: e.getAttribute('aria-label'), tab: e.getAttribute('tabindex')});
          });
          return out;
        }""")
        print('SITES MAP NODES', json.dumps(info, ensure_ascii=False)[:1200])
        pg.screenshot(path=str(OUT / 'm390_sites_layer.png'))

        # 명소 목록 첫 카드 상세
        card = pg.evaluate("""() => {
          const el = document.querySelector('#krMapList .site-card, #krMapList [data-site]');
          if (!el) return null;
          return {txt: el.innerText.slice(0, 900), cls: el.className};
        }""")
        print('SITE CARD', json.dumps(card, ensure_ascii=False)[:1400])
        ctx.close()

        # 2) 밤하늘 달력 (390)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        dump(pg, '#skcGrid', 'calendar grid 390')
        pg.screenshot(path=str(OUT / 'm390_calendar.png'))
        ctx.close()

        # 3) 도감 검색 (390)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const i=document.getElementById('searchInput'); i.value='오리온'; i.dispatchEvent(new Event('input',{bubbles:true})); }")
        pg.wait_for_timeout(1200)
        dump(pg, '#catalogCount', 'catalog count after search')
        dump(pg, '#catalogGrid', 'catalog grid search')
        pg.screenshot(path=str(OUT / 'm390_catalog_search.png'))
        ctx.close()

        # 4) 전천 지도 (390)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#skymap', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        dump(pg, '#skymapView', 'skymap 390')
        pg.screenshot(path=str(OUT / 'm390_skymap.png'))
        ctx.close()

        # 5) 학습관 (390)
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        dump(pg, '#hubLearn', 'learn 390')
        pg.screenshot(path=str(OUT / 'm390_learn.png'))
        ctx.close()

        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
