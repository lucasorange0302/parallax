#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 레드라이트 모드에서 붉지 않은(푸른·초록) 빛이 남아 있는지 픽셀로 셉니다."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/x185_red')
OUT.mkdir(parents=True, exist_ok=True)


def scan(path):
    from PIL import Image
    im = Image.open(path).convert('RGB')
    w, h = im.size
    px = im.load()
    cool = 0
    tot = 0
    samples = {}
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            tot += 1
            mx, mn = max(r, g, b), min(r, g, b)
            if mx < 26 or mx - mn < 22:
                continue
            # 붉은 계열: r 이 가장 크고, b·g 가 r 보다 충분히 작음
            if b <= r + 20 and g <= r + 20:
                continue
            cool += 1
            samples[(r // 24 * 24, g // 24 * 24, b // 24 * 24)] = samples.get((r // 24 * 24, g // 24 * 24, b // 24 * 24), 0) + 1
    top = sorted(samples.items(), key=lambda x: -x[1])[:6]
    return cool, tot, top


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, tag) in [(390, 844, True, 'm'), (1280, 900, False, 'd')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.evaluate("() => { document.body.classList.add('red'); }")
        pg.wait_for_timeout(800)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            p = OUT / ('%s_%s.png' % (tag, st))
            pg.screenshot(path=str(p))
        ctx.close()
    br.close()

print('%-14s %8s %8s  %s' % ('screen', 'cool', 'total', 'top colors'))
for tag in ('m', 'd'):
    for st in STATES:
        c, t, top = scan(str(OUT / ('%s_%s.png' % (tag, st))))
        print('%-14s %8d %8d  %.2f%%  %s' % (tag + '_' + st, c, t, 100.0 * c / max(t, 1), top[:3]))
