#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.239 대표 스크린샷 4장 (Vercel · GitHub Pages) — 공지 카드 제목 버튼 · 펼침 · 실험실 수명 힌트(28차) · 위성 안내(28차)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'vercel'
BASE = sys.argv[2] if len(sys.argv) > 2 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3240'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1 공지 카드 390 — 제목이 진짜 버튼(.nt-open), 카드 전체 덮음
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1900)
    pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); if(c) c.scrollIntoView({block:'start', behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / (PREFIX + '_notices_cards_390.png')))
    ctx.close()
    # 2 공지 카드 1280 — 둘째 카드 펼침(초점 버튼 · 테두리)
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#notices', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1900)
    pg.evaluate("()=>{ const cs=document.querySelectorAll('#ntList .nt-card'); if(cs[1]){ cs[1].scrollIntoView({block:'start', behavior:'instant'}); cs[1].querySelector('.nt-open').click(); } }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / (PREFIX + '_notices_open_1280.png')))
    ctx.close()
    # 3 천문 학습관 → 실험실 — 별의 질량→수명 힌트(28차)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('learnTab-lab'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const ps=[...document.querySelectorAll('#learnLabBody p, #learnLabBody .sim-hint')]; const p=ps.find(x=>x.innerText.includes('주계열 수명 약 100억 년')); if(p) p.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / (PREFIX + '_learn_lab_lifetime_390.png')))
    ctx.close()
    # 4 라이브 하늘 위성 카드 — .sat-caveat 28차
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1900)
    pg.evaluate("()=>{ const b=document.getElementById('liveSatBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const c=document.querySelector('#satCard .sat-caveat'); if(c) c.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / (PREFIX + '_live_sat_caveat_390.png')))
    ctx.close()
    br.close()
print('shots ok', PREFIX, BASE)
