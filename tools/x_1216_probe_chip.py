#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.173 작업 중 확인 — 폰 라이브 하늘 「☀️ 지금은 낮」 칩 자리·낮/밤 전환·하늘 시각 카드"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3173_explore')
OUT.mkdir(parents=True, exist_ok=True)

JS_RECT = """(sel) => { const e=document.querySelector(sel); if(!e) return null; const r=e.getBoundingClientRect();
  return {x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height), b:Math.round(r.bottom), r:Math.round(r.right),
          disp:getComputedStyle(e).display, hidden:e.hidden}; }"""


def main():
    srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h) in [(360, 800), (390, 844), (320, 640)]:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(w, h), mobile=True)
                pg.wait_for_timeout(2500)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
                # 강제로 오늘 12:00 (낮)
                pg.evaluate("""() => { const el=document.getElementById('ltcTime'); }""")
                pg.wait_for_timeout(800)
                # 칩이 지금(한낮) 보이는지
                d = pg.evaluate("""() => {
                  const g = s => { const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect();
                    return {x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height), b:Math.round(r.bottom), r:Math.round(r.right), disp:getComputedStyle(e).display, hidden:!!e.hidden, t:(e.textContent||'').trim().slice(0,20)}; };
                  const chips=[...document.querySelectorAll('.live-hud-top .live-chip')].filter(e=>getComputedStyle(e).display!=='none').map(e=>{const r=e.getBoundingClientRect(); return {id:e.id,x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),t:e.textContent.trim().slice(0,14)}});
                  return {chip:g('#liveDayChip'), art:g('#liveArtChip'), deep:g('#liveDeepChip'), hud:g('.live-hud-top'), chips};
                }""")
                print(w, 'DAY', json.dumps(d, ensure_ascii=False))
                # 칩 누르면 하늘 시각 카드
                if d['chip'] and d['chip']['disp'] != 'none':
                    pg.click('#liveDayChip')
                    pg.wait_for_timeout(500)
                    print(w, 'after click card hidden?', pg.evaluate("document.getElementById('liveTimeCard').hidden"))
                    pg.screenshot(path=str(OUT / ('chip_%d_card.png' % w)))
                    # 22시 프리셋 → 밤 → 칩 숨김
                    pg.locator('#ltcPresets [data-ltc="22"]').click()
                    pg.wait_for_timeout(700)
                    print(w, 'at 22 chip:', pg.evaluate("({hidden:document.getElementById('liveDayChip').hidden, disp:getComputedStyle(document.getElementById('liveDayChip')).display})"))
                    # 다시 낮 12:00
                    pg.locator('#ltcPresets [data-ltc="now"]').click()
                    pg.wait_for_timeout(600)
                pg.screenshot(path=str(OUT / ('chip_%d.png' % w)))
                ctx.close()

            # 데스크톱: 칩 숨김
            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
            pg.wait_for_timeout(2500)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
            pg.wait_for_timeout(900)
            print('1280 chip:', pg.evaluate("({hidden:document.getElementById('liveDayChip').hidden, disp:getComputedStyle(document.getElementById('liveDayChip')).display})"))
            ctx.close()
            br.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()
