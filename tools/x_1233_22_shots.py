#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.233 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1233_22_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3233')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 390 라이브 하늘 ⚙ 조작 — 방위·고도·시야 44px 슬라이더
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const e=document.getElementById('liveAz'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_live_sliders_390.png' % TAG)))
    ctx.close()
    # 2) 1280 라이브 하늘 — ⚙ 조작 슬라이더 44px
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const e=document.getElementById('liveAz'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_live_sliders_1280x800.png' % TAG)))
    ctx.close()
    # 3) 390 천문 실험실 — 노출 시간 슬라이더 44px · 「35mm 환산 · 크롭 계수 반영」·「500 법칙에서 별이 번지는 길이」
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const e=document.getElementById('exSecs'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_lab_390.png' % TAG)))
    ctx.close()
    # 4) 390 커뮤니티 게시판 — 게스트 안내 22차 문구
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#board', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>window.scrollTo(0,0);")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / ('%s_board_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
