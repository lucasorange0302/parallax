#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.230 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1230_14_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3231')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 1280 더보기 — 판 고르기 칩
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / ('%s_more_1280x800.png' % TAG)))
    ctx.close()
    # 2) 390 도감 상세 모달 — 11.2px 글자 · 서양/동양 44px · 사진 화살표 44px
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const b=document.querySelector('#modal .myth-switch'); if(b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_modal_390.png' % TAG)))
    ctx.close()
    # 3) 1280 자료 출처 및 라이선스 창
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / ('%s_license_1280x800.png' % TAG)))
    ctx.close()
    # 4) 390 더보기 — 묶음 제목 11.2px
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / ('%s_more_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
