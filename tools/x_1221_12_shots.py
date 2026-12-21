#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.220 스크린샷 — 실서버(Vercel·Pages) 도감 케플러/외계행성 검색·상세, 학습관 교육과정."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3220'); OUT.mkdir(parents=True, exist_ok=True)
TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in TARGETS:
        # 390 모바일
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='케플러'; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
        pg.wait_for_timeout(1100)
        pg.evaluate("window.scrollTo(0, document.querySelector('#catalogGrid').getBoundingClientRect().top + scrollY - 120)")
        pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / ('%s_catalog_kepler_390.png' % tag)))

        pg.evaluate("window.scrollTo(0, 0)")
        pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
        pg.wait_for_timeout(600)
        pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
        pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_catalog_exo_390.png' % tag)))

        pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
        pg.wait_for_timeout(1100)
        pg.screenshot(path=str(OUT / ('%s_catalog_exo_modal_390.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        ctx.close()

        # 390 학습관 — 초등 새 단원 펼침
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1100)
        pg.evaluate("()=>{ const e=document.querySelector('.learn-levels'); if(e) window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 70); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s_learn_curriculum_390.png' % tag)))
        pg.evaluate("""()=>{ const hs=[...document.querySelectorAll('.learn-unit-head')]; const h=hs[5]; if(h) h.click(); }""")
        pg.wait_for_timeout(700)
        pg.evaluate("""()=>{ const u=document.querySelectorAll('.learn-unit')[5]; if(u) window.scrollTo(0, u.getBoundingClientRect().top + scrollY - 70); }""")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s_learn_new_unit_390.png' % tag)))
        # 중등 케플러 법칙 맛보기
        pg.evaluate("()=>{ const b=document.querySelector('.learn-level[data-level=\"middle\"]'); if(b) b.click(); }"); pg.wait_for_timeout(800)
        pg.evaluate("""()=>{ const u=document.querySelectorAll('.learn-unit')[6]; if(u){ const h=u.querySelector('.learn-unit-head'); if(h && h.getAttribute('aria-expanded')!=='true') h.click(); setTimeout(()=>window.scrollTo(0, u.getBoundingClientRect().top + scrollY - 70), 350); } }""")
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(OUT / ('%s_learn_middle_kepler_390.png' % tag)))
        ctx.close()

        # 1280 데스크톱
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='케플러'; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
        pg.wait_for_timeout(1100)
        pg.screenshot(path=str(OUT / ('%s_catalog_kepler_1280.png' % tag)))
        pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
        pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_catalog_exo_modal_1280.png' % tag)))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.evaluate("()=>{ location.hash='#learn'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
        pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1000)
        pg.evaluate("()=>{ const b=document.querySelector('.learn-level[data-level=\"high\"]'); if(b) b.click(); }"); pg.wait_for_timeout(800)
        pg.evaluate("""()=>{ const u=document.querySelectorAll('.learn-unit')[9]; if(u){ const h=u.querySelector('.learn-unit-head'); if(h && h.getAttribute('aria-expanded')!=='true') h.click(); setTimeout(()=>window.scrollTo(0, u.getBoundingClientRect().top + scrollY - 80), 300); } }""")
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(OUT / ('%s_learn_high_1280.png' % tag)))
        ctx.close()
        print('shots done', tag, 'errs', errs[:2])
    br.close()
