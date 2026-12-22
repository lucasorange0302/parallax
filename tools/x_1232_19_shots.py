#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.232 실서버 스크린샷 — Vercel·GitHub Pages.
  python3 tools/x_1232_19_shots.py https://parallax-kr.vercel.app vercel
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3232')
OUT.mkdir(parents=True, exist_ok=True)
BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'vercel'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 390 라이브 하늘 — HUD 「센서 꺼짐」 칩 44px 누름 면 · 딥스카이/별자리 그림 줄 간격 14px
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=str(OUT / ('%s_live_390.png' % TAG)))
    ctx.close()
    # 2) 390 라이브 하늘 — 🎯 찾기 안내판(칩 두 줄 아래) · 닫기 44px
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(1000)
    pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#catalog .con-aim')].find(x=>x.getClientRects().length);
      if(c){ c.scrollIntoView({block:'center', behavior:'instant'}); const r=c.getBoundingClientRect(); const e=document.elementFromPoint(r.left+r.width/2+15, r.top+r.height/2); if(e) e.click(); } }""")
    pg.wait_for_timeout(1700)
    pg.screenshot(path=str(OUT / ('%s_guide_390.png' % TAG)))
    ctx.close()
    # 3) 390 천문 학습관 Q&A — 안내 문구 21차(머리 57자 · 검색 안내)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"qna\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const e=document.querySelector('.qna-intro'); if(e) e.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / ('%s_learn_390.png' % TAG)))
    ctx.close()
    # 4) 1280 라이브 하늘 — HUD 센서 칩 · 두 줄 간격 14px
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.screenshot(path=str(OUT / ('%s_live_1280x800.png' % TAG)))
    ctx.close()
    br.close()
print('shots done', TAG, sorted(x.name for x in OUT.glob(TAG + '_*.png')))
