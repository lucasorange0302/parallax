#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.172 비교용 — 변경 전(v3.171 실서버) 화면"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else T.VERCEL).rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3172'); OUT.mkdir(parents=True, exist_ok=True)
def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        out = {}
        for (w,h,mob,page,tag) in [(390,844,True,'mobile.html','m390'),(360,800,True,'mobile.html','m360'),(1280,800,False,'desktop.html','d1280')]:
            ctx, pg, errs = T.open_page(br, BASE, page, '#catalog', viewport=(w,h), mobile=mob)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(2200)
            inp = pg.query_selector('#searchInput'); inp.click(); inp.type('M42', delay=30); pg.wait_for_timeout(1400)
            out[tag] = pg.evaluate("""()=>{const c=document.querySelector('#catalogGrid > *'); const r=c.getBoundingClientRect();
              return {cardY:Math.round(r.y), cardB:Math.round(r.bottom), vh:innerHeight, ver:document.getElementById('appVer').textContent}}""")
            pg.screenshot(path=str(OUT/('before_%s_catsearch.png'%tag)))
            ctx.close()
        for (w,h,mob,page,tag) in [(390,844,True,'mobile.html','m390'),(1280,800,False,'desktop.html','d1280')]:
            ctx, pg, errs = T.open_page(br, BASE, page, '#sites', viewport=(w,h), mobile=mob)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(3200)
            pg.evaluate("""()=>{const b=[...document.querySelectorAll('#sites button')].find(b=>b.textContent.includes('관측 명소 34')); if(b) b.click();}""")
            pg.wait_for_timeout(1800)
            out[tag+'_sites'] = pg.evaluate("""()=>{const it=[...document.querySelectorAll('#krMapList .krl-item')];
              const nm=it[0]&&it[0].querySelector('.krl-name');
              return {n:it.length, text: it.slice(0,3).map(x=>x.textContent.replace(/\\s+/g,' ').trim()),
                clipped: nm? (nm.scrollWidth > nm.clientWidth + 1) : null};}""")
            pg.evaluate("()=>{const e=document.getElementById('krMapList'); if(e) e.scrollIntoView({block:'center'})}")
            pg.wait_for_timeout(600)
            pg.screenshot(path=str(OUT/('before_%s_sitelist.png'%tag)))
            pg.evaluate("()=>{const b=document.querySelector('#krMapList .krl-item'); if(b) b.click();}")
            pg.wait_for_timeout(1500)
            pg.evaluate("()=>{const e=document.getElementById('krMapCard'); if(e) e.scrollIntoView({block:'center'})}")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT/('before_%s_sitecard.png'%tag)))
            ctx.close()
        print(json.dumps(out, ensure_ascii=False, indent=1))
        br.close()
if __name__ == '__main__':
    main()
