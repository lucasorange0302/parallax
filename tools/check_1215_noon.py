#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX 2026-12-15 12시 낮 점검 — 실서버 화면 사진 + 낮/차트/센서/갤러리/지역 실측

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
    python3 tools/check_1215_noon.py [https://parallax-kr.vercel.app]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
SHOT = pathlib.Path('/workspace/screenshots/v3167_check')
SHOT.mkdir(parents=True, exist_ok=True)

SHOTS_M = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'news', 'learn', 'records']


def run():
    srv, base = (None, BASE) if BASE else T.local_server()
    out = {}
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            # ---- 모바일 390 ----
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2500)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            for v in SHOTS_M:
                pg.evaluate("location.hash='#%s'" % v)
                pg.wait_for_timeout(1400 if v in ('live', 'skymap', 'sites') else 900)
                pg.screenshot(path=str(SHOT / ('m390_%s.png' % v)), full_page=False)
                out['over_' + v] = pg.evaluate(
                    "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
            # 낮 안내줄 · 관측지 접힘 줄
            out['day'] = pg.evaluate(r"""() => {
              const dn = document.getElementById('dayNote');
              const a = (e) => { if (!e) return null; const r = e.getBoundingClientRect();
                const cs = getComputedStyle(e);
                return { vis: !e.hidden && cs.display !== 'none' && r.height > 1,
                         y: Math.round(r.y), h: Math.round(r.height),
                         t: (e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 90) }; };
              return JSON.stringify({
                now: new Date().toString().slice(0, 33),
                dayNote: a(dn),
                fold: a(document.getElementById('cpFold') || document.querySelector('.cp-fold')),
                hero: (document.querySelector('#today .hero-sub') || {}).textContent,
                chart: document.querySelectorAll('#cloudChart .cc-bar, #cloudBars .bar, .cc-col').length,
                cloudCells: document.querySelectorAll('[id*=cloud] .cc-cell, .cloud-cell').length
              });
            }""")
            # 센서 상태 · 조작 줄
            pg.evaluate("location.hash='#live'")
            pg.wait_for_timeout(1500)
            out['live'] = pg.evaluate(r"""() => {
              const t = s => { const e = document.querySelector(s); return e ? (e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60) : null; };
              return JSON.stringify({
                sensor: t('#sensorChip') || t('.sensor-chip'),
                compass: t('#liveCalBtnQ'),
                canvas: (() => { const c = document.querySelector('#liveCanvas, canvas'); if (!c) return null;
                  const r = c.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })()
              });
            }""")
            # 도감 사진 갤러리
            pg.evaluate("location.hash='#catalog'")
            pg.wait_for_timeout(1200)
            out['catalog'] = pg.evaluate(r"""() => {
              const im = [...document.querySelectorAll('#catalog img')].filter(i => i.getBoundingClientRect().width > 4);
              return JSON.stringify({ imgs: im.length, loaded: im.filter(i => i.complete && i.naturalWidth > 0).length });
            }""")
            out['m_errs'] = errs[:5]
            ctx.close()

            # ---- 데스크톱 1280 ----
            ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
            pg.wait_for_timeout(2500)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            for v in ['today', 'live', 'catalog', 'sites']:
                pg.evaluate("location.hash='#%s'" % v)
                pg.wait_for_timeout(1500 if v in ('live', 'sites') else 900)
                pg.screenshot(path=str(SHOT / ('d1280_%s.png' % v)), full_page=False)
            # 더보기 → 공유
            pg.click('#moreBtn') if pg.query_selector('#moreBtn') else None
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(SHOT / 'd1280_more.png'))
            out['d_errs'] = errs[:5]
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()
    for k, v in out.items():
        print(k, '=', v)


if __name__ == '__main__':
    run()
