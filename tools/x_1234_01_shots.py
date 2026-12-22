#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.234 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1234_01_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3234')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 390 「오늘 밤」 맨눈 추천 — .top3-note 두 줄 고르게(text-wrap: balance)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    pg.evaluate("()=>{ const e=document.querySelector('#today .top3-note'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_today_top3_390.png' % TAG)))
    ctx.close()
    # 2) 390 학습관 — 짧은 단원 제목(.lu-title) 줄 고르게
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"curriculum\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const e=document.querySelector('.lu-title'); if(e) e.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-120); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_learn_titles_390.png' % TAG)))
    ctx.close()
    # 3) 390 용어사전 — 펼친 「적경」의 「경도」 (작은따옴표 → 「」)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#glossary', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("""()=>{ const g=document.getElementById('glossary');
      const det=[...g.querySelectorAll('details')].find(d => (d.textContent||'').includes('경도'));
      if (det) { det.open = true; det.scrollIntoView({block:'center', behavior:'instant'}); } }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / ('%s_glossary_quote_390.png' % TAG)))
    ctx.close()
    # 4) 390 관측 계획 — 체크리스트 23차 문구 · 관측 로그 빈 목록
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const e=document.getElementById('checklistList'); if(e) e.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-140); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_plan_check_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
