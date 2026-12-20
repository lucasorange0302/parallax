#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 배포 뒤 실서버 스크린샷 — vercel_* · pages_* (390·1280·768·red · 맨 위로)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3214_remote'); OUT.mkdir(parents=True, exist_ok=True)
URLS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in URLS:
        def shot(pg, name):
            pg.screenshot(path=str(OUT / ('%s_%s.png' % (tag, name))))
        # 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        shot(pg, 'today_390')
        for st in ('calendar', 'catalog', 'guide', 'notices'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st != 'notices' else 1100)
            shot(pg, '%s_390' % st)
        # 맨 위로 — 설명서 900px 내려간 자리
        pg.evaluate("()=>{ location.hash='#manual'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        shot(pg, 'manual_390')
        pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(500)
        pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(250)
        shot(pg, 'totop_390')
        pg.keyboard.press('Enter'); pg.wait_for_timeout(1500)
        shot(pg, 'totop_after_390')
        ctx.close()
        # red 390 manual 900
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True,
                                    init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1900)
        pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(500)
        shot(pg, 'totop_red_390')
        ctx.close()
        # 1280
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(2000)
        shot(pg, 'today_1280')
        pg.evaluate("()=>{ location.hash='#manual'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(500)
        shot(pg, 'totop_1280')
        pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
        shot(pg, 'catalog_1280')
        ctx.close()
        # 768 catalog
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(768, 1024), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1900)
        shot(pg, 'catalog_768')
        ctx.close()
    br.close()
print('done remote shots')
