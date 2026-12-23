#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.236 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1236_07_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3236')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'

NEWS_JS = """()=>{ try{ NewsUI.open({cat:'space', site:'SpacePolicyOnline.com', date:'2026-12-23T06:09:00+09:00', url:'https://example.com/',
  title:'SpaceX Starship Flight 16 Lifts Off, Booster Returns for a Catch',
  summary:'SpaceX\\u2019s 16th Starship flight demonstrated full reusability for the first time with both the Booster and Ship returning to the launch tower at Starbase, TX.'}); }catch(e){} }"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # 1) 390 뉴스 상세 창 — 닫기(×) 버튼 ↔ 상단 메타 줄 겹침 해소(긴 사이트 이름)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1100)
    pg.evaluate(NEWS_JS)
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_news_detail_390.png' % TAG)))
    ctx.close()

    # 2) 390 공유 카드 — 안내 문구 ↔ 닫기 버튼 겹침 0 (25차 문구)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ const b=document.querySelector('[data-share-open]'); if(b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_share_card_390.png' % TAG)))
    ctx.close()

    # 3) 390 내 사진 올리기 폼 — 제목·안내 ↔ 닫기 버튼 겹침 0 (25차 문구)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#mysky', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ try{ SkyBoard.form(); }catch(e){} }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_msform_390.png' % TAG)))
    ctx.close()

    # 4) 390 라이브 화각 가이드 — 25차 문구 「두 눈 전체 시야는 약 60°. 가운데 선명한 범위는 20~30°입니다.」
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveFovBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const b=document.querySelector('[data-fov=\"eye\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.fov-card, #fovCard'); if(c) c.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_live_fov_390.png' % TAG)))
    ctx.close()
    br.close()

print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
