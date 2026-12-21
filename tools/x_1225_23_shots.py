#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.225 실서버 스크린샷 — Vercel·GitHub Pages (또는 before).
  python3 tools/x_1225_23_shots.py https://parallax-kr.vercel.app vercel
  python3 tools/x_1225_23_shots.py https://lucasorange0302.github.io/parallax pages
  python3 tools/x_1225_23_shots.py before
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3225')
OUT.mkdir(parents=True, exist_ok=True)
ARG = sys.argv[1] if len(sys.argv) > 1 else 'before'
TAG = sys.argv[2] if len(sys.argv) > 2 else ARG
SRV = None
if ARG == 'before':
    SITES = {'before': 'https://parallax-kr.vercel.app'}
elif ARG == 'local':
    SITES = {'local': None}
else:
    SITES = {'x': ARG.rstrip('/')}


def shot(pg, name):
    pg.screenshot(path=str(OUT / name))


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for _k, base in SITES.items():
        if base is None:
            SRV, base = T.local_server()
        # 390 오늘 밤 — 점선 용어·Open-Meteo 링크
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        shot(pg, '%s_today_390.png' % TAG)
        pg.evaluate("()=>{ const e=document.querySelector('#cloudPanel'); if(e) e.scrollIntoView({block:'start'}); window.scrollBy(0,-70); }")
        pg.wait_for_timeout(500)
        shot(pg, '%s_cloud_390.png' % TAG)
        ctx.close()
        # 390 초보자 가이드 — 문장 속 링크·「레드라이트 모드」
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#guide', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        pg.evaluate("()=>{ const e=document.querySelector('#beginnerSteps .step'); if(e) e.scrollIntoView({block:'start'}); window.scrollBy(0,-70); }")
        pg.wait_for_timeout(500)
        shot(pg, '%s_guide_390.png' % TAG)
        ctx.close()
        # 390 관측 명소 — Bortle 칩·용어
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        pg.evaluate("()=>{ const e=document.querySelector('.site-bortle-tools'); if(e) e.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(500)
        shot(pg, '%s_sites_390.png' % TAG)
        ctx.close()
        # 390 라이브 하늘 — HUD 칩·빠른 버튼
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2600)
        shot(pg, '%s_live_390.png' % TAG)
        ctx.close()
        # 390 하단 탭 — 글자 11.2px
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        shot(pg, '%s_tabbar_390.png' % TAG)
        ctx.close()
        # 1280 데스크톱 — 사이드 바 설명(.as-txt small)·명소 Bortle 칩·도감 탭 배지
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        shot(pg, '%s_sites_1280.png' % TAG)
        ctx.close()
        # 390 더보기 — 3단계 소개(14차 문구)·버전
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2000)
        pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
        shot(pg, '%s_more_390.png' % TAG)
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
