#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.240 대표 스크린샷 4장 (Vercel · GitHub Pages) — 오늘 밤 근거 줄 한 줄 · 지수 띠 「밤 전체로」 44px · 누른 뒤 초점 · 명소 29차 문구."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
PREFIX = sys.argv[1] if len(sys.argv) > 1 else 'vercel'
BASE = sys.argv[2] if len(sys.argv) > 2 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3240'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1 오늘 밤 카드 390 — 관측 지수 근거 줄 한 줄 (밤 평균 구름 · 달)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const s=document.querySelector('#heroSummary'); if(s) s.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-8); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / (PREFIX + '_hero_basis_390.png')))
    # 2 시각별 관측 지수 띠 390 — 시각 선택 후 「밤 전체로」 44px 누름 면
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ const p=document.querySelector('#cloudPanel'); if(p) p.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-60); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / (PREFIX + '_cloud_strip_picked_390.png')))
    # 3 「밤 전체로」 누른 뒤 390 — 선택 해제 · 초점이 띠의 기준 칸으로 (초점 테두리)
    pg.evaluate("()=>{ const a=document.getElementById('ccAllNight'); if(a) a.click(); }")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const p=document.querySelector('#cloudPanel'); if(p) p.scrollIntoView({block:'start', behavior:'instant'}); window.scrollBy(0,-60); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / (PREFIX + '_cloud_strip_reset_390.png')))
    ctx.close()
    # 4 관측 명소 390 — 29차 문구 (정남진천문과학관 「600mm 망원경·천체투영실 3,000원.」)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(2200)
    pg.evaluate("""()=>{ const cards=[...document.querySelectorAll('#sites .site-card, #sites article, #sites .site-item')];
      const c=cards.find(x=>x.innerText.includes('600mm 망원경·천체투영실')) || cards.find(x=>x.innerText.includes('국토 정중앙 표지·캠핑장'));
      if(c) c.scrollIntoView({block:'center', behavior:'instant'}); }""")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / (PREFIX + '_sites_tip_390.png')))
    ctx.close()
    br.close()
print('shots ok', PREFIX, BASE)
