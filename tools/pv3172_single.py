#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.172 단일 파일판 확인 — 검색 모드 · 명소 목록"""
import json, pathlib, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        url = base + '/' + urllib.parse.quote('패럴랙스지도.html')
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390,844), mobile=True, url=url)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1800)
        inp = pg.query_selector('#searchInput'); inp.click(); inp.type('M42', delay=30); pg.wait_for_timeout(1300)
        print('search:', pg.evaluate("""()=>{const p=document.getElementById('panelObjects'); const c=document.querySelector('#catalogGrid > *');
          return JSON.stringify({isSearch:p.classList.contains('is-search'), cardY: c?Math.round(c.getBoundingClientRect().y):null, cardB: c?Math.round(c.getBoundingClientRect().bottom):null, vh:innerHeight, searchB:Math.round(document.getElementById('searchInput').getBoundingClientRect().bottom), countY:Math.round(document.getElementById('catalogCount').getBoundingClientRect().y), chips:document.getElementById('typeFilters').offsetParent!==null, sumY:Math.round(document.getElementById('filterSummary').getBoundingClientRect().y), sumH:Math.round(document.getElementById('filterSummary').getBoundingClientRect().height),
            ver:document.getElementById('appVer').textContent})}"""))
        pg.evaluate("()=>{location.hash='#sites'}"); pg.wait_for_timeout(2600)
        pg.evaluate("""()=>{const b=[...document.querySelectorAll('#sites button')].find(x=>x.textContent.includes('관측 명소 34')); if(b) b.click();}""")
        pg.wait_for_timeout(1600)
        print('sites:', pg.evaluate("""()=>{const it=[...document.querySelectorAll('#krMapList .krl-item')]; const nm=it[0]&&it[0].querySelector('.krl-name');
          return JSON.stringify({n:it.length, clipped: nm? nm.scrollWidth>nm.clientWidth+1 : null, first: it[0]?it[0].textContent.replace(/\\s+/g,' ').trim():''})}"""))
        print('errors:', errs[:3])
        br.close(); srv.shutdown()
if __name__ == '__main__':
    main()
