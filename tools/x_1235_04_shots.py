#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.235 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1235_04_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3235')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 390 실험실 「등급 · 거리」 탭 — 거리 이름표(거리 · 거리 단위) · 계산 결과
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('labTab-magnitude'); if(b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const e=document.getElementById('mgDistance'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_lab_magnitude_390.png' % TAG)))
    ctx.close()
    # 2) 390 천문 뉴스 — 영어 원문 제목·요약(lang="en")
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for _ in range(14):
        if pg.evaluate("()=>document.querySelectorAll('.news-card').length"):
            break
        pg.wait_for_timeout(700)
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_news_cards_390.png' % TAG)))
    # 3) 390 천문 뉴스 상세 창 — 영어 제목(h3 lang="en") · 요약(p.nd-sum lang="en")
    pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / ('%s_news_detail_390.png' % TAG)))
    ctx.close()
    # 4) 390 관측 명소 — 안내 문구 24차(화성 남양만 · Bortle 6 / 영양 반딧불이 · 21.3등급)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("""()=>{ const e=[...document.querySelectorAll('#sites .site-tip')].find(x=>/Bortle 6이라도/.test(x.innerText||''));
      if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }""")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_sites_copy_390.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
