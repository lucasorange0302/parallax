#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.227 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1227_04_shots.py https://parallax-kr.vercel.app vercel
  python3 tools/x_1227_04_shots.py https://lucasorange0302.github.io/parallax pages
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3227')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'


def shot(pg, name):
    pg.screenshot(path=str(OUT / name))


def at_targets(pg):
    pg.evaluate("()=>{ const e=document.querySelector('#tonightTargets'); if(e) window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 90, behavior:'instant'}); }")
    pg.wait_for_timeout(400)


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 390 모바일 「오늘 밤」 추천 천체 카드 (v3.227 수정 뒤)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    at_targets(pg)
    shot(pg, '%s_targets_390.png' % TAG)
    ctx.close()
    # 360 모바일
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    at_targets(pg)
    shot(pg, '%s_targets_360.png' % TAG)
    ctx.close()
    # 768 태블릿 (2열)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    at_targets(pg)
    shot(pg, '%s_targets_768.png' % TAG)
    ctx.close()
    # 1024 데스크톱 (2열)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1024, 768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    at_targets(pg)
    shot(pg, '%s_targets_1024.png' % TAG)
    ctx.close()
    # 1280 데스크톱 (2열)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    at_targets(pg)
    shot(pg, '%s_targets_1280.png' % TAG)
    ctx.close()
    # 1280 라이브 하늘 ⚙ 조작 펼침 — 센서 버튼 「부드럽게」(v3.227)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const s=document.querySelector('.live-sens'); if(s) window.scrollTo({top: s.getBoundingClientRect().top + window.scrollY - 420, behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    shot(pg, '%s_live_sens_1280.png' % TAG)
    ctx.close()
    # 390 더보기 — v3.227 표기
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    shot(pg, '%s_more_390.png' % TAG)
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
