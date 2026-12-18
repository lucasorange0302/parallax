#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.173 비교용 — 수정 전(v3.172 실서버) 화면 저장"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3173')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / 'before_m390_live_day.png'))
        r = pg.evaluate("""() => { const g = s => { const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),disp:getComputedStyle(e).display}; };
          return JSON.stringify({ hint:g('#liveDayHint'), chip: g('#liveDayChip') }); }""")
        print('before live 390:', r)
        ctx.close()

        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1200)
        pg.evaluate("() => { const e = [...document.querySelectorAll('#manual .mn-h')].find(h => h.textContent.indexOf('조작 사전') >= 0); if (e) e.scrollIntoView({ block: 'start' }); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / 'before_m390_manual_counts.png'))
        info = pg.evaluate("""() => ({small: [...document.querySelectorAll('#manual .mn-h small')].map(x=>x.textContent),
          badges: [...document.querySelectorAll('#manual .op-cat-n')].map(x=>x.textContent),
          items: [...document.querySelectorAll('#manual .op-cat')].map(c=>c.querySelectorAll('.op-item').length),
          txt: document.querySelector('#manual').innerText.includes('빠른 실행') })""")
        print('before manual:', info)
        pg.evaluate("() => { const e = [...document.querySelectorAll('#manual .op-cat-head')].find(h => h.textContent.indexOf('공통') >= 0); if (e) e.scrollIntoView({ block: 'start' }); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / 'before_m390_manual_common.png'))
        ctx.close()
        br.close()


if __name__ == '__main__':
    main()
