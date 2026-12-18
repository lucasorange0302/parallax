#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.172 탐색 — 도감 검색 모드 측정(고치지 않음)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3172'); OUT.mkdir(parents=True, exist_ok=True)
PROBE = """()=>{
  const g = s => { const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect();
    return {y: Math.round(r.y), b: Math.round(r.bottom), h: Math.round(r.height), vis: e.offsetParent !== null}; };
  const panel=document.getElementById('panelObjects');
  const card=document.querySelector('#catalogGrid > *');
  return {cls: panel.className, search:g('#searchInput'), chip1:g('#typeFilters'), sort:g('.sort-row'),
    sum:g('#filterSummary'), sumText:(document.getElementById('filterSummaryVals')||{}).textContent,
    count:g('#catalogCount'), card: card? {y:Math.round(card.getBoundingClientRect().y), b:Math.round(card.getBoundingClientRect().bottom), h:Math.round(card.getBoundingClientRect().height)}:null,
    vh: innerHeight, countText:(document.getElementById('catalogCount')||{}).textContent,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)};
}"""
def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        for (w,h,mob,page) in [(390,844,True,'mobile.html'),(360,800,True,'mobile.html'),(1280,800,False,'desktop.html')]:
            ctx, pg, errs = T.open_page(br, base, page, '#catalog', viewport=(w,h), mobile=mob)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(1600)
            print(w,'empty', json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
            inp = pg.query_selector('#searchInput'); inp.click(); inp.type('M42', delay=30); pg.wait_for_timeout(1200)
            print(w,'query', json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
            pg.screenshot(path=str(OUT/('p_%d_search.png'%w)))
            pg.evaluate("()=>{const b=document.getElementById('filterSummaryBtn'); if(b && b.offsetParent) b.click();}")
            pg.wait_for_timeout(500)
            print(w,'open', json.dumps(pg.evaluate(PROBE), ensure_ascii=False))
            pg.screenshot(path=str(OUT/('p_%d_open.png'%w)))
            print('errors', errs[:3])
            ctx.close()
        br.close(); srv.shutdown()
if __name__ == '__main__':
    main()
