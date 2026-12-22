#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.229 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1229_11_shots2.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3229')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # plan — 시상·투명도 1~5 눈금 (768·1280)
    for w, h in [(768, 1024), (1280, 800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#plan', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const f=document.querySelector('.log-form'); if(f) f.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s_plan_%dx%d.png' % (TAG, w, h))))
        ctx.close()
    # live 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2600)
    pg.screenshot(path=str(OUT / ('%s_live_1280x800.png' % TAG)))
    ctx.close()
    # more 390 — v3.229 표기
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / ('%s_more_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
