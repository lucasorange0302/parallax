#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""실서버 지금 시각(저녁) 라이브 하늘 — v3.174 배포 뒤 실제 화면."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'v3174_remote'
SHOT = pathlib.Path('/workspace/screenshots') / TAG
SHOT.mkdir(parents=True, exist_ok=True)


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
        pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1800)
        print(pg.evaluate("""() => { const c = document.getElementById('liveDayChip');
          return JSON.stringify({ chip: c ? c.textContent.trim() : null, hidden: c ? c.hidden : null,
            title: c ? c.getAttribute('title') : null,
            clock: (document.getElementById('liveClock') || {}).textContent || null }); }"""))
        pg.screenshot(path=str(SHOT / 'now_m390_live_dusk.png'))
        ctx.close()
        br.close()


if __name__ == '__main__':
    main()
