#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 겹침 창(모달·용어·쿠키·공유·기능 찾기·사진 크게 보기) 실측·스크린샷."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3192')
OUT.mkdir(parents=True, exist_ok=True)


def safe(v):
    return json.dumps(v, ensure_ascii=True)[:500]


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    # 더보기 메뉴
    pg.click('#tabMore'); pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'ov_more_390.png'))
    print('more', safe(pg.evaluate("() => document.querySelector('#moreMenu') ? document.querySelector('#moreMenu').innerText.slice(0,300) : 'none'")), flush=True)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # 기능 찾기
    pg.evaluate("() => { const b=[...document.querySelectorAll('button,a')].find(e=>/기능 찾기/.test(e.innerText)); if(b) b.click(); }")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / 'ov_find_390.png'))
    print('find', safe(pg.evaluate("() => { const d=[...document.querySelectorAll('dialog,[role=dialog],.modal,.drawer,.sheet,.panel')].filter(e=>!e.hidden && e.getBoundingClientRect().width>0); return d.map(e=>e.className+':'+e.innerText.slice(0,120)).join(' || ').slice(0,400); }")), flush=True)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # 도감 카드 → 모달
    pg.evaluate("() => { location.hash = '#catalog'; }"); pg.wait_for_timeout(1300)
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }"); pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / 'ov_catalog_modal_390.png'))
    print('modal', safe(pg.evaluate("() => { const m=[...document.querySelectorAll('.modal')].find(x=>!x.hidden); return m ? m.innerText.replace(/\\s+/g,' ').slice(0,200) + ' | h=' + Math.round(m.querySelector('.modal-card').getBoundingClientRect().height) : 'none'; }")), flush=True)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)

    # 용어사전 점선 낱말
    pg.evaluate("() => { location.hash = '#glossary'; }"); pg.wait_for_timeout(1200)
    pg.evaluate("() => { const t=document.querySelector('#glossary .g-item, #glossary .gl-item, #glossary [data-gloss], #glossary button'); if(t) t.click(); }"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / 'ov_glossary_390.png'))

    # 사진 크게 보기
    pg.evaluate("() => { location.hash = '#mysky'; }"); pg.wait_for_timeout(1300)
    pg.evaluate("() => { const c=document.querySelector('#mysky .ms-card, #mysky [data-photo]'); if(c) c.click(); }"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'ov_mysky_lightbox_390.png'))

    # 더보기 → 우주 쿠키
    pg.evaluate("() => { const b=[...document.querySelectorAll('button,a')].find(e=>/우주 쿠키/.test(e.innerText)); if(b) b.click(); }"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'ov_cookie_390.png'))

    # 더보기 → 공유
    pg.evaluate("() => { const b=[...document.querySelectorAll('button,a')].find(e=>/공유하기/.test(e.innerText)); if(b) b.click(); }"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT / 'ov_share_390.png'))

    print('errs', len(errs), safe(errs[:3]), flush=True)
    ctx.close(); br.close(); srv.shutdown()
