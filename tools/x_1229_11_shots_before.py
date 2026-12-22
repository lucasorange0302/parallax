#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 before shots — target-list clipping, plan ticks, sens-btn."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3229')

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390 today target list
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const e=document.querySelector('#tonightTargets'); if(e) window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 90, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'before_targets_390.png'))
    print(pg.evaluate("""()=>{ const it=document.querySelector('#tonightTargets .target-item'); if(!it) return 'none';
      const h=it.firstElementChild; const cs=h?getComputedStyle(h):null; const r=it.getBoundingClientRect(); const pr=it.parentElement.getBoundingClientRect();
      const inner=it.innerHTML.replace(/\\s+/g,' ').slice(0,400);
      return JSON.stringify({itemW:Math.round(r.width), listW:Math.round(pr.width), firstChildTag:h?h.tagName:'', disp:cs?cs.display:'', wrap:cs?cs.flexWrap:'', html:inner}); }"""))
    ctx.close()
    # 768 today target list
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const e=document.querySelector('#tonightTargets'); if(e) window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 90, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'before_targets_768.png'))
    ctx.close()
    # 390 plan
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const e=document.querySelector('#logSeeingTicks'); if(e) window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 250, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'before_plan_390.png'))
    ctx.close()
    # 1280 live sens
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    b = pg.evaluate("""()=>{ const e=document.querySelector('.sens-btn'); if(!e) return 'none'; const r=e.getBoundingClientRect(); window.scrollTo({top: r.top + window.scrollY - 200, behavior:'instant'}); return JSON.stringify({t:e.innerText.trim(), w:Math.round(r.width), sw:e.scrollWidth, fs:getComputedStyle(e).fontSize, pad:getComputedStyle(e).padding}); }""")
    print('sens', b)
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'before_live_1280.png'))
    ctx.close()
    br.close()
print('done')
