#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 탐색 — 퀴즈·학습관 Q&A·용어·계산기·기록관·뉴스 번역 눌러 보기"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3173_explore')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2000)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(400)

            # ---- 기록관
            pg.evaluate("location.hash='#records'"); pg.wait_for_timeout(800)
            pg.locator("#records button", has_text='오늘의 기록 뽑기').first.click()
            pg.wait_for_timeout(700)
            print('records random:', pg.evaluate("(() => { const e=document.querySelector('#records .rec-random, #records [class*=random]'); return e ? e.innerText.slice(0,120) : 'none' })()"))
            pg.screenshot(path=str(OUT / 'flow_records_random.png'))

            # ---- 계산기
            pg.evaluate("location.hash='#lab'"); pg.wait_for_timeout(900)
            print('lab heads:', pg.evaluate("[...document.querySelectorAll('#lab h2,#lab h3,#lab .lab-tab')].filter(e=>e.offsetParent).map(e=>e.textContent.trim().slice(0,30)).slice(0,12)"))
            pg.screenshot(path=str(OUT / 'flow_lab.png'))

            # ---- 학습관 → Q&A
            pg.evaluate("location.hash='#learn'"); pg.wait_for_timeout(800)
            btn = pg.locator("#learn button, #learn a", has_text='천문 Q&A').first
            if btn.count():
                btn.click(); pg.wait_for_timeout(900)
            print('learn after Q&A click:', pg.evaluate("(() => { const h=[...document.querySelectorAll('#learn h2,#learn h3')].filter(e=>e.offsetParent).map(e=>e.textContent.trim().slice(0,36)); return h.slice(0,8) })()"))
            pg.screenshot(path=str(OUT / 'flow_learn_qna.png'))

            # ---- 용어
            pg.evaluate("location.hash='#glossary'"); pg.wait_for_timeout(800)
            inp = pg.locator("#glossary input").first
            if inp.count():
                inp.fill('적위'); pg.wait_for_timeout(700)
                print('glossary search:', pg.evaluate("(() => { const g=document.querySelector('#glossary'); return g.innerText.replace(/\\n+/g,' | ').slice(0,300) })()"))
                pg.screenshot(path=str(OUT / 'flow_glossary_search.png'))

            # ---- 뉴스 번역
            pg.evaluate("location.hash='#news'"); pg.wait_for_timeout(1500)
            tr = pg.locator("#news button", has_text='번역').first
            print('news translate btn:', tr.count())
            if tr.count():
                tr.click(); pg.wait_for_timeout(4000)
                print('news after:', pg.evaluate("(() => { const n=document.querySelector('#news'); return n.innerText.replace(/\\n+/g,' | ').slice(0,300) })()"))
                pg.screenshot(path=str(OUT / 'flow_news_translate.png'))

            print('errs', errs)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
