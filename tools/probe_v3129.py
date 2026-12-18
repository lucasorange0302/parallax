#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.129 탐색용 — 라이브 「지금 볼 수 있는 것」(⚙ 조작 시트) 확인"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3129-probe')
OUT.mkdir(parents=True, exist_ok=True)
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
    for (w, h, path, mob, tag) in [(390, 844, 'mobile.html', True, 'p390'), (1280, 800, 'desktop.html', False, 'd1280')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#live', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(3000)
        pg.evaluate("""() => {
          ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); });
          const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none';
        }""")
        if mob:
            pg.click('#liveToolsBtn')
            pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT / ('%s-best.png' % tag)))
        print(tag, 'errs', errs[:3])
        print(tag, 'note', pg.evaluate("() => document.getElementById('liveBestNote').textContent"))
        print(tag, 'chips', json.dumps(pg.evaluate("""() => [...document.querySelectorAll('#liveBestRow .lb-chip')].map(b => ({t: b.textContent.trim(), lb: b.dataset.lb, box: (r => [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)])(b.getBoundingClientRect())}))"""), ensure_ascii=False))
        if pg.evaluate("() => !!document.querySelector('#liveBestRow .lb-chip')"):
            pg.click('#liveBestRow .lb-chip')
            pg.wait_for_timeout(1200)
            print(tag, 'follow', pg.evaluate("() => JSON.stringify(OneulBam.state.follow)"))
            print(tag, 'controls open', pg.evaluate("() => document.querySelector('#live .live-panel').classList.contains('is-controls-open')"))
            print(tag, 'guide', pg.evaluate("() => { const e = document.getElementById('liveGuide'); return e ? (e.hidden ? 'hidden' : e.querySelector('#liveGuideName').textContent) : null; }"))
            pg.screenshot(path=str(OUT / ('%s-best-aim.png' % tag)))
            if mob:
                pg.click('#liveToolsBtn'); pg.wait_for_timeout(600)
        # 낮
        pg.evaluate("""() => { const t = document.getElementById('timeInput'); t.value = '13:00'; t.dispatchEvent(new Event('change', {bubbles: true})); }""")
        pg.wait_for_timeout(1500)
        print(tag, 'day', pg.evaluate("() => [document.getElementById('liveBestNote').textContent, document.getElementById('liveBestRow').textContent.trim()]"))
        # 레드
        pg.evaluate("() => document.getElementById('btnRed').click()")
        pg.evaluate("""() => { const t = document.getElementById('timeInput'); t.value = '23:00'; t.dispatchEvent(new Event('change', {bubbles: true})); }""")
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / ('%s-best-red.png' % tag)))
        print(tag, 'red note/chips', pg.evaluate("() => [document.getElementById('liveBestNote').textContent, document.querySelectorAll('#liveBestRow .lb-chip').length]"))
        print(tag, 'errs2', errs[:4])
        ctx.close()
    br.close()
srv.shutdown()
print('done')
