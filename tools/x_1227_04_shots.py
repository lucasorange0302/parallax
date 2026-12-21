#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.226 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1226_02_shots.py https://parallax-kr.vercel.app vercel
  python3 tools/x_1226_02_shots.py https://lucasorange0302.github.io/parallax pages
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3226')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'


def shot(pg, name):
    pg.screenshot(path=str(OUT / name))


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390 별자리(서양) 격자 — 두 칸 164+164
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const g=document.querySelector('#conGrid'); if(g) window.scrollTo({top: g.getBoundingClientRect().top + window.scrollY - 80, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    shot(pg, '%s_catalog_const_390.png' % TAG)
    # 390 별자리(동양 312) 격자
    pg.evaluate("()=>{ window.scrollTo(0,0); const b=document.querySelector('.culture-switch'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const g=document.querySelector('#conGrid'); if(g) window.scrollTo({top: g.getBoundingClientRect().top + window.scrollY - 80, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    shot(pg, '%s_catalog_east_390.png' % TAG)
    ctx.close()
    # 390 오늘 밤 — D-Day 카드 대비
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    pg.evaluate("()=>{ const e=document.querySelector('#ddayRail'); if(e) window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 90, behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    shot(pg, '%s_today_390.png' % TAG)
    ctx.close()
    # 390 라이브 하늘 — 딥스카이·별자리 그림 칩
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2600)
    shot(pg, '%s_live_390.png' % TAG)
    ctx.close()
    # 1280 별자리 서양 격자
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const g=document.querySelector('#conGrid'); if(g) window.scrollTo({top: g.getBoundingClientRect().top + window.scrollY - 70, behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    shot(pg, '%s_catalog_const_1280.png' % TAG)
    ctx.close()
    # 390 더보기 — v3.226 표기
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    shot(pg, '%s_more_390.png' % TAG)
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
