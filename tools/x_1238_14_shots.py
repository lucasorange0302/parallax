#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
PREFIX = sys.argv[1] if len(sys.argv)>1 else 'vercel'
BASE = sys.argv[2] if len(sys.argv)>2 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3238'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1 오늘 밤 추천 천체 카드 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const c=document.querySelector('#tonightTargets'); if(c) c.scrollIntoView({block:'start', behavior:'instant'}); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_today_targets_390.png')))
    ctx.close()
    # 2 도감 카드 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#catalog', viewport=(1280,800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(2600)
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid'); if(c) c.scrollIntoView({block:'start', behavior:'instant'}); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_catalog_cards_1280.png')))
    ctx.close()
    # 3 뉴스 카드 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#news', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for _ in range(14):
        if pg.evaluate("()=>document.querySelectorAll('.news-card').length"): break
        pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.scrollIntoView({block:'start', behavior:'instant'}); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_news_cards_390.png')))
    ctx.close()
    # 4 실험실 광학 원리 27차 문구 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('labTab-optics'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ document.querySelectorAll('#lab details').forEach(d=>d.open=true); }")
    pg.wait_for_timeout(400)
    pg.evaluate("()=>{ const ps=[...document.querySelectorAll('#tab-optics details p')]; const p=ps.find(x=>x.innerText.includes('집광력은 구경의 제곱')); if(p) p.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT/(PREFIX+'_lab_optics_principle_390.png')))
    ctx.close()
    br.close()
print('shots ok', PREFIX, BASE)
