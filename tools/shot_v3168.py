#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.168 — 변경 전/후 화면 사진 (「오늘 밤」 첫 화면 · 빠른 칩 · 레드라이트)

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
         python3 tools/shot_v3168.py before
  실서버: python3 tools/shot_v3168.py before https://parallax-kr.vercel.app

  · 기기 3종(390 폰 · 768 태블릿 · 1280 데스크톱) × 일반/레드라이트
  · 칩 줄은 따로 잘라 칩 이름이 바뀐 것을 나란히 볼 수 있게 합니다.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

TAG = sys.argv[1] if len(sys.argv) > 1 else 'after'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3168')
OUT.mkdir(parents=True, exist_ok=True)
DEV = [(390, 844, True), (768, 1024, False), (1280, 800, False)]


def one(br, base, w, h, mob, red):
    page = 'mobile.html' if w < 700 else 'desktop.html'
    ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    if red:
        pg.evaluate("document.body.classList.add('red')")
        pg.wait_for_timeout(300)
    pg.wait_for_timeout(1200)
    tag = '%s_%s_%d%s' % (TAG, 'm' if mob else 'd', w, '_red' if red else '')
    pg.screenshot(path=str(OUT / (tag + '_today.png')))
    box = pg.evaluate("""() => { const e = document.querySelector('#quickActions');
      if (!e) return null; const r = e.getBoundingClientRect();
      return {x: r.x, y: r.y, width: r.width, height: r.height}; }""")
    if box:
        pg.screenshot(path=str(OUT / (tag + '_chips.png')), clip=box)
    info = pg.evaluate("""() => ({ver: (document.getElementById('appVer') || {}).textContent,
      chips: [...document.querySelectorAll('#quickActions .qa-btn')].map(b => ({
        preset: b.getAttribute('data-preset'), text: b.textContent.replace(/\\s+/g,' ').trim(),
        title: b.getAttribute('title') || '', hidden: !!b.hidden })),
      sub: (document.querySelector('.hero-sub') || {}).textContent})""")
    print(tag, info, errs[:2])
    ctx.close()


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in DEV:
                one(br, base, w, h, mob, False)
            one(br, base, 390, 844, True, True)
            one(br, base, 1280, 800, False, True)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()
