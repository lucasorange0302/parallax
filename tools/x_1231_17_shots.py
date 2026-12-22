#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1231_17_shots.py https://parallax-kr.vercel.app vercel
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
    # 1) 390 라이선스 창 — 제목 두 줄(닫기 버튼과 겹침 0) · 「자료 갈래」 목차 8버튼 44px
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
    pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / ('%s_license_390.png' % TAG)))
    ctx.close()
    # 2) 390 도감 상세 창 사진 갤러리 — 「원본 보기 ↗」 44px 누름 면
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    pg.evaluate("()=>{ const a=document.querySelector('#modal a.sg-link:not([hidden])'); if(a) a.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_modal_390.png' % TAG)))
    ctx.close()
    # 3) 1280 라이선스 창 — 데스크톱 포인터 목차 30px 그대로 · 제목 겹침 0
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / ('%s_license_1280x800.png' % TAG)))
    ctx.close()
    # 4) 390 사용 설명서 조작 사전 — 20차 문구(낮·박명 안내 · 별자리 숨기기 · 동양 성좌 그림)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#manual .op-item')].find(x=>(x.innerText||'').includes('낮·박명에는')); if(b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_manual_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
