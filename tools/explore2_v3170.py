#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.170 탐색 2 — 도감 상세 · 명소 카드 · 달력 칸 · AI 도우미."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3170_explore')


def j(x):
    return json.dumps(x, ensure_ascii=False)[:2000]


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])

        # 도감 상세
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const i=document.getElementById('searchInput'); i.value='M42'; i.dispatchEvent(new Event('input',{bubbles:true})); }")
        pg.wait_for_timeout(1000)
        card = pg.evaluate("""() => {
          const c = document.querySelector('#catalogGrid .cat-card, #catalogGrid .obj-card, #catalogGrid > *');
          if (!c) return null;
          const r = c.getBoundingClientRect();
          const cs = getComputedStyle(c);
          return {cls: c.className, h: Math.round(r.height), w: Math.round(r.width), html: c.outerHTML.slice(0, 2500)};
        }""")
        print('CAT CARD', j(card))
        pg.evaluate("() => { const c = document.querySelector('#catalogGrid .cat-card, #catalogGrid > *'); c.click(); }")
        pg.wait_for_timeout(900)
        mod = pg.evaluate("""() => {
          const m = document.querySelector('.modal.show, .modal[open], dialog[open], #objModal, .detail-modal');
          return m ? {cls: m.className || m.id, txt: m.innerText.slice(0, 2000)} : null;
        }""")
        print('DETAIL', j(mod))
        pg.screenshot(path=str(OUT / 'm390_catalog_detail.png'), full_page=False)
        print('ERRS', errs[:2])
        ctx.close()

        # 명소 카드
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(3000)
        pg.evaluate("""() => { const b=[...document.querySelectorAll('[data-kr-layer="site"]')][0]; if(b) b.click(); }""")
        pg.wait_for_timeout(1500)
        pg.evaluate("""() => { const g=document.querySelector('#krMap .kr-site'); if(g) g.dispatchEvent(new MouseEvent('click',{bubbles:true})); }""")
        pg.wait_for_timeout(900)
        card = pg.evaluate("""() => { const c=document.getElementById('krMapCard');
          return c ? {cls: c.className, txt: c.innerText.slice(0, 1200)} : null; }""")
        print('SITE MAP CARD', j(card))
        pg.screenshot(path=str(OUT / 'm390_site_card.png'))
        # 명소 목록 카드
        sc = pg.evaluate("""() => { const c=document.querySelector('#siteGrid > *');
          return c ? {cls: c.className, txt: c.innerText.slice(0, 900)} : null; }""")
        print('SITE LIST CARD', j(sc))
        ctx.close()

        # 달력 칸 클릭
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2500)
        cell = pg.evaluate("""() => { const c=document.querySelector('#skcGrid .skc-day');
          if(!c) return null; const b=c.getBoundingClientRect();
          return {cls:c.className, tag:c.tagName, txt:c.innerText, aria:c.getAttribute('aria-label'), title:c.getAttribute('title'),
                  w:Math.round(b.width), h:Math.round(b.height)}; }""")
        print('CAL CELL', j(cell))
        pg.evaluate("""() => { const c=document.querySelector('#skcGrid .skc-day'); if(c) c.click(); }""")
        pg.wait_for_timeout(1200)
        print('AFTER CELL CLICK hash=', pg.evaluate("location.hash"), 'today=', pg.evaluate("() => (document.querySelector('#today .hero-time, #heroTime')||{}).textContent||''"))
        ctx.close()

        # AI 도우미
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        ai = pg.evaluate("""() => {
          const out = [];
          document.querySelectorAll('[id*="ai" i], [class*="ai-" i], [data-ai]').forEach(e => {
            out.push({id: e.id, cls: (e.className||'').toString().slice(0,60), tag: e.tagName, txt: (e.innerText||'').replace(/\\s+/g,' ').slice(0,120)});
          });
          return out.slice(0, 20);
        }""")
        print('AI NODES', j(ai))
        ctx.close()

        br.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
